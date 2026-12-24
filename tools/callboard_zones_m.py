"""
Callboard dailies, batch M: the far ages of the Caverns of Time (tools/callboard_content.py has the rules;
docs/caverns_of_time_brief.md). The Stopped Sea, the Long Burning, Old Orgrimmar (two maps on one page) and the Red Court.

Who writes them is as in batch L. The Red Court's notices are written by people who are careful what they put on paper, so
nobody there names her. Nobody anywhere says who or what brought anything about.
"""
from tools.callboard_content import ZONES
from tools.callboard_zones_l import page

SEA, BURN, CITY, DRAG, COURT = "The Stopped Sea", "The Long Burning", "The Grown-Over City", "Under the Drag", "The Red Court"

# =====================================================================================================================
# THE STOPPED SEA
# =====================================================================================================================
kills, run, gather, wanted = page("cb_ss_")
ZONES["the_stopped_sea"] = dict(name=SEA, sets=[
    [
        wanted("mate", "Wanted: First Mate Corrigan",
               "Salt-stained, and signed for by a captain: my first mate went over the side to see if it'd hold his weight. It did, and we "
               "all had a laugh about it. Then he went on walking, and by the time that he came round again he didn't know us. He's got his "
               "cutlass out. His wife's on that beach, waving. I'd be grateful if she never heard it from you. Signed, Captain Idris Fallow, "
               "the Standing Waves.",
               "First Mate Corrigan", "Kill First Mate Corrigan in the Standing Waves", SEA,
               "Take a group. He was the best man with a blade that I ever sailed with.",
               "I've put him down in the log as lost at sea, at sunset. We'll be in by supper. There's a large pouch under the board."),
        kills("footing", "Keep It Off the Walkers",
              "Practical, and in big letters: people will stand still out there, and I can't cure them of it. They stop to look at a swordfish "
              "hung in the air like a picture, and it isn't as stopped as all that. The glass ones swim up under your feet. The hermits come "
              "out from under a boat that you'd thought was empty. I'd like the road clear. Signed, Tracker Selwen Ash, the Last Beach.",
              [("Stopped Swordfish", 4, "Stopped Swordfish on the Sun Road", SEA), ("Sea-Glass Swimmer", 4, "Sea-Glass Swimmers", SEA),
               ("Boat Hermit", 3, "Boat Hermits in the Standing Waves", SEA), ("Clockwing Gull", 3, "Clockwing Gulls", SEA)],
              "Keep your feet moving, even when you're fighting. Shuffle, if you have to.",
              "Three people came back along it today, and none of them had started to forget their names. Marks are under the board."),
        kills("lads_on_stairs", "They've Come Up Wet",
              "Harbour office paper, with an anchor at the top: these were good lads, and they kept the lamps along the whole of this coast. It seems "
              "that nobody's told them they can stop. They stand all round the bottom of the light with their wicks out, and the cold bits off "
              "the wind get in among them, and the gulls won't leave them be. I'd like to have them all home. Signed, Relief Keeper Osric Vane, "
              "the Light.",
              [("Drowned Lamplighter", 5, "Drowned Lamplighters round the Light", SEA), ("Gust Left Over", 4, "Gusts Left Over", SEA),
               ("Clockwing Gull", 3, "Clockwing Gulls", SEA), ("Boat Hermit", 2, "Boat Hermits by the Light", SEA)],
              "Tell each one that he's relieved. I don't know if they can hear it, but I'd want to be told.",
              "I've ticked them all off on the sheet. It's sunset, so that's the end of their shift. Marks are under the board."),
        gather("cog_feathers", "It Fell Out of a Gull",
               "Soot and fingerprints: a lad brought me a gull, and it'd a feather in it that ticked. I've had that feather apart, and it's the "
               "best spring steel I ever put a file to. It'd be made on the last day, I'd say, by somebody with nothing left to do but take care "
               "over it. I could use a drawer full. Signed, Smith Halgrim Underbough, the Long Lodge.",
               "cb_ss_ticking_feather", 7, "Ticking Feathers from Clockwing Gulls", "Ticking Feather",
               "A steel feather that ticks if you hold it to your ear. It's always the same second.", ["Clockwing Gull"],
               "Wrap them separately, or they start to argue about the time.",
               "Listen to that drawer! It's like having company. Marks are under the board, and I've sharpened something for you."),
        run("waving", "Look In on Everybody",
            "On the back of a sandwich wrapper: I don't like to be a bother. It's only that I've been looking along the beach, and there "
            "are people sat out there by themselves, and nobody's gone to see if they want anything. There's the captain, out in the waves, and "
            "there's the poor man at the lighthouse. There's somebody listening to the wind, too. I can't leave my spot, because the tide'll be "
            "along. Signed, Old Tamsin Reeve, the Last Beach.",
            [("The Standing Waves", "Look in on the Standing Waves", SEA), ("The Light", "Look in on the Light", SEA),
             ("The Round", "Look in on the Round", SEA)],
            "Take them a bit of this sandwich. It's egg, and it's still fresh.",
            "Oh, they're all right, then. Everybody's only waiting. I'll do the same. Marks are under the board, dear."),
    ],
    [
        wanted("under_wave", "Wanted: Whatever Was Under the Wave",
               "There's a sketch on this that somebody's turned to face the board: I went up to paint the big one, the wave that's always about "
               "to fall. You can see right into it if you get the light behind. There's an eye in there. I'd done about half of it when I "
               "saw that it had moved from where I'd put it. I'm going to need somebody to stand between us. Signed, Painter Lisette Morrow, the "
               "Stopped Sea.",
               "Whatever Was Under the Wave", "Kill Whatever Was Under the Wave at the Great One", SEA,
               "Bring as many people as you can. I'd counted three rows of teeth before I ran out of paper.",
               "I've called it a still life. Lisette doesn't make many jokes, I'm told, so do laugh. There's a large pouch for you."),
        kills("quiet_for_wind", "Hush for a Minute",
              "Every word's set well apart from the next: de wind say a name when she come round. I been here a long, long time, and I got de "
              "first bit of it. Den somet'ing scrape, or somet'ing splash, or one of dem birds go tick, tick, tick, and she gone. I only want de "
              "one lap wit' nothin' in de way, mon. Signed, Zul'mara the Listener, the Round.",
              [("Gust Left Over", 5, "Gusts Left Over on the Round", SEA), ("Clockwing Gull", 4, "Clockwing Gulls over the Round", SEA),
               ("Foam-Shell Crab", 3, "Foam-Shell Crabs", SEA), ("Sea-Glass Swimmer", 2, "Sea-Glass Swimmers", SEA)],
              "Do it soft. If you got to shout, shout away from me.",
              "I got two letters more! She say it like it's somebody she late for. Marks under de board, mon, and t'ank you for de quiet."),
        kills("crabs_boots", "They're On My Side of the Rope",
              "A captain's log page, torn out neatly: we're at an angle, which puts the galley near enough on the waterline, and it's as good as "
              "a front door to them. I've had crabs in the flour. I've had a hermit try on the longboat. One of the drowned came aboard with "
              "his lamp and asked the cook for the time, and the cook's given notice. Signed, Captain Idris Fallow, the Standing Waves.",
              [("Foam-Shell Crab", 4, "Foam-Shell Crabs", SEA), ("Boat Hermit", 4, "Boat Hermits", SEA),
               ("Stopped Swordfish", 3, "Stopped Swordfish", SEA), ("Drowned Lamplighter", 3, "Drowned Lamplighters", SEA)],
              "Wipe your boots if you come aboard. We've got standards, even at forty degrees.",
              "I talked the cook round, and it's pie. Marks are under the board, and there's a slice in the box if the crabs haven't found it."),
        gather("bits_of_yellow", "One More Try at the Yellow",
               "There's a smear of nearly the right yellow under every line: it isn't a paint, that's where I've been going wrong. It's a thing, "
               "and you can pick it up. The glass ones have been swimming about in it for so long that it's gone in. If you knock one, there's "
               "a chip comes off with a whole evening in it. I'll need enough to cover a canvas. Signed, Painter Lisette Morrow, the Stopped Sea.",
               "cb_ss_evening_chip", 7, "Evening-Coloured Glass from Sea-Glass Swimmers", "Evening-Coloured Glass",
               "A smooth chip of sea glass. It's warm on the one side, as if the sun had only just gone off it.",
               ["Sea-Glass Swimmer"],
               "Keep them out of a dark pocket. I'd hate them to think that it was over.",
               "That's it, there. No, it's gone, but that was it, that was it for a moment! Marks are under the board. I'll start another."),
        run("bonfire", "Three Good Sits",
            "Unn's hand, one mark at a time: I like a place where you can sit. In my time you didn't sit, because of the bears. There's no bears here, and the sun is always nice. Go and sit at the beach for me, and then at the edge of the gold road, and then go up close to the sun. "
            "Do not sit long. Tell me which was best. Signed, Unn, the Long Lodge.",
            [("The Last Beach", "Sit for a while on the Last Beach", SEA), ("The Sun Road", "Sit for a while on the Sun Road", SEA),
             ("The Sun", "Sit for a while near the Sun", SEA)],
            "If you begin to forget what you had for breakfast, get up.",
            "You say the beach, and I say the beach too. We are right. There are marks, and there's a good rock that I found."),
    ],
    [
        wanted("sunsets_own", "Wanted: The Sunset's Own",
               "A hunter's report, and it's been started four times: I've hunted for him for thirty years and I've never put this down on paper "
               "before. It's beautiful, and it's killed two of ours. It lies in the last of the light like a cat on a wall. It's got the fever, and "
               "if it gets any worse then the light goes with it, and that's the last there is. Signed, Tracker Selwen Ash, the Last Beach.",
               "The Sunset's Own", "Kill the Sunset's Own by the Sun", SEA,
               "Go in a group, go with the sun at your back, and don't stop to admire it.",
               "The light's steadier. I went and stood in it, and I took my hat off, and I don't rightly know who to. There's a large pouch under the board."),
        kills("clear_line", "So That He Can See Me",
              "On a corner of a handkerchief: I've worked out what the trouble is. There's so much between us! There are those fish hanging "
              "about, and the big gulls, and the glass things that catch the sun and dazzle him. He's looking for me, I know that he is. If it was "
              "all cleared out of the way, only for a minute, then he'd see my arm. Signed, Netta Corrigan, the Stopped Sea.",
              [("Stopped Swordfish", 4, "Stopped Swordfish", SEA), ("Clockwing Gull", 4, "Clockwing Gulls", SEA),
               ("Sea-Glass Swimmer", 4, "Sea-Glass Swimmers", SEA), ("Gust Left Over", 2, "Gusts Left Over", SEA)],
              "I'll be ready. I've done my hair again.",
              "It's lovely and clear. I'm sure he's seen me now, he's only got his hands full. Marks are under the board, and God bless you."),
        kills("lodge_door", "Too Much Weather in the Hall",
              "Pinned up with a door key: every time that door opens, some of the last sea in the world comes in with whoever's come. I've had a gust "
              "under the long table that cried until morning. I've had a crab in a guest's boot, and a hermit in the cloakroom who'd taken "
              "a number. Please would somebody thin them out before I run out of hooks. Signed, Keeper Hallaya Ironkey, the Long Lodge.",
              [("Gust Left Over", 5, "Gusts Left Over", SEA), ("Foam-Shell Crab", 4, "Foam-Shell Crabs on the Last Beach", SEA),
               ("Boat Hermit", 3, "Boat Hermits", SEA), ("Drowned Lamplighter", 2, "Drowned Lamplighters", SEA)],
              "Shut the door after you. I say it to everybody, and I'll go on saying it.",
              "It's dry in here, and nobody's crying. I gave the hermit his hat back and he went quietly. Marks are under the board."),
        gather("last_wicks", "The Lamp's Never to Go Out",
               "Very square and very steady: I'll be taking over any minute now, and I'd like to have everything ready. The wicks up there must be "
               "down to nothing. The lads have some on them, in tins, and they've kept them dry, which I think says a lot for them. I'll "
               "see that it stays lit. I'd like him to know it before he puts his coat on. Signed, Relief Keeper Osric Vane, the Light.",
               "cb_ss_dry_wick", 6, "Tins of Dry Wick from Drowned Lamplighters", "Tin of Dry Wick",
               "A flat tin, sealed with tallow. Everything else on him was wet through, and this is bone dry.", ["Drowned Lamplighter"],
               "Take only the tin. If he's got a photograph or a pipe on him, leave him that.",
               "I've lined them all up on the step, a year's worth. He'll see them when he comes down. Marks are under the board."),
        run("everybody_stopped", "What Were They Looking At?",
            "Archivist's print, with a question mark in every margin: nearly everybody who's stopped out there has their face turned the "
            "same way. I've got letters from eleven people who saw it, and they all leave off in the middle of the same word. Would you stand "
            "under the great wave, and on the gold road, and where the wind goes round, and tell me which way you find that you're "
            "facing? Signed, Archivist Pell Quickly, the Long Lodge.",
            [("The Great One", "Stand under the Great One", SEA), ("The Sun Road", "Stand on the Sun Road", SEA),
             ("The Round", "Stand on the Round", SEA)],
            "Don't try to work it out while you're there. Only write down which way.",
            "West, west and west. Well, it's a nice sunset. I'm going to file it as that, and I'm not going to think about it at bedtime. Marks are under the board."),
    ],
])

# =====================================================================================================================
# THE LONG BURNING
# =====================================================================================================================
kills, run, gather, wanted = page("cb_lb_")
ZONES["the_long_burning"] = dict(name=BURN, sets=[
    [
        wanted("inspector", "Wanted: The Inspector of Hedges",
               "It's been stamped with a potato: he measures the iron hedge every day, and it's always the same, because it's iron. "
               "Yesterday he found out that there's a glasshouse. There's a thing growing in it that isn't on his list, and he's gone to "
               "fetch his good shears. He's nine feet tall. I'm not telling you this, and I was never at this board. Signed, nobody at "
               "all, Third Class.",
               "The Inspector of Hedges", "Kill the Inspector of Hedges at the Iron Hedge", BURN,
               "Bring a group, and don't fill anything in, whatever he hands you.",
               "I've put him down as on leave. There's a form for it, and I approved it myself. There's a large pouch under the board."),
        kills("ash", "It Settles on the Leaves",
              "A gardener's hand, and she's pressed a dead leaf into the fold: every morning I wipe down the glass, and by noon I can't see "
              "through it. The brooms sweep the ash up, and the chained ones breathe it out again, and the paving gets up and walks about and "
              "shakes itself. That tree has been alive for a thousand years by somebody wiping a window. I'd like one clear day. Signed, "
              "Glasshouse Keeper Ilvara, the Glasshouse.",
              [("Broom Imp", 5, "Broom Imps on the highway", BURN), ("Chained Flame", 4, "Chained Flames", BURN),
               ("Paving Infernal", 3, "Paving Infernals", BURN), ("Old Kennel Hound", 2, "Old Kennel Hounds", BURN)],
              "Don't tell them what it's for. They'd want to come and see it.",
              "The sun came in. It isn't much of a sun, but the leaves turned over to look at it. Marks are under the board."),
        kills("look_busy", "Bring Your Own Paperwork",
              "A marksman's note, written on the back of a parking permit: the constables have started asking questions. I don't think they mean "
              "to do anything about the answers, but there's always one who's keen. The toll men are worse, because they're paid by the head. "
              "I've got four hunters in there under borrowed names, and I'd like to get them out by tonight. Signed, Marksman Korrin Vael, the "
              "Outer Gate.",
              [("Street Constable, Second Class", 5, "Street Constables, Second Class", BURN), ("Toll Collector", 4, "Toll Collectors at the Crossing", BURN),
               ("Cadet of the Ninth", 3, "Cadets of the Ninth", BURN), ("Broom Imp", 2, "Broom Imps who saw you", BURN)],
              "Hold up a piece of paper as you walk. It can be this one.",
              "All four are out, and one of them's been promoted. She's very embarrassed about it. Marks are under the board."),
        gather("candle_ends", "Anything That Burns Gold",
               "Lamp black on the edges: there's a sort of a dribble that comes off the chained ones when they're tired, and it sets like wax. It's "
               "green while it's on them. I took a bit home and I lit it, and I had to sit down, because for about as long as a sneeze "
               "it was gold. I want to see if it does it twice. Signed, Lampman Dorrien, the Old Quarter.",
               "cb_lb_flame_wax", 7, "Flame Wax from Chained Flames", "Flame Wax",
               "A lump of green wax that's warm all the way through. There's a thread of gold right down in the middle.", ["Chained Flame"],
               "Let it cool before you put it in your bag. I've lost two coats finding that out.",
               "It does it twice. It does it every time! I've had all of the neighbours in. Marks are under the board."),
        run("history_walk", "A Walk Round the Glorious Victory",
            "Schoolroom hand, with one word underlined very lightly: my class has to write about the places where it was won. They'll copy it "
            "out of volume nine, as I did. It'd be better if they had it from somebody who's stood there. Go to the burning moon, and to the "
            "fields, and to the parade ground, and tell me one true thing about each. I can read it out as if it was arithmetic. Signed, "
            "Mistress Sathrelle, the Academy.",
            [("The Burning Moon", "Find one true thing at the Burning Moon", BURN), ("The Fields", "Find one true thing in the Fields", BURN),
             ("The Parade Ground", "Find one true thing on the Parade Ground", BURN)],
            "It needn't be a big thing. They notice the small ones more.",
            "I told them that it used to be a lake. One of them put her hand up and asked if it was deep. Marks are under the board."),
    ],
    [
        wanted("last_bonfire", "Wanted: The Last Bonfire",
               "The writing's faint, and he's had to stop to rest: it's in the middle of the old lake. They lit it on the night that they won, "
               "with everything that people had been holding. It's never been let go out. There are things in it that're still trying to say something, "
               "and I'm too old now to go and stand there and not be able to help. Signed, Grandfather Ellandor, the Old Quarter.",
               "The Last Bonfire", "Kill the Last Bonfire on the Burning Moon", BURN,
               "Take your friends with you. It's hot, and it's sadder than you'd think.",
               "It went out. I could see it from my window, the whole night, and it was dark there. There's a large pouch for you, and thank you."),
        kills("kennels", "They Were Somebody's Dogs",
              "Red chalk on a torn poster: they've been let go wild, the kennel hounds, because nobody can remember what they were for. They've "
              "got the fever, and they come round the Old Quarter at night and cry at the doors. A constable follows them to write it down. An "
              "infernal follows the constable, and it treads on the beds. Signed, Lampman Dorrien, the Old Quarter.",
              [("Old Kennel Hound", 5, "Old Kennel Hounds", BURN), ("Paving Infernal", 3, "Paving Infernals", BURN),
               ("Street Constable, Second Class", 3, "Street Constables, Second Class", BURN), ("Chained Flame", 3, "Chained Flames in the Fields", BURN)],
              "Be quick, for the hounds' sake. They still sit if you say it in a firm voice.",
              "It's been a quiet night. There's a child here who slept straight through for the first time. Marks are under the board."),
        kills("cellar_door", "The Aldermen Are At Lunch",
              "Tidy, and the signature's been cut off: they've been at lunch since the spring. They come out red to the elbows, and they pat "
              "you on the head, and they ask what year you were born. Two of my toll men have joined them. The cadets stand guard on the cellar, "
              "and the imps carry the plates. I'm only a clerk, and I don't want to be asked to stay for the pudding. Signed, a clerk, the "
              "Crossing.",
              [("Wine-Fed Alderman", 4, "Wine-Fed Aldermen", BURN), ("Toll Collector", 3, "Toll Collectors", BURN),
               ("Cadet of the Ninth", 4, "Cadets of the Ninth", BURN), ("Broom Imp", 4, "Broom Imps", BURN)],
              "If one of them offers you a glass, say that it's your birthday, and you've had yours already.",
              "It's gone very quiet at that table. I've sent the bill to the Governor. Marks are under the board, in an envelope with somebody else's name on it."),
        gather("old_words", "Scraps, If You Find Any",
               "Pencil, so small that you'd think it was dirt: they burn the pages, but it's the cadets who carry them down to be burned, and they "
               "aren't careful. Bits get stuck in their belts. I've got eleven words so far that aren't in the dictionary. I don't know what "
               "you do with a picnic, but I like how it looks. I'd like some more. Signed, somebody at the Academy.",
               "cb_lb_page_scrap", 7, "Singed Scraps of Page from Cadets of the Ninth and Constables", "Singed Scrap of Page",
               "Most of a sentence, brown at the edges. There's a word on it that nobody here's used in a thousand years.",
               ["Cadet of the Ninth", "Street Constable, Second Class"],
               "Put them inside your sock. They check everywhere else.",
               "This one says 'snowball', and is that an animal? Don't tell me, I'd like to guess for a bit. Marks are under the board, inside a sock."),
        run("straight_line", "Is It Straight From There?",
            "Written with something that had soil on it: I've dug this line for thirty years and I've only ever seen it from inside. They say that "
            "it's very straight. You'd have to be up by the academy to tell, or over by the hedge. And if you went to the gate you could see "
            "the whole length of it. I'd just like to know. Signed, Digger Talwen, the Fields.",
            [("The Academy", "Look at the line from the Academy", BURN), ("The Iron Hedge", "Look at the line from the Iron Hedge", BURN),
             ("The Outer Gate", "Look at the line from the Outer Gate", BURN)],
            "You can tell me if it isn't. I'd be sorry, but I'd rather know.",
            "There's a bit of a wobble by the third post? That'll be my dad. He'd a bad shoulder that year. I'm glad you told me. Marks are under the board."),
    ],
    [
        wanted("employee", "Wanted: Employee of the Age",
               "Filled out in triplicate, and this is the third copy: he has collected the toll at the Crossing for one thousand years. He hasn't been late, he hasn't been ill, and nobody's thanked him for it. This morning somebody walked past him with a letter held up, and he's decided that everybody must now pay for that, including the rest of us. Signed, Third Under-Clerk Vrizz, "
               "the Crossing.",
               "Employee of the Age", "Kill the Employee of the Age at the Crossing", BURN,
               "Bring a group, and exact change, in case it helps.",
               "They gave his job to a rope with a sign on it. I went and thanked the rope. There's a large pouch under the board."),
        kills("glasshouse_road", "A Way In That Nobody's Watching",
              "Korrin's hand, in a hurry: a whole class is going to see the apple tree. It was the teacher's idea, and it's the bravest thing that I've "
              "seen anybody do in any age. They'll walk two by two and say that it's for sums. I want nobody on that road tonight who's able to "
              "count children. That's the constables, the hounds, the paving and the brooms. Signed, Marksman Korrin Vael, the Outer Gate.",
              [("Street Constable, Second Class", 4, "Street Constables, Second Class", BURN), ("Old Kennel Hound", 4, "Old Kennel Hounds", BURN),
               ("Paving Infernal", 3, "Paving Infernals", BURN), ("Broom Imp", 3, "Broom Imps", BURN)],
              "Do it well before the bell, and then go and stand somewhere else and look bored.",
              "They each had a go at smelling it. They've been told that it was arithmetic. Marks are under the board."),
        kills("hot_street", "The Street's Got Up Again",
              "A long complaint, and all the way round the edge of the page: I was born in this house and I'd like to be able to get to it. The "
              "road stood up on Tuesday and went off to the hedge. There's a chained flame where it used to be. The toll man says that I can't "
              "cross, because there's no road, and he's charged me for asking. Signed, an old lady with a stick, the Old Quarter.",
              [("Paving Infernal", 4, "Paving Infernals", BURN), ("Chained Flame", 4, "Chained Flames", BURN),
               ("Toll Collector", 4, "Toll Collectors", BURN), ("Wine-Fed Alderman", 2, "Wine-Fed Aldermen who voted for it", BURN)],
              "When you've done, lie the road down the right way up, please. Last time the numbers were backwards.",
              "I walked home on it. I'd only gone out for a loaf, and that was in the spring. Marks are under the board, dear."),
        gather("red_corks", "What They've Been Drinking",
               "Set out like a tracker's list: every alderman's got a cork or two about him, sealed in red. I've drawn the seal, and I've sent it "
               "down to the lodge, and I had an answer inside the hour, and he doesn't answer anybody inside the hour. He wants all the ones there "
               "are. He didn't put a joke in, so I'm asking you as nicely as I can. Signed, Marksman Korrin Vael, the Outer Gate.",
               "cb_lb_red_cork", 6, "Red-Sealed Corks from Wine-Fed Aldermen", "Red-Sealed Cork",
               "A cork with a blob of dark red wax on the end. It smells of roses, and then of something that isn't roses.", ["Wine-Fed Alderman"],
               "Don't smell them for long. You start to think about people who've been rude to you.",
               "He set them in a row on the arm of his chair, and he looked at them. Then he asked who'd found them. Marks are under the board."),
        run("quiet_corners", "Where They Don't Look",
            "Cross-hatched, like a map that's pretending to be a doodle: the lodge has got people hidden in this age, and I need to know which corners "
            "are still safe. Go by the Old Quarter first. Then the glasshouse. Then walk down through the fields as if you were lost, and see "
            "if anybody writes it down. Signed, Marksman Korrin Vael, the Outer Gate.",
            [("The Old Quarter", "See if the Old Quarter's still safe", BURN), ("The Glasshouse", "See if the Glasshouse is still safe", BURN),
             ("The Fields", "See if the Fields are still safe", BURN)],
            "If somebody stops you, ask them for directions. They love to be asked for directions.",
            "All three, and one of the diggers gave you half his lunch? They're good people. They always were. Marks are under the board."),
    ],
])

# =====================================================================================================================
# OLD ORGRIMMAR (the Grown-Over City and Under the Drag)
# =====================================================================================================================
kills, run, gather, wanted = page("cb_oo_")
ZONES["old_orgrimmar"] = dict(name="Old Orgrimmar", sets=[
    [
        wanted("ironjaw", "Wanted: Old Ironjaw",
               "It's on oilcloth, so that it doesn't matter when it gets wet: I take people over to the Oak, and I bring them back, and it's a "
               "nice job. There's a big old jaw lives under the auction house. My mother used to throw him a loaf, and he'd leave us alone. This "
               "year he's not been taking the loaf. He took the back off the boat. Signed, Ferrywoman Urda, the Drowned Market.",
               "Old Ironjaw", "Kill Old Ironjaw in the Drowned Market", CITY,
               "Bring a few of you, and sit in the middle of the boat.",
               "I threw a loaf in anyway, for old times' sake. It's still floating there. There's a large pouch under the board."),
        kills("up_and_down", "It's Not Safe to Fetch Water",
              "Chalked up by whoever's turn it was: motion carried, forty to three, that the way down wants clearing. There's rats on the stair and "
              "there's ooze on the rats. Up top it's wolves by the gate and those iron lads who creak, and Auntie Belg had to come home the "
              "long way with the washing. We asked for hands up, and nobody's went up, so it's going on the board. Signed, Moot-Speaker Karga, Under "
              "the Drag.",
              [("Drag Rat", 4, "Drag Rats", DRAG), ("Seepwater Ooze", 3, "Seepwater Oozes", DRAG),
               ("Moss-Back Wolf", 4, "Moss-Back Wolves", CITY), ("Rust Walker", 3, "Rust Walkers", CITY)],
              "There's one rat called Susan. She's got a ribbon on. Leave her be, or there'll be a meeting.",
              "Thanks were voted, and it was unanimous, and then we voted on a cake. Marks are under the board."),
        kills("still_on_watch", "Two Hundred Years Is Long Enough",
              "A marksman's quick note: they challenge me every morning, and I give them the same name, and it's still not on the list. The ivy's in "
              "them now, and it's stopped letting them recognise a friend. The iron ones just walk and walk. Then there's the flowers, and the red "
              "cats, who've got no manners at all. I'd like to see that wall stood down. Signed, Marksman Telleron, the Gate That Fell In.",
              [("Ivy Guard", 5, "Ivy Guards", CITY), ("Rust Walker", 4, "Rust Walkers", CITY),
               ("Strangler Bloom", 3, "Strangler Blooms", CITY), ("Rust-Red Stalker", 2, "Rust-Red Stalkers", CITY)],
              "Salute them, if you've got a hand free. They were good soldiers, and they did wait.",
              "I said good morning, and there was only the tree. I said it to the tree. Marks are under the board."),
        gather("old_nails", "I Could Sell a Barrel of Those",
               "In very large letters, by somebody who doesn't see too well: I've had a customer! He wanted nails. I looked him in the eye, and I had to tell "
               "him that there were none, and I didn't sleep. The rust men have them, in their boots and their belts, good square-cut ones "
               "from my grandfather's day. You bring me those, and I'll put them out in the window. Signed, Old Gorrum, the Last Open Shop.",
               "cb_oo_square_nails", 8, "Square-Cut Nails from Rust Walkers", "Square-Cut Nail",
               "It's two hundred years old and it's as straight as the day it was made.", ["Rust Walker"],
               "Mind how you carry them. I've got a paper bag somewhere, I've been saving it.",
               "Look at that! That's a full barrel, that is. If he comes back, I'll be ready for him. Marks are under the board, and mind the step."),
        run("lamps_top_to_bottom", "Three Lamps Short",
            "Lamp oil on the corners: I can't leave the street, not with four of them gone. But I've got the feeling there's a light on where there shouldn't be. "
            "Would you look along the Slit for me, and through the mushroom rooms, and down the Long Stair as far as you fancy? You'll know "
            "one of mine. They've all got a number scratched in the foot. Signed, Lamplighter Rukk, Lamp Street.",
            [("The Slit", "Look for a lamp in the Slit", DRAG), ("The Mushroom Rooms", "Look for a lamp in the Mushroom Rooms", DRAG),
             ("The Long Stair", "Look for a lamp on the Long Stair", DRAG)],
            "If the light moves when you do, it isn't one of mine, and you should come away.",
            "That's number eleven, that is, he always did smoke. I'll fetch him in the morning. Marks are under the board."),
    ],
    [
        wanted("queen_roost", "Wanted: The Queen of the Roost",
               "It's scratched on a bit of eggshell as big as a plate: she never liked me, and I never minded. But she got de fever, mon, and she t'rowin' "
               "her own young ones off de ledge. I been catchin' dem in a blanket. I'm sixty-one, and I can't be runnin' about wit' a blanket all day, and I can't do de other t'ing neither, because I known her since she was an egg. Signed, Roostkeeper Jinsi, the Roost.",
               "The Queen of the Roost", "Kill the Queen of the Roost", CITY,
               "Take a group, and watch de tail. De tail's de part dey put in de songs.",
               "De young ones all asleep on my bed. I got nowhere to sit. Dere's a big pouch for you, under de board."),
        kills("orchard", "Things That Eat Beekeepers",
              "Honey on the paper, and a dead bee: it's the best orchard in Kalimdor, and today I can't get into it. The flowers have come up through the "
              "east row with their mouths open. The kodo have eaten the west row, tree and all. There's a wolf asleep in my second-best hive, "
              "and the wyverns come down for the wolf. Signed, Beekeeper Orrasha, the Orchard.",
              [("Strangler Bloom", 4, "Strangler Blooms in the Orchard", CITY), ("Fern Kodo", 4, "Fern Kodo in the Orchard", CITY),
               ("Moss-Back Wolf", 3, "Moss-Back Wolves", CITY), ("Roost Wyvern", 3, "Roost Wyverns", CITY)],
              "Walk slowly near the hives, and hum. They like something with a tune to it.",
              "All nineteen are flying. I've left a comb with your marks, under the board, and nobody's been stung who didn't deserve it."),
        kills("long_stair_daily", "They Can Hear Us Having Supper",
              "Written on a cushion cover: I've got the top step, and I keep it. It's been breathing down there again. The lurkers can't see, but "
              "they can hear a spoon. Then the thieves come up behind the lurkers, and the lads who dug come up behind the thieves, and "
              "I knew those lads. I'd take it as a kindness if you went down before the soup's served. Signed, Stairkeeper Grathnok, the Long Stair.",
              [("Blind Cave Lurker", 4, "Blind Cave Lurkers", DRAG), ("Lamp Thief", 4, "Lamp Thieves on the Long Stair", DRAG),
               ("Fevered Digger", 3, "Fevered Diggers", DRAG), ("Spore Creeper", 3, "Spore Creepers in the Mushroom Rooms", DRAG)],
              "Take your boots off for the first flight. They don't expect socks.",
              "We had the soup, and somebody dropped a spoon, and we all stopped, and nothing happened. Marks are under the board."),
        gather("banner_thread", "Red, If There's Any Red",
               "There's a pin still in it: it's a wedding, so it's got to be red. I've done them in green and I've done them in brown, and you can't "
               "get married in brown. The old guards up on that wall have still got a bit of tabard on them, under the leaves. It's good dye, "
               "is that. They must've meant it to be looked at. Signed, Seamstress Olba, Lamp Street.",
               "cb_oo_red_tabard", 6, "Scraps of Red Tabard from Ivy Guards", "Scrap of Red Tabard",
               "A hand's width of good red wool, with a bit of ivy growing through the weave.", ["Ivy Guard"],
               "Pick out the ivy before you fold it. It'll root in your pocket.",
               "She cried when she saw it, and then he cried, and I had to go and stand in the pantry. Marks are under the board."),
        run("vote_on_view", "Item Four, Where to Have the Picnic",
            "Minutes of the meeting, with a gravy ring on them: there's to be a picnic up top on the first fine day. Some want the orchard, and some want the "
            "avenue, where you can put your feet in the river. There's one who wants the Hall of Nobody, because it's got a chair. Nobody's been up "
            "to look, and you can't vote on what you've not seen. Signed, Moot-Speaker Karga, Under the Drag.",
            [("The Orchard", "Look at the Orchard for a picnic", CITY), ("The Avenue", "Look at the Avenue for a picnic", CITY),
             ("The Hall of Nobody", "Look at the Hall of Nobody for a picnic", CITY)],
            "See if there's shade, and somewhere flat for my mother.",
            "The orchard's got it, forty-one to two. You're invited, and that took us an hour and a half. Marks are under the board."),
    ],
    [
        wanted("dug_down", "Wanted: The Foreman Who Dug Down",
               "The ink's run, and he's gone over it again: his name's Borrag. He taught me to play knucklebones. He heard somebody knock on the "
               "other side of that wall, and he took five lads through it, and he's the one that's come back up as far as the door. He's still got "
               "the pick. He asked me through the gap if we'd mind if he let somebody in. Signed, Doorwatcher Yarrok, the Last Door.",
               "The Foreman Who Dug Down", "Kill the Foreman Who Dug Down at the Last Door", DRAG,
               "Bring a group. Don't knock, whatever you do. He's been listening for it.",
               "I've put his knucklebones on the ledge by the door. I'll be here if anybody else knocks. There's a large pouch for you."),
        kills("floor_by_floor", "Bottom to Top, Before Bedtime",
              "Four kinds of handwriting, because they passed it round: the baker's got ooze under his ovens. The mushroom man's got creepers. The "
              "lamplighter's got thieves, and he's up to a hundred and thirty-four. And there's the rats, but we've agreed to differ on those, so "
              "only do the ones without a name. Signed, everybody on Lamp Street, Under the Drag.",
              [("Seepwater Ooze", 4, "Seepwater Oozes", DRAG), ("Spore Creeper", 3, "Spore Creepers", DRAG),
               ("Lamp Thief", 4, "Lamp Thieves", DRAG), ("Drag Rat", 4, "Drag Rats without a name", DRAG)],
              "Start at the Warm End, dear. You can leave your coat by the ovens.",
              "Everybody's coming out on their step to say thank you, and it's taken an hour to get you to the board. Marks are under it."),
        kills("cold_forges", "Clover Up to Your Knees",
              "A smith's thumbprint in soot: I've got a kiln that wants charcoal, and the last good stack of it in the city's in the Cold Forges. I went "
              "to fetch some. There's red cats in there that used to sleep on my feet, and they looked at me like I was a mouse. The iron men are "
              "in there too, and the guards, all round the big anvil. Signed, Tinker-Smith Darga, the Last Open Shop.",
              [("Rust-Red Stalker", 5, "Rust-Red Stalkers in the Cold Forges", CITY), ("Rust Walker", 4, "Rust Walkers in the Cold Forges", CITY),
               ("Ivy Guard", 3, "Ivy Guards", CITY), ("Fern Kodo", 2, "Fern Kodo in the way", CITY)],
              "If one of them's got a bell on, she's called Button. She's the only one that never went funny.",
              "I've lit the kiln, and Button's asleep on top of it. Marks are under the board, and I've mended your buckle."),
        gather("blue_ones", "De First Kind of Blue",
               "It smells very strongly of butter: I told you, dere's blue, and dere's blue. My eyes ain't what dey was, and de creepers been rollin' in de "
               "good patch. So what you do is, you knock de caps off de creeper. De good ones stick to him and de bad ones slide off. My brother "
               "found dat out, and it was de last clever t'ing he did. Signed, Mushroomer Tizo, the Mushroom Rooms.",
               "cb_oo_good_blue", 7, "Good Blue Caps from Spore Creepers", "Good Blue Cap",
               "A fat blue mushroom that smells of butter before it's been anywhere near any.", ["Spore Creeper"],
               "If your grandma talk to you on de way back, be nice to her, and put dat one down.",
               "Dey all good! You got a nose, mon. Sit, I'll get de pan. Marks under de board."),
        run("old_words_wall", "The Signs I Haven't Read",
            "Every letter's drawn like a picture of a letter: I'm the only one who can read, so I get to say what the signs say, and I've been thinking that I "
            "ought to check. There's one at the gate. There's one over the quiet lodge, in the shamans' valley, and one in the open pens with a "
            "drawing of a boar. Copy down the shapes for me. Don't tell anybody that I asked. Signed, Reader Mishka, the Last Open Shop.",
            [("The Gate That Fell In", "Copy the sign at the Gate That Fell In", CITY), ("The Quiet Lodge", "Copy the sign at the Quiet Lodge", CITY),
             ("The Open Pens", "Copy the sign at the Open Pens", CITY)],
            "Do the little marks as well. I think that the little marks might be important.",
            "It says 'Welcome.' All three of them do. Well, that's what I'm going to say. Marks are under the board."),
    ],
])

# =====================================================================================================================
# THE RED COURT
# =====================================================================================================================
kills, run, gather, wanted = page("cb_rc_")
ZONES["the_red_court"] = dict(name=COURT, sets=[
    [
        wanted("late_to_dinner", "Wanted: The Man Who Was Late to Dinner",
               "Small and even, with nothing crossed out: he was eleven minutes late, and he'd brought flowers to say sorry. He's been kept on the "
               "Ministers' Walk ever since with the flowers in his hand. He believes that if he can only get there he'll be let off, so he runs, and he goes straight through whoever's in the way. He's killed two of my hunters like that. Signed, Ranger Isolde Thorne, the South "
               "Gate.",
               "The Man Who Was Late to Dinner", "Kill the Man Who Was Late to Dinner on the Ministers' Walk", COURT,
               "Take a full group, and set off in good time.",
               "I put the flowers in some water. It seemed the thing to do. There's a large pouch under the board."),
        kills("the_staff", "Mind the Staff",
              "Isolde's hand, and there's a second line under some of the words: the guards I can walk past. It's the household that worries me. The "
              "stewards count the spoons and then they count us. The ladies smile, and the courtiers bow, and somebody's gone by morning. I've got "
              "two people in there who need to walk out by the west gate at noon with nobody to see them go. Signed, Ranger Isolde Thorne, the "
              "South Gate.",
              [("Oxblood Courtier", 4, "Oxblood Courtiers", COURT), ("Lady-in-Waiting", 3, "Ladies-in-Waiting", COURT),
               ("Silver-Fingered Steward", 3, "Silver-Fingered Stewards", COURT), ("Lacquered Guard", 4, "Lacquered Guards at the West Gate", COURT)],
              "Say 'excuse me' first. It costs you nothing, and it does make them stop.",
              "They're both out. One of them hasn't spoken yet, but she's eaten some soup. Marks are under the board. Thank you."),
        kills("clean_sheets", "Not On My Clean Sheets",
              "Bleach has taken half the ink away: they've been at it again. I'd nine sheets on the line and every one was white, near enough. Then the "
              "collars came over, dripping. A hound came through after them and shook itself. The wall's grown over my drying green as well, and "
              "it's in flower, and it drops its petals, and you'll never guess what colour. Signed, Laundress Perpetua, the Laundry.",
              [("Collared Mosquito", 5, "Collared Mosquitoes", COURT), ("Red Glass Hound", 3, "Red Glass Hounds", COURT),
               ("Rose Wall", 4, "Rose Walls", COURT), ("Silver-Fingered Steward", 2, "Silver-Fingered Stewards who complained", COURT)],
              "Don't use the front step, I've just done it. I've always just done it.",
              "I got one of them white, really white! I've folded it up and I've hidden it. Marks are under the board, love."),
        gather("thorns", "Thorns Are the Only Part That's Honest",
               "A gardener's hand, and he's bled on it, a little: the wall's folded over another nine trees in the night. It's grown out of what was "
               "spilled, and it doesn't care for pruning. I take the thorns off first, so that I can get in to the labels. She's asked me where "
               "they've all gone. I told her that they drop. I need them out of here, please. Signed, Rosarian Emmerich, the Orchard of Names.",
               "cb_rc_glass_thorn", 7, "Long Red Thorns from Rose Walls", "Long Red Thorn",
               "It's as long as a finger, and you can see through it. It leans a little toward your hand.", ["Rose Wall"],
               "Carry them point down, and don't let them hear you count.",
               "Nine labels, and nine names, and I've got them all written on my arm. Marks are under the board, and do go carefully."),
        run("tell_me_windows", "Would You Count Some For Me?",
            "Candle wax, and a very straight margin: I do four thousand and nine windows, and I do them all by myself. Lately I've been getting a "
            "different number at the end. I daren't go back and look, because I'd be late with the rest. If you were walking down the long gallery, "
            "and through the guests' gardens, and over by the empty quarter, you might just count. Signed, Madame Odile, the Red Court.",
            [("The Long Gallery", "Count the windows in the Long Gallery", COURT), ("The Guests' Gardens", "Count the windows in the Guests' Gardens", COURT),
             ("The Empty Quarter", "Count the windows in the Empty Quarter", COURT)],
            "Don't look in. I made that mistake with number nine hundred and twelve.",
            "Then it's four thousand and ten. Somebody's moved in. Oh, I do hope that they're only visiting. Marks are under the board."),
    ],
    [
        wanted("same_red", "Wanted: The Lady Who Wore the Same Red",
               "In a clerk's hand that's a shade less steady than usual: the offence was a dress. She'd no way of knowing, and she'd had it made "
               "specially. The sentence was that she should wear it always. She walks in the Guests' Gardens, and she'll ask you what you think of it. "
               "I've entered eighty-one people who gave her an answer. Signed, a clerk, who'd be obliged if you burned this.",
               "The Lady Who Wore the Same Red", "Kill the Lady Who Wore the Same Red in the Guests' Gardens", COURT,
               "Take a group, and wear something dull. I can't stress that enough.",
               "I've closed the entry. I'm allowed to do that when they're dead. It was a very nice dress, you know. There's a large pouch for you."),
        kills("quiet_gate", "Somebody Left the Gate Open",
              "In pencil, on the back of a dinner menu: I've found the east gate, and it's not locked. I've been here for some weeks and I'm fairly "
              "sure now that I'm not being shown a house. But there's a guard on it, and there are those insects, and a pack of dogs you can see "
              "the wall through. I only need a quarter of an hour. Signed, Mr Harker, a solicitor's clerk.",
              [("Lacquered Guard", 5, "Lacquered Guards at the East Gate", COURT), ("Collared Mosquito", 4, "Collared Mosquitoes", COURT),
               ("Red Glass Hound", 3, "Red Glass Hounds", COURT), ("Oxblood Courtier", 2, "Oxblood Courtiers", COURT)],
              "I shall be behind the third urn with my bag. I've left my landlady's address in it, in case.",
              "I got as far as the road! Then I found that I'd left my notebook, and I went back for it. I know, I know. Marks are under the board."),
        kills("cut_it_back", "It Was Over the Path by Breakfast",
              "He's written it small, and round the edge of a seed packet: the wall's come across the path, and the dogs have come through the wall, and they dig. I'd only just put a family in, and I'd got the label straight. There's a steward behind them with a rake, making it all look "
              "as it should. The ladies like to come and watch it bloom. I'd like one morning without any of them. Signed, Rosarian Emmerich, "
              "the Orchard of Names.",
              [("Rose Wall", 5, "Rose Walls in the Orchard of Names", COURT), ("Red Glass Hound", 4, "Red Glass Hounds", COURT),
               ("Silver-Fingered Steward", 3, "Silver-Fingered Stewards", COURT), ("Lady-in-Waiting", 2, "Ladies-in-Waiting", COURT)],
              "If you knock a label off, prop it back up against the right one. They're all somebody.",
              "I had the morning. I read every one of them out loud. Marks are under the board."),
        gather("dance_cards", "Everybody Who Was at the Ball",
               "An apologetic hand, and somebody's else's paper: I thought that if I could find my dance card, then I could prove I was only a guest. The "
               "ladies have them, they've got bundles of them, tied up with red string. They've kept every one. It'd have my wife's name on it, "
               "as well, for the second waltz. I should like to have that. Signed, Sir Anselm Roth, the Kneeling Court.",
               "cb_rc_dance_card", 6, "Old Dance Cards from Ladies-in-Waiting and Courtiers", "Old Dance Card",
               "It's a little folded card with a pencil on a thread. All of the names have been crossed out but one.",
               ["Lady-in-Waiting", "Oxblood Courtier"],
               "You'll know hers. She always wrote it with a little boat on the end.",
               "It's the third one down. Look, there's the boat. I think I'll sit here for a bit. Marks are under the board."),
        run("say_please_walk", "Three Doors That Remember Me",
            "Isolde's, and it's written like a dare: I was rude to a door in this city, once, when I was new. I've gone round it since. I'd like to know if "
            "it's still angry. There's one in the long gallery, there's one by the kneeling court, and there's one along the Ministers' Walk, and I can't "
            "remember which. Say good evening to each one and tell me what happens. Signed, Ranger Isolde Thorne, the South Gate.",
            [("The Long Gallery", "Say good evening to the door in the Long Gallery", COURT), ("The Kneeling Court", "Say good evening to the door at the Kneeling Court", COURT),
             ("The Ministers' Walk", "Say good evening to the door on the Ministers' Walk", COURT)],
            "Good evening, mind. Never good night. They take it the wrong way.",
            "The middle one creaked? That's it, then. I'll take it some oil. Marks are under the board, and you've got lovely manners."),
    ],
    [
        wanted("second_hound", "Wanted: Her Second-Best Hound",
               "A hunter's mark, and a map drawn from memory: that hound's been put out every night this week, and it hasn't been let back in. It knows it's "
               "the second best. I've never seen an animal so unhappy, and I've never seen one so quick. It's had three of ours at the "
               "Kneeling Court, and it laid them all out by the steps, in a row, for her to find. Signed, Ranger Isolde Thorne, the South Gate.",
               "Her Second-Best Hound", "Kill Her Second-Best Hound at the Kneeling Court", COURT,
               "Bring a group. When it's nearly over, it'll look at the door. Don't let that stop you.",
               "It's a clean thing that you did, and I'd have done it for any dog. There's a large pouch under the board."),
        kills("terms_and_conditions", "Regarding Clause Nine",
              "Legal paper, with the crest cut off: I've been through it again, and there's a clause that says the household shall be kept at its present "
              "number. It doesn't say what happens if it isn't. I'm an old man and I'd like to find out. The courtiers count, and so do the ladies, "
              "the stewards and the guards. I'll be at my desk. Signed, a former minister of Vael Roth.",
              [("Oxblood Courtier", 5, "Oxblood Courtiers", COURT), ("Lady-in-Waiting", 3, "Ladies-in-Waiting", COURT),
               ("Silver-Fingered Steward", 3, "Silver-Fingered Stewards", COURT), ("Lacquered Guard", 3, "Lacquered Guards", COURT)],
              "Keep a tally as you go, please. It has to be exact, or it's no use to me.",
              "They were all back by the evening. So it does say, only not in words. I'm obliged to you. Marks are under the board."),
        kills("night_flowers", "The Far End, Where It's Quiet",
              "Madame Odile's straight margin again: I finish at the empty end, and I've always liked it, because there isn't anybody there to nod to. It's not empty now. "
              "The hounds have moved in, and the roses have gone up over the doors, and the insects get into my tapers. And yesterday there was a "
              "courtier, standing under a window, looking up at it. Signed, Madame Odile, the Empty Quarter.",
              [("Red Glass Hound", 5, "Red Glass Hounds in the Empty Quarter", COURT), ("Rose Wall", 4, "Rose Walls in the Empty Quarter", COURT),
               ("Collared Mosquito", 3, "Collared Mosquitoes", COURT), ("Oxblood Courtier", 2, "Oxblood Courtiers", COURT)],
              "Go before I do, if you'd be so kind. I'm there at midnight, on the dot.",
              "I did the whole street in peace, and I took my time over the last one. Marks are under the board."),
        gather("red_glass", "A Dog You Can See Through",
               "Halgrim's thumb again, in soot: I've been sent a tooth, and it's glass. It's red all the way through, and I dropped a hammer on it, and I had to "
               "mend the hammer. There's a lass who hunts in that court who says there's a whole pack of dogs made out of the stuff. I don't like where "
               "it's come from. But it holds an edge like nothing I've seen. Signed, Smith Halgrim Underbough, the Long Lodge.",
               "cb_rc_glass_tooth", 7, "Red Glass Teeth from Red Glass Hounds", "Red Glass Tooth",
               "A long red tooth that rings like a wine glass if you tap it. It goes on ringing for a bit too long.", ["Red Glass Hound"],
               "Wrap them up in wool. If you put two together, they sing, and nobody in here got any sleep last time.",
               "I'll have to work out in the yard with these. Drusha's wyverns won't come near me. Marks are under the board."),
        run("how_was_it", "Tell Me What It Looked Like Before",
            "The Clerk's own hand, and for once there isn't a date on it: I've got it all down, who they were and what they did. What I haven't got "
            "is what it was like. I sat down to write it, and I found I couldn't remember if there'd been trees. Go to the west gate, and to the "
            "laundry, and to the orchard, and see if you can tell what was there first. Signed, a clerk, the Red Court.",
            [("The West Gate", "Look for what was at the West Gate", COURT), ("The Laundry", "Look for what was at the Laundry", COURT),
             ("The Orchard of Names", "Look for what was at the Orchard of Names", COURT)],
            "Look low down. She's had everything painted, but nobody ever does behind the pipes.",
            "It was a school? Yes, there was a school, and there was a bell. I'd forgotten the bell. Marks are under the board."),
    ],
])
