"""
Callboard dailies, batch L: the first three ages of the Caverns of Time (tools/callboard_content.py has the rules;
docs/caverns_of_time_brief.md). An age is one page on the board, even where it's two maps deep.

The posters are the Long Lodge's hunters, the towns' people, and folk from inside the ages who've handed a note to somebody
walking back up. They only say what they already say when you talk to them. The Long Hunt's rule holds here too: take what's
gone sick or gone for somebody, and leave what's well. Nothing here points at a hidden place, and nobody in the festival or
the quiet world ever learns what's coming or what didn't.
"""
from tools.callboard_content import BOSS, F, K, X, ZONES

SHORE, HILLS = "The Unnamed Shore", "The Unfinished Hills"
LANTERN, MOON = "The Lantern Provinces", "The Moon Road"
QUIET = "The Quiet Azeroth"


def page(prefix):
    """Short hands for one age's notices. A row is (what, how many, label, map)."""
    def kills(i, title, desc, rows, accept, done):
        return dict(id=f"{prefix}{i}", title=title, desc=desc, objectives=[K(t, n, z, lab) for t, n, lab, z in rows],
                    accept=accept, done=done)

    def run(i, title, desc, rows, accept, done):
        return dict(id=f"{prefix}{i}", title=title, desc=desc, objectives=[X(z, s, lab) for s, lab, z in rows], accept=accept,
                    done=done)

    def gather(i, title, desc, item, n, label, name, what, who, accept, done):
        return dict(id=f"{prefix}{i}", title=title, desc=desc, objectives=[F(item, n, label)], items={item: (name, what, who)},
                    accept=accept, done=done)

    def wanted(i, title, desc, boss, label, zone, accept, done):
        return dict(id=f"{prefix}{i}", title=title, group=True, desc=desc, objectives=[BOSS(boss, zone, label)], accept=accept,
                    done=done)
    return kills, run, gather, wanted


# =====================================================================================================================
# THE FIRST MORNING (the Unnamed Shore and the Unfinished Hills)
# =====================================================================================================================
kills, run, gather, wanted = page("cb_fm_")
ZONES["the_first_morning"] = dict(name="The First Morning", sets=[
    [
        wanted("kevin", "Wanted: Kevin",
               "In round purple writing, with a drawing of a bite: he's the one that bit me, and I named him, so in a way it's my "
               "fault. I thought that a name might settle him down. It's made him worse, because now he comes when he's called, and "
               "people keep calling him. He's in the Tall Ferns, and he's bigger than my tent. Signed, Pip Thistledew, First Fire.",
               "Kevin", "Kill Kevin in the Tall Ferns", SHORE,
               "Take some friends, and don't shout his name until you're all ready.",
               "I've put a line through him in the book, and I've been sad about it all morning. Your marks are under the board."),
        kills("fever_shore", "Red Eyes on the Beach",
              "Pressed into the paper with a burnt stick: the fever has come down to the water now. It makes the slow ones run and it "
              "makes the shy ones bite, and you'll know them by their eyes, which have gone red. The well ones will only look at you. "
              "Please leave the well ones. I've sat with them since they were small. Signed, First Mother Aiyana, First Fire.",
              [("Fevered Thrumble", 4, "Fevered Thrumbles round the Prints", SHORE), ("Fever-Lit Moth", 3, "Fever-Lit Moths in the Tall Ferns", SHORE),
               ("Fernstalker", 3, "Fernstalkers that have gone red-eyed", SHORE), ("Wadewing", 3, "Wadewings that have gone red-eyed", SHORE)],
              "Look at the eyes first, every time. It only takes a moment, and it matters to me.",
              "The wind's off the sea tonight and nothing in it smells sick. I've kept you a warm place, and there are marks under the board."),
        kills("unfinished_business", "They Won't Stop Building",
              "A mason's capitals, all one height: my camp's in the way of a hill. I know that because four of them came through it last "
              "night with a block the size of a barn, and they set it down where my kettle had been. The hands were chipping at it "
              "before it had stopped rocking. I've asked them to go round. They haven't got any ears. Signed, Brannoch Levelstone, the "
              "Unfinished Hills.",
              [("Block-Hauler", 3, "Block-Haulers by the Blocks", HILLS), ("Chisel-Hand", 4, "Chisel-Hands", HILLS),
               ("Rough Cut", 4, "Rough Cuts", HILLS), ("Plumb Wisp", 3, "Plumb Wisps on the lines", HILLS)],
              "Mind your toes when a block's coming down, and don't stand anywhere that looks like a corner.",
              "They've gone round! There's a kink in that hill that'll puzzle somebody one day. Marks are under the board, and so's my spare kettle."),
        gather("round_stones", "Good Clay for Small Pots",
               "A thumbprint, and then some very careful letters that somebody's been teaching her: I made one that holds water. Now "
               "everybody wants one that holds water. The mud here by the fire cracks when it's hot, and the clay in the hills does not, "
               "because it was meant to be somebody. The big grazers carry it about on their backs. Signed, Sefa of the Round Hands, First Fire.",
               "cb_fm_smooth_clay", 8, "Smooth Clay from the Unfinished Hills", "Smooth Clay",
               "A cool grey lump that takes the shape of your hand and then keeps it.", ["Clay Grazer", "Rough Cut", "Fevered Clay"],
               "Keep it wet on the way back. I wrap it in leaves, and I talk to it, but I don't know if that helps.",
               "This one is for soup, and this one is for seeds, and this one is only because I liked it. You may have that one. Marks are under the board."),
        run("fire_walk", "Three Places Without a Name",
            "Written small, to save paper: the shore's going to get a map whether it likes it or not. I've drawn as far as I can walk "
            "with this knee. Would somebody with two good ones go and stand in the warm water, and in the first of those great prints, "
            "and at the top of the road where the hills start? Count your steps, and don't let Pip name anything until I've got it "
            "down. Signed, Tracker Ruvo, the stair.",
            [("The Warm Shallows", "Pace out the Warm Shallows", SHORE), ("The First Print", "Pace out the First Print", SHORE),
             ("The Hill Road", "Pace out the Hill Road", SHORE)],
            "If you lose count, start again from the last big thing. That's how I've always done it.",
            "Those are honest numbers, and they fit. I've drawn a little pair of boots in the corner for you. Marks are under the board."),
    ],
    [
        wanted("foremans_dog", "Wanted: The Foreman's Dog",
               "Written on the back of a plan with half a coastline on it: somebody left the dog behind. I don't know what a maker wants "
               "with a dog, but it's made of the same stuff as the hills are, and it's still guarding the yard wall. It ate my theodolite. "
               "It was a present from my mother, and it cost more than her house did. Signed, Surveyor Wick Fennelby, the Unfinished Hills.",
               "The Foreman's Dog", "Kill the Foreman's Dog at the Yard Wall", HILLS,
               "Go in a group. It doesn't bark first, which I'd call bad manners in a dog.",
               "You got the lens back, and it's only a bit chewed. My mother need never know. There's a large pouch under the board."),
        kills("cats_and_sheep", "A Hundred and Three",
              "A shepherd's hand, and there's wool stuck in the ink: I came with a hundred and twelve and this morning I counted a "
              "hundred and three. It's the fold cats at night. By day it's them half rams, who've got a front end and a temper and no "
              "notion of when to stop. Now the clay's joining in, and Bess won't come out from under the cart. Signed, Old Ewan, the "
              "Unfinished Hills.",
              [("Fold Cat", 5, "Fold Cats off the High Folds", HILLS), ("Half a Ram", 4, "Half a Ram, four times over", HILLS),
               ("Fevered Clay", 3, "Fevered Clay", HILLS), ("Rough Cut", 3, "Rough Cuts near the flock", HILLS)],
              "If you see one with a blue ear, that's mine, and she answers to Duchess.",
              "Still a hundred and three, and Bess has come out and looked at me as if it was my idea. Marks are under the board."),
        kills("soup_thieves", "Whole Heads in the Pot",
              "The paper's been splashed, and it smells wonderful: I don' mind company, mon. I mind company dat put its whole head in my "
              "supper. De little ones just look sad at me and I let dem. But since de fever come dere's big ones doin' it, and birds, and "
              "crabs, and dey ain't askin' no more. Las' night dey took de pot. Signed, Tanager, First Fire.",
              [("Fevered Thrumble", 3, "Fevered Thrumbles", SHORE), ("Wadewing", 4, "Wadewings in the Warm Shallows", SHORE),
               ("Tidepool Clatter", 4, "Tidepool Clatters in the Warm Shallows", SHORE), ("Fernstalker", 3, "Fernstalkers", SHORE)],
              "Bring back de pot if you see it. It got a dent on de one side from my cousin.",
              "Dat's my dent! Sit down, sit down. It's leaves, but dey're good leaves. Marks under de board, mon."),
        gather("moth_light", "Something to Paint With",
               "A painter's scrawl, with a smear of orange by the name: there's a red hand on the wall of that cave, and it's the best "
               "picture I've ever seen. I'd like to put something next to it and I haven't got the nerve or the colours. The moths in "
               "the Tall Ferns have a dust on them that glows like the inside of a peach. The fever's done it to them, so it's no use to "
               "them now. Signed, Perrault Dunmore, First Fire.",
               "cb_fm_peach_dust", 7, "Peach-Coloured Dust from Fever-Lit Moths and Wadewings", "Peach-Coloured Dust",
               "A pinch of dust that glows a little, like a lamp with a cloth over it.", ["Fever-Lit Moth", "Wadewing"],
               "Don't breathe in while you're holding it. I did, and everything was orange until Tuesday.",
               "I've done a hand, next to that one. It's smaller than hers was. Come and see, and take your marks from under the board."),
        run("dead_level", "Has Anybody Moved It?",
            "Every letter's exactly upright: I left three pegs in the Unfinished Hills, and I'd like to know they're where I put them. One's "
            "at the end of the river, where it just stops. One's under the plumb line and one's in the dry bed. If the makers do come back, "
            "I'd like them to see that somebody's been keeping an eye on things. Signed, Surveyor Wick Fennelby, the Unfinished Hills.",
            [("The End of the River", "Look at the peg at the End of the River", HILLS), ("The Plumb Line", "Look at the peg under the Plumb Line", HILLS),
             ("The Dry Bed", "Look at the peg in the Dry Bed", HILLS)],
            "Only look at them, please. If you straighten one, I'll have to do all three again.",
            "All three, to the hair! The ground hasn't shifted an inch in a week, and it's not even finished. Marks are under the board."),
    ],
    [
        wanted("mother_small", "Wanted: The Mother of Everything Small",
               "Neat, and pressed very hard: she's minded the hollow since before I came, and I'd have trusted her with my own. Then the "
               "fever got into her. She thinks that they're all in danger now, and that everybody's come to take them, and she's right on "
               "top of them in there and she won't let one of them out to drink. I can't do it. I've tried twice. Signed, Halle Windmere, "
               "the Nursery.",
               "The Mother of Everything Small", "Kill the Mother of Everything Small in the Nursery", SHORE,
               "Take a group, and do it quickly, and mind where you're putting your feet.",
               "They've all been down to the water. They keep on looking round for her, so I've sat where she used to sit. There's a large pouch for you."),
        kills("road_to_hills", "Eight Days of Soup",
              "In an archer's tidy hand, with a soup stain: I'm going to the hills today. I said so yesterday, and I meant that too. It's "
              "only that I'd have to go up the hill road on my own, and it's got stalkers in the ferns on the one side and cats at the top. "
              "If somebody happened to clear it first, then I'd have no excuse left. Signed, Marksman Yevanna Croft, First Fire.",
              [("Fernstalker", 4, "Fernstalkers by the Hill Road", SHORE), ("Fever-Lit Moth", 3, "Fever-Lit Moths in the Tall Ferns", SHORE),
               ("Fold Cat", 4, "Fold Cats at the top of the road", HILLS), ("Half a Ram", 3, "Half a Ram, three times over", HILLS)],
              "Take your time over it. There's a lentil one on tonight.",
              "Well, that's that, then. The road's clear and my bag's packed. I'll go first thing tomorrow. Marks are under the board."),
        kills("dust", "THERE IS DUST",
              "Cut into a flat stone and leaned against the board: THE OTHERS WILL BE BACK. WHEN THEY COME THEY WILL LOOK AT THE FLOOR. "
              "THE HANDS MAKE CHIPS. THE WISPS MAKE SPARKS. THE CLAY WALKS IN AND OUT AND DOES NOT WIPE ITS FEET. I HAVE ONE BROOM. "
              "SIGNED, THE ONE WHO WAS LEFT TO TIDY UP.",
              [("Chisel-Hand", 4, "Chisel-Hands making chips", HILLS), ("Plumb Wisp", 4, "Plumb Wisps making sparks", HILLS),
               ("Fevered Clay", 4, "Fevered Clay on the clean floor", HILLS), ("Block-Hauler", 2, "Block-Haulers", HILLS)],
              "WIPE YOUR FEET. THANK YOU. YOU ARE THE FIRST ONE WHO HAS.",
              "THE FLOOR IS GOOD. I HAVE STOOD AND LOOKED AT IT FOR ONE HOUR. THERE ARE MARKS UNDER THE STONE."),
        gather("shell_bowls", "Bowls That Were Somebody's House",
               "Scratched on a shell, both sides: there are more people at my fire than there are bowls. Sefa makes three in a day, and two of "
               "them come out as plates. The clatters on the beach drop a claw when they fight, and it's just the right size and it doesn't "
               "leak. The sick ones fight all day long. Signed, Hearthkeeper Mawuna, First Fire.",
               "cb_fm_claw_bowl", 6, "Hollow Claws from Tidepool Clatters", "Hollow Claw",
               "A claw as big as a soup bowl, and very nearly the same shape.", ["Tidepool Clatter"],
               "Give each one a good shake over the water. Now and then there's still somebody in the end of it.",
               "Everybody ate at the same time tonight. I don't think that's ever happened before. Marks are under the board, in a claw."),
        run("story_places", "Where the Stories Go",
            "Dictated, by the look of it, to somebody who couldn't keep up: they've had all of mine, and now they want one about here. A "
            "story's got to happen somewhere, so I need somewhere. Go and look at the hollow where the little ones sleep, and at the tall "
            "ferns, and at where those big prints go off along the sand, and come back and tell me what it was like. Signed, Grandmother "
            "Osk, First Fire.",
            [("The Nursery", "See what the Nursery's like", SHORE), ("The Tall Ferns", "See what the Tall Ferns are like", SHORE),
             ("The Prints", "See what the Prints are like", SHORE)],
            "I want the smells as well. People always forget to put in the smells.",
            "There was somebody very big, who was going to see somebody. That's as far as I've got. They made me tell it twice. Marks are under the board."),
    ],
])

# =====================================================================================================================
# THE NIGHT BEFORE (the Lantern Provinces and the Moon Road)
# =====================================================================================================================
kills, run, gather, wanted = page("cb_nb_")
ZONES["the_night_before"] = dict(name="The Night Before", sets=[
    [
        wanted("best_dancer", "Wanted: The Best Dancer",
               "On scented paper, in a hand that shakes: everybody said how well she danced. She'd been ill all winter, and she came out "
               "on the Rose Walk, and she never put a foot wrong. She was still at it at dawn, and there was nobody left to dance with, "
               "because she'd worn them out. I mean that they're dead. Signed, Lanternkeeper Talissa, the Festival Green.",
               "The Best Dancer", "Kill the Best Dancer on the Rose Walk", LANTERN,
               "Go together, and if she holds out her hand to you, don't take it.",
               "The music's stopped on that side, and people have begun walking there again. There's a large pouch under the board."),
        kills("terraces", "The Guests Won't Go Home",
              "A farmer's square hand, on the back of a deed: I'm not a man to complain about the gentry. But they've been down off the "
              "terraces again, dancing in my beans, and when I asked them to stop they laughed, and one of them bit the dog. Those clipped "
              "hedges walk behind them holding the train of the dress. The brass things are as bad. Signed, Farmer Dorren Reedwater, the "
              "Night Farms.",
              [("Fever-Bright Guest", 3, "Fever-Bright Guests", LANTERN), ("Fever-Bright Footman", 4, "Fever-Bright Footmen", LANTERN),
               ("Clipped Warden", 3, "Clipped Wardens", LANTERN), ("Garden Engine", 3, "Garden Engines", LANTERN)],
              "Start at the bottom of the terraces and work your way up, and mind the second row, it's only just planted.",
              "The beans have stood up again, and so has the dog. I'll have a good crop to show you next year. Marks are under the board."),
        kills("shadows_road", "Too Dark on the Dark Side",
              "Written in silver, on black card: the road's meant to be dark at the one end. That's what it's for, and you walk through it "
              "and out into the light. Tonight there's something standing in the dark. The stone soldiers have come down off their blocks, "
              "and the sabers won't be called, and two of my pilgrims have turned back in tears. Signed, Moonpriest Orivel, the Moon Road.",
              [("Eclipse Shade", 5, "Eclipse Shades in the dark plazas", MOON), ("Road Sentinel", 4, "Road Sentinels off their blocks", MOON),
               ("Garden Saber", 3, "Garden Sabers", MOON), ("Red-Thread Courier", 2, "Red-Thread Couriers", MOON)],
              "Begin at the First Dark and go the way the moon does. It's bad luck to do it backwards.",
              "An old lady walked the whole of it this evening and thanked me at the end. I hadn't the heart to say who it was that she should've thanked."),
        gather("moth_silk", "Two Hundred More Lanterns",
               "Written on a strip of lantern paper: I've had to turn a child away. She'd saved up for it. I've plenty of paper left, but "
               "the wicks have run out, and the best sort of wick comes off the big moths, the ones that drink the lamps and fall "
               "over. It's a sort of a fringe. They don't seem to need it. Signed, Papermaker Thessaly Fenwick, Lanternwake.",
               "cb_nb_moth_fringe", 8, "Moth Fringe from Lamp-Drunk Moths", "Moth Fringe",
               "A soft white tassel that catches light at the first touch of a flame, and burns for hours.", ["Lamp-Drunk Moth"],
               "Try the glasshouses. They bump against the panes there all night long.",
               "She's got the biggest one on the lake! She wrote on every side of it. Marks are under the board, and bless you."),
        run("fireworks", "Best Seats for the Fireworks",
            "In looping blue ink, with little stars: they've promised us fireworks at midnight, and nobody can agree where to sit. My brother "
            "says the green, my husband says the terraces, and I've always liked it out by the gate. Would somebody with sensible shoes go "
            "round all three, and see where you can see the most sky? There'll be nine of us, and a grandmother. Signed, Mayor "
            "Ellisandre Lightfoot, Lanternwake.",
            [("The Festival Green", "Look at the sky from the Festival Green", LANTERN), ("The Terraces", "Look at the sky from the Terraces", LANTERN),
             ("The Outer Gate", "Look at the sky from the Outer Gate", LANTERN)],
            "The grandmother has to have something to lean on. Do please bear that in mind.",
            "The green, then! I'd hoped it would be the gate, but we'll all be together, and that's the main thing. Marks are under the board."),
    ],
    [
        wanted("old_snips", "Wanted: Old Snips",
               "Ruled lines, and not a letter over them: the west gardens have been in my family's care for two thousand years. The hedges "
               "were always cut by the engine that my great-grandfather built. It's taken to cutting the visitors. It does a lovely clean "
               "edge, I'll say that for it, and I'd still like it stopped before the judging. Signed, Steward Maelis, the Terraces.",
               "Old Snips", "Kill Old Snips in the West Gardens", LANTERN,
               "Bring a group, and tuck in anything that sticks out.",
               "I went out afterwards and finished the hedge by hand. It took me four hours, and I enjoyed it. There's a large pouch for you."),
        kills("getting_better", "The Wrong Side of the Rope",
              "Healer's shorthand, written out again for the rest of us: I put up a rope and I asked them to stay behind it. They were very "
              "kind about it. They lifted it up for one another, and off they went. They aren't in any pain, and they'd like everybody to "
              "feel as well as they do, and the ones in grey are taking glasses round. Signed, Healer Anvess Greymantle, the Quarantine.",
              [("Recovered Patient", 5, "Recovered Patients past the rope", MOON), ("Red-Thread Courier", 3, "Red-Thread Couriers with the glasses", MOON),
               ("Garden Saber", 3, "Garden Sabers by the Villas", MOON), ("Fever-Bright Guest", 3, "Fever-Bright Guests", LANTERN)],
              "Don't drink anything, whoever's pouring, and however nicely you're asked.",
              "It's quiet on this side of the rope. I've washed my hands eleven times. Marks are under the board, and they've been washed too."),
        kills("gap_in_the_light", "About as Wide as My Hand",
              "The writing goes downhill: I said it was as wide as my hand. It's as wide as my arm now. Small ones keep dropping out of it and "
              "having a look round, and then some more come and look at what the first lot looked at. I've told my sergeant. She said that "
              "it's for the festival. She was holding my sleeve when she said it. Signed, Sentinel Reyla Farsong, the Moon Road.",
              [("Cracklight Imp", 5, "Cracklight Imps by the Green Light", MOON), ("Cracklight Scout", 4, "Cracklight Scouts by the Green Light", MOON),
               ("Eclipse Shade", 3, "Eclipse Shades in the Last Dark", MOON), ("Road Sentinel", 2, "Road Sentinels", MOON)],
              "Would you wave when you go past? I can see you from my post, and it'd be nice.",
              "I waved back, I don't know if you saw. It's gone quiet for a bit. Marks are under the board, and I put in an extra one."),
        gather("serpent_oil", "Moon Cakes, Batch Sixty-One",
               "Floury, and there's a bite out of the corner: I'm onto the sixty-first dozen and the oven lamp's guttering. It has to be serpent "
               "oil, I've tried the others, and the last lot tasted of boots. There are plenty of serpents in the round lake, and Ferelas "
               "says that they've turned on his boat, so I shan't feel badly about it. Signed, Baker Ruvenna Silverloaf, the Festival Green.",
               "cb_nb_lamp_oil", 6, "Clear Lamp Oil from Canal Serpents", "Clear Lamp Oil",
               "A bulb of pale oil that hasn't any smell at all, which is what makes it so dear.", ["Canal Serpent"],
               "They come up to look at lights, so carry one low, by the water, and be ready.",
               "Taste that and look at me, I'll wait. Your marks are under the board, and there's a box with your name on it for the morning."),
        run("half_the_month", "Walk the Last Half for Her",
            "In faint pencil, on the back of a clockmaker's bill: I got as far as the full moon and then my hip gave out. I've come a long "
            "way to do it, and I did promise him. I wonder if it'd count if somebody else did the rest and I thought about it very hard while "
            "they were walking. It's only the light going, and then the last dark, and back to where I'm sitting. Signed, Pilgrim "
            "Yssande, the Moon Road.",
            [("The Waning", "Walk the Waning for Yssande", MOON), ("The Last Dark", "Walk the Last Dark for Yssande", MOON),
             ("The Pilgrims' Rest", "Come back by the Pilgrims' Rest", MOON)],
            "You needn't say anything. He was never one for speeches.",
            "I felt it. I was sitting here with my eyes shut and I knew just where you were. Marks are under the board, dear, and thank you."),
    ],
    [
        wanted("wrong_captain", "Wanted: Captain of the Wrong Side",
               "Set down like a report, until the last line: Captain of the third watch, eleven years' service, went behind the rope to help "
               "carry the sick. Came out on the fourth day and gave his own sentries an order to drink. Six did it. He's holding the Quarantine and he calls it his post. He taught me how to tie my cloak. Signed, Captain Ithriel Moonward, the Outer Gate.",
               "Captain of the Wrong Side", "Kill the Captain of the Wrong Side in the Quarantine", MOON,
               "Take a full group. He was the best swordsman we had, and he's had a week of feeling better.",
               "I've entered it as the fever. That's true, in its way, and his family can have the pension. There's a large pouch under the board."),
        kills("rose_walk", "I Can Hear Them From the Water",
              "A bride's writing, with a pressed flower: we're having the wedding outside, and there's a saber on the Rose Walk that's got "
              "somebody's shoe. My aunt has to come by that way, and she's ninety, and she won't be told. There are hedges with shears, and "
              "there are people laughing in the dark who I don't think I invited. Please could it be nice, only for the morning? Signed, "
              "Neria, Lanternwake.",
              [("Rosewalk Saber", 4, "Rosewalk Sabers", LANTERN), ("Clipped Warden", 4, "Clipped Wardens", LANTERN),
               ("Fever-Bright Guest", 3, "Fever-Bright Guests on the Rose Walk", LANTERN), ("Fever-Bright Footman", 3, "Fever-Bright Footmen", LANTERN)],
              "If you find the other shoe, it's blue, and I think that it belongs to a cousin.",
              "It's all quiet and it smells of roses. You're to come, of course, it's at ten o'clock. Marks are under the board."),
        kills("follow_couriers", "Cut the Thread",
              "Signed with a hunter's mark, and folded twice: these are his orders, so don't thank me for them. The red thread's being carried "
              "from the big house to the wall, one courier at a time. Whatever's been near it goes bad, the patients and the shades and the "
              "moon guard's own statues. He wants it cut tonight, and tomorrow, which is also tonight. Signed, Ranger Tessaly Vane, the "
              "Moon Road.",
              [("Red-Thread Courier", 4, "Red-Thread Couriers on the Moon Road", MOON), ("Recovered Patient", 3, "Recovered Patients", MOON),
               ("Eclipse Shade", 3, "Eclipse Shades", MOON), ("Cracklight Scout", 3, "Cracklight Scouts meeting the couriers", MOON)],
              "Don't touch the thread with your bare hands. I did once, and I felt marvellous, and I sat in the river until it went off.",
              "It's cut in four places. It'll be mended by tomorrow, and we'll cut it again. Marks are under the board."),
        gather("blue_glass", "Offcuts, Any Blue",
               "Ink the colour of a deep pond: if you're going past the glasshouses, those brass engines have been through my waste bin. They "
               "like the shine. There's eleven years of offcuts stuck in their works, and I couldn't make any of those blues again. I'd use them all if I had them. I'd do a small one, for a child's window. Signed, Glazier Nivienne, the Glasshouses.",
               "cb_nb_blue_offcut", 7, "Blue Glass Offcuts from Garden Engines", "Blue Glass Offcut",
               "A sliver of blue glass with one good edge. Hold it up, and the whole festival's under water.", ["Garden Engine", "Clipped Warden"],
               "Wear gloves, because I've ten fingers and I've had stitches in nine of them.",
               "Oh, there's the one I did in the hard winter! I thought that I'd lost it. Marks are under the board, and mind the dish, it's sharp."),
        run("the_new_star", "Is It Brighter From There?",
            "Covered in small sums: there's a star tonight that isn't in any book. It's green, and it's over the wall, and it's a little "
            "bigger than it was at supper. I only have the one hill to look from. If someone would look at it from the moon in the lake, and "
            "from the farms, and from out on the green, then I could work out how far off it is. I'd rather like to be wrong. Signed, "
            "Astronomer Caelwyn, the Lantern Provinces.",
            [("The Moon", "Look at the green star from the Moon", LANTERN), ("The Night Farms", "Look at the green star from the Night Farms", LANTERN),
             ("The Festival Green", "Look at the green star from the Festival Green", LANTERN)],
            "Hold your thumb up at arm's length, and tell me how much of it sticks out at the sides.",
            "I've done it four times, and it always comes to the same answer, so I'm going to go and have some cake. Marks are under the board."),
    ],
])

# =====================================================================================================================
# THE QUIET AZEROTH
# =====================================================================================================================
kills, run, gather, wanted = page("cb_qa_")
ZONES["the_quiet_azeroth"] = dict(name=QUIET, sets=[
    [
        wanted("man_with_list", "Wanted: The Man With the List",
               "Copied out by the gate guard, who's pressed so hard that it's gone through: there's a fellow outside the gate with a long "
               "list, and he calls the names out all day. Nobody ever answers. He looks up after each one and he waits. This morning he "
               "started on anybody who walked past, for not being on it, and he's put two of mine in bed. Signed, Gate Captain Orgul, "
               "Orgrimmar.",
               "The Man With the List", "Kill the Man With the List by Orgrimmar's Gate", QUIET,
               "Take some company, and don't answer to your name, whatever you do.",
               "I picked the list up after. It's a very long list, and I don't know a soul on it, and I've put it away somewhere dry. There's a large pouch for you."),
        kills("short_list_daily", "Two Things Happened",
              "In a guard's careful print: it's been a busy day for us, and I've had to turn over the page. First a boar came through the "
              "washing. Then there was a big cat by the well, shaking, and a longtail down off the ridge that wouldn't go back. The kodo "
              "have got it as well. They're all hot to the touch, and none of them know where they are. Signed, Grunt Yazka, Razor Hill.",
              [("Fever-Struck Boar", 5, "Fever-Struck Boars round Razor Hill", QUIET), ("Fever-Struck Prowler", 3, "Fever-Struck Prowlers", QUIET),
               ("Fever-Struck Kodo", 3, "Fever-Struck Kodo by the Still Water", QUIET), ("Thunder Ridge Longtail", 3, "Thunder Ridge Longtails off the ridge", QUIET)],
              "Do it quick and kindly, if you'd be so good. They were nice enough animals in the spring.",
              "Nothing's happened since you left. I've written that down, and I've underlined it. Marks are under the board."),
        kills("the_unarrived", "Please Let Them Lie Down",
              "Chalk on slate, and the chalk's been broken twice: I've drawn every one of them. They stand about in the grass where they'd have "
              "been standing, and they're so tired. They don't mean anything by it when they come at you. They think that you're the way in. If "
              "you put one down it goes quiet, and I've seen the face that they make, and it's only relief. Signed, Farseer Ragath, the "
              "Outlines.",
              [("Unarrived Traveller", 5, "Unarrived Travellers", QUIET), ("Unarrived Builder", 4, "Unarrived Builders in the Outlines", QUIET),
               ("Unarrived Watchman", 3, "Unarrived Watchmen by the gate", QUIET), ("Fever-Struck Prowler", 2, "Fever-Struck Prowlers among them", QUIET)],
              "If one of them looks like somebody you know, come and sit with me for a while first.",
              "It's quieter now, and I got some sleep, and I didn't draw anybody. Marks are under the board, with a bit of chalk that I can spare."),
        gather("best_boar", "It Won't Be Boar",
               "Grease on every corner: this isn't from me, and if anybody asks, you found it. A troll of my acquaintance says there's a crab down on the "
               "quiet coast that eats like butter. I've been a cook for eleven years and I've only ever cooked the one thing. I'd like to "
               "put a plate down, once, and have somebody say what's this. Signed, a cook in Razor Hill, and never you mind which.",
               "cb_qa_crab_meat", 7, "Sweet White Crabmeat from Quiet Coast Crawlers", "Sweet White Crabmeat",
               "A good handful of crab, wrapped in a leaf. It'd be wasted on anybody who's in a hurry.", ["Quiet Coast Crawler"],
               "Bring it round to the back door after dark, and cough.",
               "Groshka put her fork down and said, what's this. I had to go outside for a minute. Marks are under the board."),
        run("news_of_nothing", "Is Everybody All Right?",
            "Written by somebody who was up late: I had the feeling again. It's as if I'd gone out and left something on the stove. I know that "
            "it's nothing, it's always nothing, but I've got the village to run and I can't go and look. Would you look in on the "
            "Crossroads for me, and on Hakka up in the valley, and then on that quiet stretch of coast? Signed, Innkeeper Groshka, Razor Hill.",
            [("The Crossroads", "Look in on the Crossroads", QUIET), ("The Valley", "Look in on the Valley", QUIET),
             ("The Quiet Coast", "Look in on the Quiet Coast", QUIET)],
            "Stay to supper anywhere they ask you. It's rude not to, and I'd like to know what they're having.",
            "All well, then, and nobody's missing. I'm glad of that. I laid you a place at the big table, in case. Marks are under the board."),
    ],
    [
        wanted("old_unhunted", "Wanted: Old Unhunted",
               "Painted on hide with a fingertip: he drink at de Still Water, and he been drinkin' dere for forty years, and he so big now dat de "
               "water go down when he bend his neck. Somebody shoulda hunted him when he was small, mon. Somebody was goin' to, I t'ink. "
               "Now he got de fever, and he comin' dis way. Signed, Huntress Gazra, the Crossroads.",
               "Old Unhunted", "Kill Old Unhunted by the Still Water", QUIET,
               "Take a group, and hunt him proper. He waited long enough for it.",
               "He went down like a hill goin' to sleep. I sang for him. Dere's a big pouch under de board, and dere's meat for de whole Barrens."),
        kills("river_road", "Same Rock, Wrong Fish",
              "Fish scales in the ink: I sit on de same rock every day, and I don' ask much. Now dere's crawlers comin' up de river from de coast. "
              "Dere's boar in de shallows with de froth on dem, and cats lookin' at my bucket. And dere's dem grey fellas, standin' up to "
              "de knee, lookin' at me like I'm sittin' in dere seat. Signed, Fisher Lakoz, the Southfury.",
              [("Quiet Coast Crawler", 4, "Quiet Coast Crawlers up the Southfury", QUIET), ("Fever-Struck Boar", 4, "Fever-Struck Boars by the Southfury", QUIET),
               ("Fever-Struck Prowler", 3, "Fever-Struck Prowlers", QUIET), ("Unarrived Traveller", 3, "Unarrived Travellers in the shallows", QUIET)],
              "Go soft past de rock, mon. Dere's one big fella under it, and I nearly got him.",
              "Same fish, same rock. Dat's how I like it. I left you de second best one with your marks, under de board."),
        kills("drill", "Something for the Three of Them",
              "Drill-ground capitals, every one at attention: I've three recruits this year and they've never seen a thing go wrong. I'd be "
              "ashamed to send them out against what's coming down off that ridge, sick lizards and mad pigs and kodo running blind. So you'll "
              "do it, and I'll stand them on the wall, and they'll learn something. Signed, Drillmaster Hakka, the Valley.",
              [("Thunder Ridge Longtail", 5, "Thunder Ridge Longtails", QUIET), ("Fever-Struck Boar", 4, "Fever-Struck Boars", QUIET),
               ("Fever-Struck Kodo", 3, "Fever-Struck Kodo", QUIET), ("Unarrived Watchman", 2, "Unarrived Watchmen", QUIET)],
              "Keep your guard up on the left, where they can see it. I've told them to watch your feet.",
              "Dorg's been out in the yard ever since, trying that thing you did with the turn. He'll have it by winter. Marks are under the board."),
        gather("blank_letters", "Letters With No Stamp",
               "An archivist's tiny print: some of the Unarrived have paper on them. It's always a letter, and it always says that they got here "
               "safely. Nobody posted them, because nobody got here. I've got room for them in my collection and I don't think they should "
               "be left out in the grass. I read each one aloud, once, before I file it. Signed, Archivist Pell Quickly, the Long Lodge.",
               "cb_qa_safe_letter", 7, "Unposted Letters from the Unarrived", "Unposted Letter",
               "One sheet, folded in three. It says that they got here safely and that the weather's lovely.",
               ["Unarrived Traveller", "Unarrived Builder", "Unarrived Watchman"],
               "Keep them flat if you can. There's no need to read them yourself, and I'd not advise it.",
               "I read them all, and Falconer Dusk came and stood in the doorway and listened to the whole lot. Marks are under the board."),
        run("walk_the_outlines", "Where the Road Doesn't Go",
            "Short lines, as if he'd stopped to look up between them: a road's worn into the grass out there by nobody. It goes from the "
            "gate to the shapes and then down to the river. I walk it every week so that somebody has. My leg's bad today. Would you do it "
            "for me? You don't have to say anything to them, but they do like it if you nod. Signed, Tracker Iden Voss, the Third Door.",
            [("Orgrimmar's Gate", "Walk from Orgrimmar's Gate", QUIET), ("The Outlines", "Walk through the Outlines", QUIET),
             ("The Southfury", "Walk down to the Southfury", QUIET)],
            "Go at an ordinary pace. You're only somebody on their way home.",
            "I watched you from the door. They all turned round to look. Marks are under the board, and I'm obliged to you."),
    ],
    [
        wanted("welcoming_party", "Wanted: The Welcoming Party",
               "A long, unhappy scribble: there's a table out in the shapes, with a cloth on it, and there are people round it who aren't there. "
               "They've got a banner up. They've been waiting to welcome somebody for so long that they've gone wrong with it, and they won't "
               "let you leave. A pedlar sat down with them on Monday, only to be nice. Signed, Outrider Sorrin, the Crossroads.",
               "The Welcoming Party", "Kill the Welcoming Party in the Outlines", QUIET,
               "Go with enough of you to fill the chairs. I think that's all they ever wanted.",
               "The pedlar walked in an hour ago, and he says they'd made him a hat. There's a large pouch under the board."),
        kills("home_to_the_bluff", "Keep Them Off the Herd",
              "Big slow letters, and hoofprints: we leave for the Bluff tomorrow, and I've got to have the herd quiet tonight. The wild ones come "
              "in to mine because they're sick and they want company. I understand it. But then the cats come after the wild ones, and the "
              "boar come through under everybody's feet, and I wake up in the next valley. Signed, Drover Hinto, the Crossroads.",
              [("Fever-Struck Kodo", 4, "Fever-Struck Kodo near the herd", QUIET), ("Fever-Struck Prowler", 4, "Fever-Struck Prowlers near the herd", QUIET),
               ("Fever-Struck Boar", 3, "Fever-Struck Boars", QUIET), ("Unarrived Traveller", 3, "Unarrived Travellers on the road", QUIET)],
              "If my big cow comes to look at you, scratch her behind the ear, and she will go away again.",
              "They slept, and so did I. My wife'll want to know who you were, and I'll tell her. Marks are under the board."),
        kills("walls_and_pigs", "Through the Wall Again",
              "A smith's hand, with a hinge drawn in the margin: that's the third time it's been my wall. In by the one side and out by the "
              "other, and it took a door with it that I was proud of. Then a crawler got in after the bacon, and a longtail got in after the "
              "crawler. There was one of those grey builder fellows stood in the hole, trying to put it right. Signed, Forgemaster Kurzul, "
              "Razor Hill.",
              [("Fever-Struck Boar", 5, "Fever-Struck Boars", QUIET), ("Quiet Coast Crawler", 3, "Quiet Coast Crawlers", QUIET),
               ("Thunder Ridge Longtail", 3, "Thunder Ridge Longtails", QUIET), ("Unarrived Builder", 3, "Unarrived Builders", QUIET)],
              "If you find a door out there on its own, it's mine, and I'd like it back.",
              "I've hung the door again. Listen to that, not a squeak. Marks are under the board, and there's a pair of hinges if you've the use for them."),
        gather("trapping_twine", "The Right Sort of Bait",
               "Written at speed, and there's a paw print on it that turns out to be his own: here's a thing. The longtails up on that ridge have got a bit "
               "of a gland behind the jaw, and it smells of absolutely everything. I'm the best trapper that ever came out of Ratchet, and "
               "I've got a cage down here that's as big as a mill, and nothing's gone near it but me. Signed, Snib Tripwire, the Long Lodge.",
               "cb_qa_longtail_gland", 6, "Pungent Glands from Thunder Ridge Longtails", "Pungent Gland",
               "It smells of supper, wet dog, somebody's birthday and the sea, all at the same time.", ["Thunder Ridge Longtail"],
               "Two bags, one inside the other, and don't sit next to anybody on the way back.",
               "It does work! I've caught Halgrim, and Unn, and the innkeeper, and I've had to hide. Marks are under the board, and so am I."),
        run("same_places", "I Used to Fish Here",
            "In a hand that somebody's kept steady by going slowly: I was born two hundred years after you, under the city, and I know these "
            "places out of songs. I've never been able to make myself go on past Razor Hill. So would you go for me? There's a ridge, and there's a "
            "still pool, and there's a town with six beds. Tell me if they got the words right. Signed, Rekka of the Low Drag, the Long Lodge.",
            [("Thunder Ridge", "See Thunder Ridge for Rekka", QUIET), ("The Still Water", "See the Still Water for Rekka", QUIET),
             ("Razor Hill", "See Razor Hill for Rekka", QUIET)],
            "There's a verse about the pool that says it's got two moons in it. I always thought that was made up.",
            "It has got two moons in it! I'm going to teach them that verse again, and this time I'll mean it. Marks are under the board."),
    ],
])
