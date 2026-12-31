"""
The Unwound Hours' quests in the ages underneath and the Red Court (docs/caverns_of_time_brief.md). Read by
tools/caverns_quests.py, whose rules and helpers these use.

THE STORY. Oryon's told you her name, and the cracks go further down. Under each of the three ages there's what came of it: the last
evening there is, a thousand years of the wrong side winning, and Orgrimmar with nobody in it. All three come out in the same place. It's
hers. It used to belong to a king who wished to win a war, and everything in it that's dead died of something very small.

SHE'S SEEN ONCE HERE, from a long way off, and she doesn't look round. The second time's when her Champion dies, and that isn't built yet.
"""
from tools import caverns_quests as C

ORYON, REKKA, OLDTALISSA = C.ORYON, C.REKKA, C.TALISSA
SEA, BURN, GROWN, UNDER, COURT = "stopped_sea", "long_burning", "grown-over_city", "under_the_drag", "red_court"
SELWEN, TAMSIN, IDRIS, OSRIC, LISETTE, ZULMARA, NETTA = "cvt_door_hunter", "cvt_beachcomber", "cvt_captain", "cvt_timekeeper", "cvt_painter", "cvt_listener", "cvt_wife"
KORRIN, VRIZZ, ILVARA, TALWEN, SATHRELLE, ELLANDOR, DORRIEN, RAVANE = "cvb_door_hunter", "cvb_clerk", "cvb_keeper", "cvb_digger", "cvb_teacher", "cvb_grandfather", "cvb_lampman", "cvb_student"
TELLERON, GORRUM, NAZKA, URDA, ORRASHA, JINSI, PERRIN, THOMA = "cvo_door_hunter", "cvo_shopkeeper", "cvo_granddaughter", "cvo_ferry", "cvo_beekeeper", "cvo_roostwife", "cvo_historian", "cvo_poolkeeper"
KARGA, LOKO, SHENNA, RUKK, OLBA, TIZO, GRATHNOK, YARROK, HALKA = ("cvu_mayor", "cvu_baker", "cvu_gardener", "cvu_lamplighter", "cvu_seamstress", "cvu_mushroomer", "cvu_stairkeeper", "cvu_doorwatcher",
                                                                  "cvu_oldest")
ISOLDE, PERPETUA, SLIGHTS, EMMERICH, VALCOURT, ODILE, ROTH = "cvr_door_hunter", "cvr_laundress", "cvr_clerk", "cvr_gardener", "cvr_minister", "cvr_window", "cvr_guest"
#: the safe places with several people in them: the Old Quarter and the Glasshouse, the Low Homes, and the whole of Lamp Street
HUB_GIVERS = {ILVARA, ELLANDOR, DORRIEN, GORRUM, NAZKA, KARGA, LOKO, SHENNA, RUKK, OLBA, HALKA, ISOLDE}

FETCH_DROPS = {
    "Foam-Shell Crab": [("cvq_odd_shoe", "One Shoe", "It's a good shoe, for the left foot. It hasn't been in the water long. It's been in the water forever, but it hasn't been long.")],
    "Clockwing Gull": [("cvq_missing_card", "A Playing Card", "It's the queen of cups, with a peck out of the corner. There's a thumbprint on the back in ship's tar.")],
    "Sea-Glass Swimmer": [("cvq_bit_of_evening", "Bit of the Evening", "A chip of sea-glass with the sunset stuck in it. It throws a yellow light on your hand that you can't quite name.")],
    "Toll Collector": [("cvq_official_stamp", "Official Stamp", "A lump of lead with a handle on it. It prints the word 'PENDING'. There doesn't seem to be another one.")],
    "Cadet of the Ninth": [("cvq_school_book", "The Glorious Victory", "A school history, volume nine. It's all dates. Somebody's drawn a small fish in the margin of page four.")],
    "Wine-Fed Alderman": [("cvq_red_seal", "Seal on a Red Ribbon", "A fat wax seal, the kind that you'd hang off a treaty. The ribbon's silk, and it's tied in a bow.")],
    "Rust Walker": [("cvq_good_nails", "Handful of Good Nails", "They're square ones, hand cut, and the rust hasn't got through to the middle.")],
    "Ivy Guard": [("cvq_guard_badge", "Guard's Badge", "An iron badge with the city's mark on it. The name on the back's been worn off by somebody's thumb."),
                  ("cvq_war_banner", "Old War Banner", "It's red wool, as thick as a blanket, and it's as good as the day that it was wove.")],
    "Roost Wyvern": [("cvq_saddle_buckle", "Saddle Buckle", "It was caught in the fur between its shoulders. It's very old. It's on a strap that somebody once let out by one hole.")],
    "Rust-Red Stalker": [("cvq_red_collar", "Red Silk Collar", "It's a ribbon, tied round a neck, in a bow. The cat had grown since, and nobody had come back to loosen it.")],
    "Lamp Thief": [("cvq_street_lamp", "Lamp Off the Street", "A tin lamp with a number painted on the bottom. It's still warm.")],
    "Spore Creeper": [("cvq_blue_cap", "The Eating Sort", "A blue mushroom. You're nearly certain.")],
    "Fevered Digger": [("cvq_digger_thread", "Thread From a Pick", "Red silk, wound round and round a pick handle where the blisters would go.")],
    "Rose Wall": [("cvq_name_tag", "Copper Tree-Label", "A small copper label on a wire, with a family's name stamped into it and a number after. The number's how many.")],
    "Oxblood Courtier": [("cvq_contract_page", "Page of the Terms", "Thick cream paper, and very small writing. The ink's gone brown, and it was never ink.")],
    "Silver-Fingered Steward": [("cvq_cloak_ticket", "Cloakroom Ticket", "A little brass tag with a number on it. They've all got the same number.")],
}


def build(Q, k, explore, fetch, deliver, carry):
    out = []
    A = out.append
    SH, LA, LO = C.SHORE, C.LANTERN, C.LODGE

    A(Q("cv_further_down", "Further Down", ORYON, "Crack-Runner's",
        "I said that you weren't ready, and then I turned my back, and look at you. You went and got ready. So, there's a crack at the bottom of the hills, and one behind the Moon Road, and one in the gate of your own dear city. They go down to what came afterwards. I'd like you "
        "to put your head into all three again and tell me what you think of them. They're sadder than the last lot, I should say that. One's at a stop, one's on fire, and one's got a very nice shop. Mind the shop. I like that shop.",
        [explore(16, 84, "Go down to the sea, under the Unfinished Hills", SEA), explore(196, 70, "Go down to the burning, under the Moon Road", BURN), explore(102, 188, "Go through the city gate, in the Quiet Azeroth", GROWN)],
        "They'll let you by now. I had a word with them, and they're only cracks, they're not very brave.",
        "Did you buy anything? Oh, you should've, he'd have been so pleased.\n\nThey all come out in the same place in the end, did you see it? It's a long way off, and it's red. That's where she lives, when she's living somewhere. Find out what she's been doing down there first. I "
        "want her to hear about you before she sees you.",
        LO, requires_quests=["cv_her_name"]))

    # ================================================================================= THE STOPPED SEA
    A(Q("cv_keep_moving", "Keep Moving", SELWEN, "Ash's",
        "I've got one rule for you on this one, and it's an easy one. Don't ever stop. You'll want to. It's such a lovely evening, and you'll think that you'll just have a wee look at it, and then you've been there for a year. I'll show you what you look like after that. There, see them, down the gold road, the ones made of glass? They came down here to see the sunset. Every "
        "Sea-Glass Swimmer was somebody who said 'one more minute'. They don't know that they're hurting anyone. They only want you to stay and look at it with them.",
        [k("Sea-Glass Swimmer", 10, SEA)],
        "Walk about while you're fighting. Walk about while you're talking to me, come to that.",
        "That's good, that's grand, keep your feet going.\n\nI had a sister who came through with me, on the first day. She said it reminded her of home. I look for her, when I go along that road. I think I know which one she is, and I've not done anything about it. You'll not tell the "
        "lodge, will you? Keep walking, I'm walking too.",
        SEA))
    A(Q("cv_what_the_tide_left", "One Shoe", TAMSIN, "Reeve's",
        "I've got a shoe here. It's a right one, and it's a very good one, it's got a silver buckle. I found it this evening. I thought to myself, now, somebody's walking about with one shoe on, and they'll be wanting this. So I've looked all along the beach for the other. It's those crabs. They get them on their claws and then they can't put them down again. I'd go in after them, but I don't like to "
        "get my feet wet when I've got my good stockings on. Would you have a look at what the Foam-Shell Crabs have got?",
        [k("Foam-Shell Crab", 8, SEA), C.fetch("cvq_odd_shoe", 6)],
        "It'll be a left one. I've got plenty of right ones, dear, I've got a whole shed.",
        "Oh, that's no good, that's a brown one. And that's a child's. Well, I'll put them all in the shed.\n\nThere are such a lot of them. I count them up of an evening. I used to think that there must have been a wreck. Then I thought, no, there'd be other things as well, there'd be hats. I think they just took them off to paddle. I "
        "think that they meant to come straight back.",
        SEA))
    A(Q("cv_the_queen_of_cups", "The Queen of Cups", IDRIS, "Fallow's",
        "Below decks there are five of my crew sat round a barrel, and they've got the best hand of cards going that I ever saw. There's a month's pay on it. It's the bosun's turn, and he can't take it, because he's one short. A gull had it. It came in by the hatch, and it took the queen of cups right out of his fingers, and he's been sat there ever since with his hand held out. "
        "It'd be a kindness to let that man finish. Those Clockwing Gulls all look alike, so I'd go through the lot of them. We've got a full deck but for that.",
        [C.fetch("cvq_missing_card", 5)],
        "There may be more than the one. I've stopped being surprised at what I've got two of.",
        "That's her, with the corner off. I'll take her down to him.\n\nHe laid her on the barrel, and he said, 'There,' and they all looked at it, and he'd won. Then he picked them up and dealt again. I don't know what I thought would happen. I'm going to stand here at the wheel for a while. We'll "
        "be in by supper.",
        SEA))
    A(Q("cv_a_bit_closer", "A Handkerchief for Captain Fallow", NETTA, "Netta's",
        "That's his ship, with the brown sails. He's the first mate, so he's always the last one off. I've been waving this handkerchief, and I thought, he can't see it, not with the sun behind me. He'll think that I haven't come. I always come. I haven't missed one, not in nineteen years. You look as though you can walk on it. Would you take this out to the captain, "
        "and ask him to give it to Mister Corrigan? Tell him that I've got the kettle on. I left it on, I'm sure that I did.",
        [C.deliver("cvq_nettas_handkerchief", "Take Netta's handkerchief out to Captain Idris Fallow, on the ship")],
        "He'll know whose it is, it's got his own initials on, I pinched it out of his drawer.",
        "Corrigan's wife is on the shore? I thought she'd have gone home by now, it must be getting late.\n\nHe's on watch. He's been on watch a good long time, and he's got a bit strange with it, and I don't like to go up there. I'll leave this where he'll find it. He's got six hours to go. You might tell her that. You might tell her that he's nearly "
        "done.",
        SEA, turn_in_npc_id=IDRIS,
        grant_items=carry("cvq_nettas_handkerchief", "Netta's Handkerchief", "Plain white cotton, with J.C. in the corner. It smells of soap and a kitchen.")))
    A(Q("cv_one_more_hour", "Just One More Hour", OSRIC, "Relief Keeper's",
        "I've got my box, and I've got my oilskins, and I've got a letter from the harbour office. I'm to have the lamp from him at sunset. Well, it's sunset. He won't come down! I shout up, and he shouts back, 'Just one more hour!' and I hear him go round again. It's his lads that worry me. They've come up out of the water one by one to see what the "
        "light wants. They've got nobody to tell them to go home, so I've been trying to, and one of them took hold of my wrist. Would you send the Drowned Lamplighters off, before there's any more of them?",
        [k("Drowned Lamplighter", 8, SEA)],
        "Mind your sleeves. They don't mean to pull you in, they only want to know the time.",
        "It's quieter on the rocks. Did you look up, while you were there? The beam's going round, and it doesn't move off the same bit of sea.\n\nI had a listen at the door. He's talking to somebody. He's saying, 'You said an hour. You said I could have an hour.' I'm not sure that I want this job. I've got a "
        "letter, though.",
        SEA))
    A(Q("cv_its_the_yellow", "It's the Yellow", LISETTE, "Morrow's",
        "Look at it. I've got the red, I've got the pink, I've got that little line of green that you only see if you're not trying to. It's the yellow I can't get. I've used up eleven hundred canvases on it. I've tried it with egg, and I've tried it with real gold. I'd got as far as thinking that it isn't a colour at all, it's a temperature. Then one of the glass people walked by me, and there it was, right in the "
        "middle of him. It was just that yellow. If I could grind some up, I'd have it. Would you bring me a few bits of evening?",
        [C.fetch("cvq_bit_of_evening", 7), explore(178, 74, "Go and look at the yellow, up close", SEA)],
        "Don't look straight at it for very long. I did, and I've got a spot in my eye the shape of a boat.",
        "Give it here. A drop of oil, like that. Oh, it's wet, it's wet and it's moving, look!\n\nI've done it. That's the one, there, by the edge. I don't know what to do now. I've been going to finish this for such a long time that I never thought about what I'd have for my tea. Would you like it? I think that "
        "I'd rather that somebody took it away.",
        SEA))
    A(Q("cv_the_last_wind", "The Last Wind", ZULMARA, "Listener's",
        "Everyt'ing stop, mon, all but her. She been goin' round dis bit of water since before I come here. You see de track she wore? I t'ink she lonely. But dere's little ones come off her when she turn, de cold bits, de bits wit' nothin' in dem, and dey just mean. I can't hear her for de noise dey make. Put de Gusts down for me, every Gust Left Over dat you can catch. Den "
        "you go and stand in de track, in t'ree places, and you let her go by. She say a name. I want to know if you hear de same one I do.",
        [k("Gust Left Over", 8, SEA), explore(100, 116, "Stand in the wind's track, in the north", SEA), explore(133, 145, "Stand in the wind's track, in the east", SEA), explore(68, 148, "Stand in the wind's track, in the west", SEA)],
        "Take your hat off when she come by. It ain't for manners, she'll have it off you.",
        "What she say? No, dat ain't de one dat I got. I got a man's name. You got a woman's.\n\nOh, I see it now! She ain't lookin' for somebody. She lookin' for everybody. She got de name of every soul dere ever was, and she sayin' dem, one each time round, so dat dey been said. You know how long dat gonna take? That's right, girl, you take your "
        "time.",
        SEA))
    A(Q("cv_a_ribbon_on_the_bell", "A Ribbon on the Bell", SELWEN, "Bell-Ribbon",
        "I went round the south of it this morning, or whatever it was, and there's a ship's bell standing out there by itself in the middle of the wind's track. It doesn't ring. The wind goes by it every time and it doesn't make a sound, and I thought that was odd, so I had a look. Somebody's tied it. There's a bit of red silk round the clapper, in a bow. She "
        "came all the way to the last evening there is, and there was one thing left that made a noise, and she stopped it. Take it off, would you? And then take it to him. I don't want it in my pocket.",
        [explore(100, 138, "Untie the bell in the middle of the Round", SEA), C.deliver("cvq_bell_ribbon", "Take the ribbon to Oryon in the Long Lodge")],
        "Stand clear when you've untied it. It's been wanting to ring for a good long while.",
        "I heard that. I heard it from here! One ring, and the whole hall put down its spoons.\n\nThere's nobody there for it to bother, you know. She'll have gone a very long way out of her way to be unkind to a bell. I used to find that sort of thing funny, about her. Isn't that odd? I can't think why "
        "it was funny.",
        SEA, turn_in_npc_id=ORYON,
        grant_items=carry("cvq_bell_ribbon", "Ribbon Off a Bell", "A scrap of red silk. It hums, very quietly, on one note.")))

    # ================================================================================= THE LONG BURNING
    A(Q("cv_look_bored", "Look Bored", KORRIN, "Vael's",
        "The first thing that you want to know is that they aren't frightening. They used to be. I met one last week who'd been at the Sundering, and he told me about his knees. They won everything there was, and there was nothing left to do, so they started writing it down. But they've still got the axes. There's a class of constable on this road who's got a quota, and if he's short by the end of the day "
        "then he goes into the Old Quarter and makes it up. I'd like the day to end with him short. It's Street Constable, Second Class, that you're after. The first class have all got desks.",
        [k("Street Constable, Second Class", 10, BURN)],
        "If one of them asks for your papers, say that they're being processed. That buys you about a minute.",
        "There's a door open in the Old Quarter. Do you see it? Somebody's put a chair out on the step.\n\nI've been in the Hunt for a good while, and I've seen some ages that I couldn't stand to look at. This one isn't the worst. They get up, and they do each other's hair, and they've got a joke about the Governor that takes "
        "ten minutes to tell. I think it's the bravest place that I've ever been.",
        BURN))
    A(Q("cv_the_form_for_the_form", "The Form for the Form", VRIZZ, "Counter-Stamped",
        "All right, let's see what we can do for you. You want to come in. For that you need a Permit of Entry, and for the permit you need a stamp, and the stamp's not here. It's been requisitioned by the toll men. They've got all of them! I've been stamping things with a potato. I'll do you a deal. You get me some stamps back off the Toll Collectors, and you run this chit round to the Parade Ground and "
        "the Academy and get it looked at. Nobody'll read it. They only have to look at it. Then I can put you down as 'seen'.",
        [C.fetch("cvq_official_stamp", 5), explore(118, 84, "Have the chit looked at on the Parade Ground", BURN), explore(104, 32, "Have the chit looked at in the Academy", BURN)],
        "Keep to the left of the corridor, there isn't a corridor, but do keep to the left.",
        "Look at these, they're beautiful. It says 'pending'. That's the good one. I'll do yours now.\n\nThere you are, you're officially pending. You know, I had a great-uncle who was at the storming of something. He's got a medal. I asked him what it was like, and he said that it was loud, and then it was over, and then somebody gave him a pen. Next in line, please! There isn't anybody next. I just like "
        "to say it.",
        BURN))
    A(Q("cv_four_leaves", "Four Leaves", ILVARA, "Glasshouse",
        "It had three last year. I haven't told anybody about the fourth one, because I don't want them to get their hopes up. It isn't the heat that hurts it, it's the ash. They've got imps out there sweeping the highway, all day long, and they sweep it over here because there isn't a rule about it. It comes in under the door. I've stuffed the gaps up with my "
        "own stockings. If the Broom Imps could be made to go and sweep somebody else, and if those poor Chained Flames were put out, then I think that it might flower. I've read about that. I don't know what it looks like.",
        [k("Broom Imp", 8, BURN), k("Chained Flame", 5, BURN)],
        "Shake your cloak before you come back in, won't you, and shut the first door before you open the second one.",
        "Come and see. Put your hand there, no, under it. That's a bud. It's got a tiny bit of white in the end of it.\n\nMy great-grandmother carried it here in her skirt, with the sky coming down. She had two children, and she'd got a hand for each of them, and she held the tree in her teeth. That's how we tell it. I "
        "used to think that it was only a story.",
        BURN))
    A(Q("cv_cold_and_on_purpose", "Is the Lake Still Cold?", ELLANDOR, "Lakewater",
        "I'm the last one who heard it from somebody that swam in it. It was my grandmother, and she'd got it from hers. You took off your shoes, and you ran at it, and you shouted. And it was so cold that you couldn't breathe, and then you laughed. I tell the little ones, and they look at that green muck and they think that the old man's cracked. You're not from here. You come in and "
        "out by a door. They say that where you come from it's the night before. Is it still there? I only want to know whether she was telling the truth. If you could get your hand in it, and then come and put it on my face.",
        [explore(62, 100, "Put your hand in the lake, in the Lantern Provinces", LA)],
        "You don't have to swim. Though I would, if I were you. I'd not come out.",
        "Oh, but that's cold! That's so cold!\n\nDid you hear me? I shouted, just the way she said! Come here, all of you, come and feel this, quick, before it dries. That's what water was. You run at it, and you shout, and then you can't breathe, and then you, and "
        "then you laugh. She wasn't making it up.",
        BURN))
    A(Q("cv_the_gold_sort", "The Gold Sort", DORRIEN, "Lampman's",
        "I'm not a talker, I just do the lamps. But my gran told me about the other sort, and I've had it in my head for sixty years. It was a paper lamp, and it was gold, and it had silk inside that kept the light in. You wrote on it. Then you let it go. I've got paper, I've been saving up paper since I was a lad. I've not got the silk. The Lamp-Drunk Moths make it, and we've had no moths here since "
        "before we had numbers for the years. If you've got a way to where there's moths, then I'd be obliged to you. I'd only want to see the one.",
        [C.fetch("cvq_moth_silk", 6)],
        "I'll do the rest of the street while you're gone, so take as long as you like.",
        "Now, you hold that end. It goes round like so, and like so. Have you got a flint? You'd better stand back.\n\nLook, it's gold. It's gold, and it doesn't hurt at all. Look at them, they've all come out on their steps. Nobody's saying anything. I've not written on it. I didn't know what you're supposed to put. What did they put, back "
        "then? Did they ask for dry weather? Well, that's a good one. We've had plenty of that.",
        BURN))
    A(Q("cv_the_page_that_isnt_printed", "What the Schoolbook Left Out", SATHRELLE, "Chalk-Dust",
        "This is volume nine, and it's three hundred pages, and there isn't a word in it that's untrue. That's the clever part. It's only that there's something left out, and they've left it out so neatly that you'd never think to ask. I've got the words. My teacher gave them to me, and hers gave them to her, and that's forty one teachers. I can't write it down on a clean page, they count the paper. But if I'd got some of the "
        "books that the cadets carry, I could write it in the margins, very small, and put them back. It's the ninth generation of them up there, and a Cadet of the Ninth won't miss a book or two. They don't read them, they only learn them.",
        [k("Cadet of the Ninth", 6, BURN), C.fetch("cvq_school_book", 6)],
        "Take the ones with drawings in. Those are the children that I'm writing it for.",
        "Somebody's drawn a fish! Now, how did she know what one looked like?\n\nIt's quite short, you know, the page. I'll say it to you. 'It wasn't always like this. There was a lake. People made lanterns. Somebody will ask you, and when they do, you tell them.' That's all that there is. It's been said forty one times. That's "
        "forty two.",
        BURN, nxt="cv_what_was_it_like"))
    A(Q("cv_what_was_it_like", "What Was It Like Before", RAVANE, "Honour-Roll",
        "I found something in the edge of my book. It's in pencil, and it's so small that I thought it was dirt. It says that there was a lake, and that people made lanterns. I looked it up, and there's nothing. I looked up 'lantern', and there's a page missing, and I've never seen that there was a page missing before, and I've had that book for six years! There's an old man in the Old Quarter who tells stories. We're not supposed to listen. "
        "I can't go there in this uniform. Would you take him this? It's a question. I've only written the one, but I've got about four hundred.",
        [C.deliver("cvq_ravanes_question", "Take Cadet Ravane's question to Grandfather Ellandor in the Old Quarter")],
        "Fold it small. If they stop you, say that it's homework, and it is, in a way.",
        "Let me see. It's lovely writing. 'Was it cold?'\n\nWas it cold! Oh, my dear girl. You tell her to come and sit on my step, and to put a shawl over that uniform, and I'll tell her about it till the lamps go out. I've got no one to leave it to, did you know that? I'd been lying awake over it. "
        "'Was it cold?' That's just what I'd have asked.",
        BURN, turn_in_npc_id=ELLANDOR,
        grant_items=carry("cvq_ravanes_question", "A Folded Question", "A square of good paper, folded very small. She's got the best handwriting in the Academy.")))
    A(Q("cv_the_lines_straight", "The Line's Straight", TALWEN, "Digger's",
        "You can stand there if you like, but you'll have to move when I turn round. We go from here to there, and then from there to here. It's nine hundred years, and the line's not moved by a thumb. Only yesterday I hit something. I've never hit anything! My father never did. It's paper, all folded up, and there's wax in it. I've put my hat over it so that nobody'd see. I want to get it out, but there are those Old Kennel Hounds all "
        "along the row, and they've got nothing to do all day but smell what you're up to. Take the hounds off for a bit, would you, while I dig the wrong way?",
        [k("Old Kennel Hound", 10, BURN)],
        "Don't tread on the line. I know it doesn't matter. Don't tread on it, though.",
        "I got it out. It's a sort of a paper lamp, look, it's kept its shape. There's writing on the side, and there's some more on the back, as if she'd wanted to make sure of it.\n\nIt says, 'I want a cat.' I don't know who she was. I hope that she got it. I'm going to put this back, I think, and I'm going to dig round it. That'll put a bend in the line, and somebody'll come and "
        "shout. I don't mind. I'd like there to be a bend.",
        BURN))
    A(Q("cv_a_very_good_year", "A Very Good Year", KORRIN, "Vintage",
        "I've been to look at what the aldermen are drinking. Nobody's grown a grape in this world for a thousand years, so I thought that it was worth a look. They've got a cellar of it, and it's red, and it doesn't run out, and it was a gift. They're ever so proud. There was a lady at the signing, they say, and she'd a red coat, and she told them that they'd be such good company. They've been drinking it since. Now they don't sleep, "
        "and they pass laws all night. Every Wine-Fed Alderman wears her seal. Take the seals off the Wine-Fed Aldermen, and show Oryon what she's got her name on.",
        [k("Wine-Fed Alderman", 6, BURN), C.fetch("cvq_red_seal", 4)],
        "They'll offer you a glass. You know better than that by now, but they'll be very hurt about it.",
        "So she even did it to them! They'd already won. They were on her side, if they were on anybody's.\n\nShe can't leave a thing alone if it's happy. Poor fat devils, sitting up all night making laws about hedges. I knew their Governor, when he'd got two good wings and a temper. Do you know what he'd like? He'd like somebody to come in and fight "
        "him. I'll keep that in mind for you.",
        BURN, turn_in_npc_id=ORYON))

    # ================================================================================= THE GROWN-OVER CITY
    A(Q("cv_relieved_of_duty", "Relieved of Duty", TELLERON, "Wall-Walker's",
        "They're still on the wall. I say good morning to them. It was a very ordinary sort of a watch, the last one, and nobody came up to take over, and they were good soldiers, so they stayed. They'll challenge you. You'll give them your name, and it won't be on the list, because the list's two hundred years old, and then they'll do their duty. I've tried ordering them down in three dialects. "
        "It has to be somebody who walks in by the front gate as though they'd every right to. I've watched you do it. Go and relieve the Ivy Guard, and do it properly. They've earned that.",
        [k("Ivy Guard", 10, GROWN)],
        "Say 'I've got the watch' before you start. It's only four words, and it might make a difference.",
        "I saw one of them put his axe down first. Did you see it? He leaned it on the wall, and he squared it up.\n\nWhen I was young I was a sort of a guard, too. There was a gate, and I left it, and I'll not say any more than that. I've not told Sevrian that I know him. We say good evening. I'd like it if somebody came up one "
        "day and said that they'd got the watch.",
        GROWN))
    A(Q("cv_somebody_will_want_something", "Somebody'll Want Something", GORRUM, "Shopkeeper's",
        "You've come for something, I can see that, and I haven't got it. No, don't be kind about it! It's a shop. It ought to have it. I've got no nails, that's the trouble. I had a whole barrel, and I sold the last of them in the year of the big snow, to a very nice young couple, and I've been meaning to get some more in. Those old Rust Walkers are all nails. They're what the engineers left on, when they went home. I'd "
        "not ask, but if somebody comes in and wants a nail, and I've got to say no, then I shan't sleep.",
        [k("Rust Walker", 6, GROWN), C.fetch("cvq_good_nails", 6)],
        "I'll give you a fair price for them, and then you can buy one back, and that's business.",
        "Straight as you like! Listen to them go into the barrel. There, that's a lovely noise.\n\nMy granddaughter wants me to come downstairs with the rest. She's quite right. But somebody might come up that avenue, and they'd have been walking all day, and they'd see a light. You saw the light, didn't you? What would you have done if it'd been "
        "dark?",
        GROWN))
    A(Q("cv_a_very_nice_hat", "A Very Nice Hat", NAZKA, "Counter-Side",
        "He's had that hat in the window for as long as I've been alive. He dusts it. Every time that somebody comes by he tells them about it, and they say that it's very nice, and they don't buy it, because who needs a hat? I've got some money put by. If I buy it, he'll know. He knows my hands. So here's what I want you to do. Take the money, and buy the hat, and then take it down the stair "
        "to old Mother Halka on Lamp Street. She feels the cold. Don't you dare tell her who it's from, or I'll have it back within the week with a pie in it.",
        [C.deliver("cvq_the_hat", "Take the hat down to Mother Halka, Under the Drag")],
        "Haggle with him. He'll be so disappointed if you don't haggle.",
        "Is that for me? Who'd send me a hat? It's from the shop! That's the one out of the window, I've been looking at that for fifty years!\n\nI used to walk up there on a feast day, just to see if anybody had bought it, and I was always so glad when they hadn't. How do I look? Don't tell me. I'll go round to Olba's, she's got a glass. "
        "He sold it! He'll be beside himself.",
        GROWN, turn_in_npc_id=HALKA,
        grant_items=carry("cvq_the_hat", "A Very Nice Hat", "It's green felt with a feather in it. It really is a very nice hat.")))
    A(Q("cv_something_has_the_oar", "Something's Got the Oar", URDA, "Ferrywoman's",
        "I've had this crossing for thirty years, and there's an art to it. You go left round the bank, and you don't put your oar down by the counter. It's the flowers. They came up through the floor of the market about ten years back, and they were pretty, and then one of them ate a duck. Now they lean out over the water and wait. I had a gentleman on board last month and one of them took his whole lunch, and he was "
        "holding it at the time. Cut back the Strangler Blooms along the water for me. I'll row you over to the Oak when you've done, and you can put your hand on it. It's good luck.",
        [k("Strangler Bloom", 10, GROWN), explore(104, 101, "Put your hand on the Oak", GROWN)],
        "They go for anything that dangles. So tuck it in, whatever it is, or don't come crying to me.",
        "You went and touched it, didn't you? I can always tell. People come back a bit slower.\n\nIt's got a ring of iron in it, about so high, did you find that? It's grown right round it. That was the flagpole. There was somebody who stood there every morning and put the flag up. And one day I suppose he thought, 'I'll leave it for "
        "today.'",
        GROWN))
    A(Q("cv_who_was_the_first", "Who Was the First", JINSI, "Roostkeeper's",
        "Dey ain't bad neighbours. Dey take a goat now and den. But since de spring dey been in a temper, all of dem, scratchin' at dere own backs like dere's a flea in it. I got close to one when she was asleep. Dere's somet'in' hard in de fur, right between de shoulders, where you'd sit. Where somebody'd sit! My grandma wasn't lyin', mon. Dey used to ride dem. Every one of dem's grown "
        "round it, mother to daughter, like a t'ing you don't know you're keepin'. Get me some of dem. You gonna have to fight a Roost Wyvern for it, and I'm sorry about dat.",
        [k("Roost Wyvern", 8, GROWN), C.fetch("cvq_saddle_buckle", 4)],
        "Go for de shoulders, and watch dat tail, and if one picks you up den don' let go of her neither.",
        "It's a buckle. Look, somebody let it out one hole. He got fat! He got fat, and he let it out, and he went on flyin'.\n\nI been t'inkin' about dis since you went. I'm gonna make a strap. I got de buckle, and I got a young one up dere who like me, I scratch her ears. I'm sixty four. Somebody had to be de first one to try. I don' see why dere can't be a "
        "second.",
        GROWN))
    A(Q("cv_eleven_warchiefs", "The Eleven Guards", PERRIN, "Quillfeather",
        "I want to do this right, because I don't think that anybody else is going to. There were eleven of them. I've got nine names. The last one is the one that troubles me. She called an election, and nobody stood. She stayed on for a year in case somebody changed their mind, and then she swept out the hall, and she put the key under the mat. She put it under the mat! There'll be a record of it on the guards' badges, they'd scratch the "
        "Warchief's name on the back when they swore in. Get me some of those off the Ivy Guard. And do go and see the mat. It's outside the hall, on the road up.",
        [C.fetch("cvq_guard_badge", 6), explore(140, 62, "Look for the mat, on the road up to the Hall", GROWN)],
        "I've been in there with a tape measure. It's a very big room for one person.",
        "Here, and here, there's something. It's been rubbed off, but if you tilt it, that's an 'M'. That makes ten! And was the key there?\n\nI see that it was. I thought that it would be. You left it, didn't you? Yes, I left it as well. I'd like to write that it fell. People like it when a place falls, they know where they are with it. This one only got put "
        "away.",
        GROWN))
    A(Q("cv_the_bees_wont_go", "The Bees Won't Go", ORRASHA, "Orchard-Kept",
        "I've got nineteen hives, and they'll go anywhere in this valley that there's a flower. They won't go west. There's clover over by the Cold Forges up to your knees, and there isn't one of my girls that'll touch it. I went to see for myself. There are cats in there. They used to come and sleep under the trees, the big red ones, and they'd let you walk by. Now they pace. They don't sleep, and their eyes are "
        "wrong, and there's something round their necks. A cat doesn't put a ribbon on itself. Will you see to the Rust-Red Stalkers for me? I'd ask you to bring me one of the ribbons, but I don't want it near the honey.",
        [k("Rust-Red Stalker", 8, GROWN), C.fetch("cvq_red_collar", 3)],
        "They were never bad cats. There was one with a torn ear that I was fond of, so if you see her, don't tell me.",
        "Give me those, and I'll bury them. No, you'd better have them. There's a man that you know who collects these, isn't there? Telleron's told me.\n\nThe bees have gone over already. Look, there, that's the first of them. They don't hold on to a thing, bees. I'm trying to learn it from them. Was there one with a torn "
        "ear?",
        GROWN, nxt="cv_quieter_than_it_should_be"))
    A(Q("cv_quieter_than_it_should_be", "Quieter Than It Should Be", ORRASHA, "Leaf-Sweeper's",
        "Before you take those collars down to your man, go by way of old Thoma. He keeps the pool, in the shamans' valley. He told me last week that the water had stopped talking to him. I told him that he was getting deaf, and he said no, it wasn't that it'd stopped, it was that it was whispering, and it was whispering to somebody else. I didn't like that. Show him one of these. "
        "He's the last one left who knows how to ask.",
        [C.deliver("cvq_the_collars", "Take the red collars to Shaman Thoma, at the pool in the Quiet Lodge")],
        "Take your boots off by the pool. He won't say anything if you don't, but he'll look at them.",
        "Hold it over the water, and a bit lower. There, did you see her? No, you wouldn't have, she's gone already.\n\nShe stood just where you are. She'd got wet feet, she'd been paddling. She told me that it was the prettiest dead thing she'd ever seen, and could she keep it. I said that it wasn't dead. She said, 'No. That's what I like about it.' I've "
        "swept this pool every day since, and I can't get it clean. You'd better go and tell him where she's gone. She went down.",
        GROWN, turn_in_npc_id=THOMA,
        grant_items=carry("cvq_the_collars", "Three Red Collars", "Silk, every one of them. They're warm, as though somebody'd only just untied them.")))

    # ================================================================================= UNDER THE DRAG
    A(Q("cv_show_of_hands", "Show of Hands", KARGA, "Moot-Sworn",
        "I've got an item on the board here that says 'Rats', and it's been there for six years. We can't agree on it. Half of the street says get rid of them, and half says that they were here first, and there's a gentleman on the end who's got one called Susan. Then on the Tuesday they got into the seed corn. So it was put to the vote, and it's forty one to forty, and it was Susan's gentleman who changed his mind. He cried about it. "
        "The motion is that a Drag Rat's a rat. I need somebody to carry it out who doesn't live here, so that nobody has to be cross with them after.",
        [k("Drag Rat", 12, UNDER)],
        "There's one called Susan. She's got a bow on. A blue one, before you ask.",
        "That's carried, then, and I'll minute it. 'Rats, dealt with, one exception.'\n\nYou're thinking that it's a daft way to run a town. I've seen you. My great-grandfather was up there at the end of it, when there was one chair and it was always a big fellow sat in it. He said that you could hear a pin drop. You'll never "
        "hear a pin drop down here. I'm rather proud of that.",
        UNDER))
    A(Q("cv_mind_the_bread", "Mind the Bread", LOKO, "Bread-Warm",
        "You see how it's all warm on dis side? Dat's old Ragefire. Used to be bad t'ings in dere, long time ago, and somebody went down and dealt wit' dem, and den dealt wit' dem again, every week, for years! Nobody know why. Now it just keep de bread nice. But dere's a wet comin' up t'rough de floor. It got a mind of its own, it climb up on de shelf. It put out two of my ovens, and it was goin' for de "
        "cots. Nobody goin' for de cots. You go and mop up de Seepwater Ooze for me, and I'll put somet'in' in a bag for you to take back.",
        [k("Seepwater Ooze", 10, UNDER)],
        "It don' like salt. I'd give you some salt, but I need it for de bread.",
        "Dat's good, dat's good. Hold out your arms. No, it ain't de bread, it's de baby, she want to look at you.\n\nShe's six weeks. She never seen a stranger. Dat's what you look like, little one, dat's a person from somewhere else! She like you. She don' know yet dat dere ain't many. I'm gonna let her t'ink dat dere's loads.",
        UNDER))
    A(Q("cv_moving_the_beans", "Moving the Beans", SHENNA, "Sun-Follower's",
        "Everything on this street's a day behind, and it's because of my hip. The light's moved, and I haven't. It goes from that end to this end over the year, and then it comes back, and you've got to be there before it is. If I put a peg in where it'll be on the first of the month, then the boys can dig in the morning. It wants somebody who can bend down. There are three places. One's by the way in, one's by the "
        "mill, and one's up the far end where the brook comes out. Stand in it, and wait till it's on your face, and then put the peg in by your left foot.",
        [explore(48, 98, "Put a peg in by the way in", UNDER), explore(98, 68, "Put a peg in by the mill", UNDER), explore(144, 40, "Put a peg in where the brook comes out", UNDER)],
        "Shut your eyes when it gets to you. You don't have to. Everybody does, though.",
        "They're a bit crooked. They'll do, beans don't mind.\n\nWhen you've got all of the sun there is, up there, do you look at it? I've always wondered. I've got a cousin who went up to the shop, and he said there was so much of it that nobody was even standing in it. I couldn't sleep, thinking of that. All that light, "
        "just lying about on the ground.",
        UNDER))
    A(Q("cv_a_hundred_and_thirty_six", "A Hundred and Thirty Six", RUKK, "Lamplighter's",
        "A hundred and forty, there should be. It was a hundred and thirty nine on the Monday. I know every one of them. Number eleven smokes, and number sixty's got a chip in it that my dad did. It's not rats, and it's not kids. There's a gang gone to live down the Long Stair, and they've got it into their heads that if you've got all the lamps then you've got the street. I'd not mind so much if they'd "
        "light them. They're sat down there in the pitch black with my lamps in a sack! Get them back off every Lamp Thief that you see. I'll give each one a wipe, and I'll say sorry to it.",
        [k("Lamp Thief", 8, UNDER), C.fetch("cvq_street_lamp", 4)],
        "Take a light down with you, and hang on to it, because they'll be after that as well.",
        "Eleven, sixty, twenty two, and that's old ninety. She's all right. That's a hundred and forty.\n\nCome out on the street a minute. I always do the last one by hand, like that. You can see all the way down, now, see it? My dad used to say that it isn't for seeing by. He said that it's so if you're coming home, you can count them, and you know how far you've "
        "got to go.",
        UNDER))
    A(Q("cv_the_warsongs_trousers", "The Warsong's Trousers", OLBA, "Banner-Cut",
        "It's my nephew. He's fifteen, and he's grown four inches since the turnips, and I've let that hem down as far as it goes. I need wool. Now, there's no better wool ever made than what's hanging up in that old city on a stick, and it isn't doing anybody any good on a stick. They'd weave it double, so that it'd fly in a gale. I've done curtains out of the Frostwolves, and I've done a very nice christening robe out of the Shattered "
        "Hand. The Ivy Guard are still holding on to some. Ask them for it. I don't suppose they'll give it to you, but do ask.",
        [C.fetch("cvq_war_banner", 6)],
        "Red, if you can get it. He's got his heart set on red.",
        "Feel the weight of that! That'll last him until he's married.\n\nSome of the old ones say that it isn't respectful. Well, I'll tell you what I think. Somebody sat down and spun that, and somebody dyed it, and she'll have had cold hands. She wasn't thinking about a war. She was thinking, 'That'll keep the wind out.' And that's what it's "
        "doing. Stand still, I want to see what size you are.",
        UNDER))
    A(Q("cv_the_other_blue_ones", "The Other Blue Ones", TIZO, "Mushroomer's",
        "So, dere's blue, and dere's blue. De first blue, you put him in butter, and you cry, he's so good. De other blue, you see your grandma, and she tell you off. I can tell dem apart by de smell. But dere's a big fat t'ing been rollin' about in my rooms, de Spore Creeper, and it got spores all over it, and everyt'ing smell like it now. I ate one yesterday. My grandma say hello. She say your boots are filthy. Clear dem out, mon, "
        "and pick me some of de eatin' ones on de way, and we gonna find out if I taught you right.",
        [k("Spore Creeper", 8, UNDER), C.fetch("cvq_blue_cap", 5)],
        "If it starts talkin' to you den it's de wrong one. If it's right about you, den it's still de wrong one.",
        "Let me see. Dat's a good one, and so's dat. Not dat one. Not dat one neither, put dat down, wash your hands. De rest is all good!\n\nYou got a nose. My brother had a better one, and he got sure of himself. You see how I put his hat up dere? It's so dat every time I go to say 'I'm certain', I look up and I say, 'I'm nearly certain.' You remember dat. It's de "
        "best t'ing dat I know.",
        UNDER))
    A(Q("cv_the_top_step", "The Top Step", GRATHNOK, "Stairkeeper's",
        "Forty years I've sat on this step, and I've got a cushion now, so I'm not complaining. Nobody goes down, and nothing comes up. That's the arrangement. There was never anything written about it. Only there's been something breathing on the stair since the diggers started. It's those Blind Cave Lurkers, they can't see you, but they can hear your heart. They've been driven up from below. I'd like to know what "
        "a thing like that'd run away from. No, I wouldn't. I'd like them off my stair, and then I'd like to not know, in peace.",
        [k("Blind Cave Lurker", 8, UNDER)],
        "Breathe through your nose, and don't think about anything exciting.",
        "It's gone quiet. It's gone too quiet, that's what they say, isn't it? No, it's just quiet, thank you.\n\nI did go down, one time. I was a lad. The next floor's all little rooms with ten beds in, and names on the wall. The one after that hasn't got a wall. I put my hand out, and there was another hand. It wasn't rough with me. It turned me round, and it gave me a push. So I "
        "sit here, now, and I do the same for other people.",
        UNDER))
    A(Q("cv_her_bowl", "Her Bowl", HALKA, "Mother's",
        "It's a blue one with a chip out of it. I put it out every night, and I wash it every morning, and people are very good and they don't say anything. She was the best spear on the street. This man came, he was very handsome, he'd a brown coat on, and he stood just there and talked to her about something that couldn't be caught. I knew it when I saw her face. I packed her a bag. You've the look of "
        "somebody who goes in and out of places. If you know her, and she's called Rekka, she'll say that she's fine, and she'll say it quickly. Would you take her the bowl? I'd sooner that it was where she is.",
        [C.deliver("cvq_rekkas_bowl", "Take the blue bowl up to Rekka of the Low Drag, in the Long Lodge")],
        "Wrap it in this. It's an old banner, it's good and thick.",
        "Where did you get that?\n\nI'm fine, I've just got something in my eye. It's got the chip in it. I did that, I threw it at my cousin. She's been putting it out, hasn't she? She'd have put it out every night. I can't go back, that's the thing that he doesn't tell you. You can go and visit. But you've seen how it "
        "comes out, and you can't sit at the table and not say. I'll have my stew in this. Tell her that it's good stew. Tell her that he's old, but he's not dead yet, the pot, I mean. Tell her that I moved the beans.",
        UNDER, turn_in_npc_id=REKKA,
        grant_items=carry("cvq_rekkas_bowl", "Rekka's Bowl", "A blue clay bowl with a chip out of the rim. It's been washed so many times that the glaze has gone soft.")))
    A(Q("cv_they_didnt_stop_for_dinner", "They Didn't Stop for Dinner", YARROK, "Doorwatcher's",
        "There were six of them. They were good lads, I knew their mothers. They said that there was somebody knocking on the other side of the wall, and they fetched their picks, and I thought it was a bit of fun. That was in the autumn. They've not been home. They've not eaten. They got through, and there was a door there, already made, with a brass handle, and they've gone on digging anyway, straight past it, because they can't "
        "stop. There's a lot more than six of them now. I can't do it, I taught half of them to swim. Will you stop the Fevered Diggers? See what they've got wound round their hands.",
        [k("Fevered Digger", 10, UNDER), C.fetch("cvq_digger_thread", 4)],
        "If one of them says my name, then don't tell me which one it was.",
        "So that's all of them. I'll go round and tell the mothers. No, I'll do it. It ought to be somebody who knew them.\n\nIt's silk, is it? For the blisters. She'll have said, 'Your poor hands.' I can just hear it. You're going through there, aren't you? I can't stop you, I'm only the doorwatcher. It isn't "
        "locked. I don't think that it's ever been locked. I think she'd be hurt if you didn't come in.",
        UNDER))

    # ================================================================================= THE RED COURT
    A(Q("cv_say_please_to_the_doors", "Say Please to the Doors", ISOLDE, "Thorne's",
        "Listen, because I'll only say it the one time, and I'll say it quietly. This was a city called Vael Roth. You won't have heard of it. It won a war that you won't have heard of, either. The King asked for help, and he got it, and then she came for supper, and somebody laughed at the wrong moment. Everything that you can see is what's left of the people who were in the room. She isn't here every day. But the guards are, and they tell her "
        "things. So I'd like there to be fewer of the Lacquered Guard, and I'd like them not to have the time to tell anybody. And mind your manners. I'm not joking, please, mind your manners.",
        [k("Lacquered Guard", 8, COURT)],
        "Don't step over the red channels, use the bridges. She thinks that it's rude to step over them.",
        "They went down without a sound. They always do. There's nobody inside, you know, it's only the manners that are left.\n\nI had a big mouth when I was young. I was thrown out of every inn on the coast. He sent me here for a week, to look round, and I haven't raised my voice since. I say 'excuse me' to chairs. I hope that you never have to find out what "
        "I mean.",
        COURT))
    A(Q("cv_it_doesnt_come_out", "Mosquitoes in the Laundry", PERPETUA, "Laundress's",
        "I've tried salt, and I've tried milk. I've tried a paste that my mother swore by. I'll have a tablecloth out on the line, and it's white, it's nearly white, and then along come those things with the collars on, and they settle on it. They've been in the basin, you see. They've got it all over their feet. She breeds them. She's got a name for each. I'm not allowed to flap at them. "
        "You could, though. You don't work here. If something were to happen to the Collared Mosquitoes on a Tuesday, then I could have one clean cloth, just the one, before I've got to start again.",
        [k("Collared Mosquito", 10, COURT)],
        "They whine just before they bite. The big ones wait until you've stopped listening for it.",
        "Look at it! Come here, look at that, hold the corner. Do you see how white that is?\n\nI'd forgotten what it was like. I'm going to fold it up, very small, and I'm going to put it inside my dress, next to me, where nobody'll look. If she asks for it I'll say that I lost one. I've never lost one. I wonder what she'd do. I find that I "
        "don't mind so much.",
        COURT))
    A(Q("cv_how_small_it_was", "How Small It Was", SLIGHTS, "Clerk's",
        "It's all in the ledger. She likes it kept up to date. I write down who, and I write down when, and I write down what it was that they did. People always think that it must've been something dreadful. I don't say anything. I'm going to put this pen down, though, and I'm going to look out of the window for a while, and if you were to go and read what's carved on the three benches, then I couldn't possibly stop you. One's in the Guests' "
        "Gardens, one's in the Kneeling Court, and one's in the Long Gallery. Then come and tell me that I've been wasting my time in being careful.",
        [explore(48, 82, "Read the bench in the Guests' Gardens", COURT), explore(112, 142, "Read the bench in the Kneeling Court", COURT), explore(168, 100, "Read the bench in the Long Gallery", COURT)],
        "Don't read them out loud. They're not in any order, she remembers all of it at once.",
        "'He yawned at supper.' 'They'd run out of the good plates.' 'She said that red was a brave choice.' That last one was a street of four hundred houses.\n\nI've got it all in here. There isn't one entry that's longer than a line. I used to be a clerk of births, you know. It's the same ledger. You just turn it over, and you start "
        "from the back.",
        COURT))
    A(Q("cv_one_tree_to_a_family", "Labels for the Roses", EMMERICH, "Rosarian's",
        "I've got to get it done before they flower again, or I shan't be able to read them. There's a label on every tree, with the family's name on it, and the wall's been creeping. It takes them. The roses grow out in the night, and they fold themselves round one, and in the morning it's just more wall. There were two hundred trees when I started, and I know that there were, because I planted them. If a label goes, "
        "then that's it, there isn't anybody who'd know. Go in with something sharp, and get the labels back out of the Rose Walls. I'll tie them all on again. I'll use wire this time.",
        [k("Rose Wall", 8, COURT), C.fetch("cvq_name_tag", 6)],
        "They'll close up behind you, so always leave yourself a way to back out of it.",
        "The Harrows, that's six. The Lindqvists were four, and there was a dog. And here's the Amadis! I'd thought that they'd gone.\n\nShe asked me how I could bear to do it. She was really interested. I said that somebody ought to know what they were called. She thought about it, and she smiled, and she said, 'I do.' And she does, she knows every single one, and she remembers their birthdays. "
        "I've not slept very well since that.",
        COURT))
    A(Q("cv_the_terms", "The Terms", VALCOURT, "Minister's",
        "I drew it up. I was a very good lawyer, and I went through it for three nights, and I couldn't find anything wrong with it. We'd have the victory. She'd have 'what was spilled'. That's all that it said. I thought that it meant the battle! I thought that it was a poetic sort of a phrase. The courtiers have got it now, she gave it out to them as a party game, a page each. I want to read it again, all together. I want to see where it was. I've been over it so often "
        "in my head, and there must have been a word. Get me the pages back from the Oxblood Courtiers.",
        [k("Oxblood Courtier", 8, COURT), C.fetch("cvq_contract_page", 6)],
        "They'll bow to you first. Don't bow back, or you'll be there all night.",
        "Here it is. Here, it's the ninth clause. '...what was spilled, and what is spilled, and what is yet to be.' It's in the same size of writing as the rest. It was there the whole time.\n\nHe read it. The King did. I handed it to him, and he read that line, and he looked up at me, and I saw that he'd understood it, and he signed. He "
        "thought that he'd be the only one. He's out there by the basin now. He's standing very straight. He's still trying to pay for it all himself.",
        COURT))
    A(Q("cv_four_thousand_and_nine", "Four Thousand and Nine", ODILE, "Candle-Kept",
        "I've got a taper for each of them. I start at the west gate at noon and I finish at the empty end by midnight, and there's a bit of a rush over the bridges. She likes to come round the corner and see them all lit up. It's my knees, today. I'm not going to get there, and if there's a dark one, she'll notice. She'll ask me whose it is. Then I'll have to say it. Please, would you do the three that are furthest off? It's by the west gate, and by the east gate, and "
        "right up at the top in the Empty Quarter. And if you see a Red Glass Hound then mind yourself, because they've been let out.",
        [k("Red Glass Hound", 8, COURT), explore(26, 108, "Light the window by the west gate", COURT), explore(184, 100, "Light the window by the east gate", COURT), explore(166, 36, "Light the window at the top of the Empty Quarter", COURT)],
        "Don't look in. There's nothing there, and that's what you'd be looking at.",
        "All of them, and it isn't midnight. You're very good.\n\nThat one at the top's mine. I had the corner room. I wasn't in, that's all it was, I'd gone across the road to borrow an egg. So when she'd finished she looked round, and there I was, stood in the street with an egg in my hand. She laughed until she had to sit down. She said that I could do the "
        "candles.",
        COURT))
    A(Q("cv_his_coat", "I Can't Find My Coat", ROTH, "Last Guest's",
        "It's a grey one. It's got a fur collar, and there's a letter in the pocket from my wife. I gave it to a chap at the door with very long fingers, and he gave me a ticket, and it's number seven. So I went back for it, after the, well, after. He looked at my ticket, and he said, 'I'm so sorry, sir, that's somebody else's.' They've all got number seven! I've been round and round. I can't go home without it. What would I tell her? If "
        "you could get the tickets off the Silver-Fingered Stewards, one of them's got to be the right one.",
        [k("Silver-Fingered Steward", 6, COURT), C.fetch("cvq_cloak_ticket", 6)],
        "Be civil to them. I called one of them 'you there', and he's remembered it.",
        "Seven, seven, seven. That one's a one. Oh, it's a seven that's been bent.\n\nThere isn't a coat, is there? I think that I've known that for some time. There's a gate just down there, and there's nobody on it. I could walk out of it in my shirt. I've looked at it every night. Only I'd have to turn my back, you see, to do it. I'll just have one more look by the "
        "stairs.",
        COURT))
    A(Q("cv_she_didnt_look_round", "She Didn't Look Round", ISOLDE, "Back-to-the-Wall",
        "She's here today. The windows are all lit, and the hounds have gone up to the far end, and there's nobody on the bridges. I don't want you to do anything about it. I want you to go up by the great red door, at the north of it, and stand behind the hedge, and look. Then I want you to come away, and that's all. He asked me for it. He said, 'Let them have a look at her.' I told him that it was a stupid thing to ask, and he said yes. "
        "If she turns her head, then you run, and you don't come back to me, you go anywhere else.",
        [explore(98, 34, "Look at her, from behind the hedge by the great red door", COURT)],
        "Don't think about her while you're doing it. Think about something dull. I do the times tables.",
        "You've seen her, haven't you? Sit down here, and put your head between your knees.\n\nShe was only sitting there. That's what they all say. She'd got her back to you, and a glass in her hand, and her feet up on a chair, and she was humming. It's nothing at all, is it? And then you noticed that you'd stopped breathing. She knew that you were there. She'll have "
        "known since the gate. She just didn't think that you were worth turning round for. You want to stay that way for as long as you can.",
        COURT, requires_quests=["cv_say_please_to_the_doors"], nxt="cv_worth_turning_round_for"))
    A(Q("cv_worth_turning_round_for", "What Was She Humming?", ORYON, "Worth-the-Hunt",
        "She was humming! What was she humming? No, don't tell me, I'll only have it in my head all day. She didn't turn round for you, then. I'm quite offended, on your behalf. I've been hunting that woman since before there was a word for it, and I'll tell you something about her that I shouldn't. She can't abide a mess. She'll put up with being hated, she's fond of it. But you go through that nice clean court of hers "
        "with your boots on, and you leave the doors open, and you break the good glasses. Start with every Lady-in-Waiting that you see, and then a Red Glass Hound or six, and then that lovely polished Lacquered Guard. Leave it untidy, and see if she doesn't look up.",
        [k("Lady-in-Waiting", 8, COURT), k("Red Glass Hound", 6, COURT), k("Lacquered Guard", 6, COURT)],
        "I won't be there. I'd love to be there. If I'm there then it's about me, and I want this one to be about you.",
        "She looked up. I felt it. It was like when a room goes cold because somebody's opened a door at the other end of the house.\n\nThat's it, then, she knows your face. I'm so proud! I could kiss you, and I might, and you'd be no use to anybody for a week. You're on her list now. It's a very long list, and she's in no hurry, and there's nobody that I'd sooner have on it. Go and sit by the fire. Bertolt's kept you a "
        "bowl. I'm going to go and look at that hook on the wall for a bit.",
        LO))
    return out


#: (tools/caverns_quests.py FINALES): made by hand, item level 67
FINALES = {
    "cv_a_ribbon_on_the_bell": [
        ("Iron Bell Clapper", "main_hand", "mace_1h", "t_parry", "It rang once, and everybody in the lodge put down their spoons."), ("Selwen's Rope", "waist", "leather", "a_crithit", "She wore it round her for a week, in case the sea remembered."),
        ("Shawl of the Last Evening", "back", "cloth", "w_mp5", "It's warm from the sun, and it always will be."), ("Glass-Walker's Boots", "feet", "mail", "h_haste", "Keep moving, that's all they want."), ("Sea-Glass Signet", "ring", "accessory", "c_hit", "Somebody said 'one more minute'.")],
    "cv_a_very_good_year": [
        ("Alderman's Sash", "waist", "cloth", "c_crit", "It was let out a good many times, and then it was let out again."), ("Confiscated Truncheon", "main_hand", "mace_1h", "w_haste", "It's been cleaned."), ("Desk Sergeant's Breastplate", "chest", "plate", "t_health", "It's got a pen holder."),
        ("Jester's Pendant", "neck", "accessory", "a_haste", "It's about the Governor. You had to be there."), ("Highway Robber's Leggings", "legs", "leather", "a_pen", "Nobody'd thought of it for a thousand years.")],
    "cv_quieter_than_it_should_be": [
        ("Pool Sweeper's Staff", "main_hand", "staff", "w_crit", "It's a broom. He'd want you to use it."), ("Torn-Ear's Mantle", "shoulder", "leather", "a_big", "She slept under the apple trees."), ("Beekeeper's Veil", "head", "mail", "h_both", "You can hear them in it, if you're quiet."),
        ("Thoma's Wet Boots", "feet", "cloth", "c_haste", "He takes them off, by the pool."), ("Wall-Watch Shield", "off_hand", "shield", "t_dodge", "It was left leaning on the wall, squared up.")],
    "cv_her_bowl": [
        ("Mother Halka's Good Spoon", "off_hand", "tome", "w_pure", "It's a book of recipes, really. There's a spoon in it to keep the place."), ("Packed Bedroll", "back", "cloth", "a_crit", "She knew it when she saw her girl's face."),
        ("Champion's Street Spear", "main_hand", "polearm", "a_penhaste", "Rekka left it by the door so that she'd have to come back for it."), ("Banner-Cloth Gloves", "hands", "plate", "p_big", "They were a flag, and they're much more use now.")],
    "cv_the_terms": [
        ("Ninth Clause Signet", "ring", "accessory", "c_shfr", "It's in the same size of writing as the rest."), ("Valcourt's Robes of Office", "chest", "cloth", "c_bighaste", "He's kept them pressed. He can't think why."), ("Bloodspill Blade", "main_hand", "sword_1h", "s_haste", "It was a poetic sort of a phrase."),
        ("Signatory's Gauntlets", "hands", "plate", "t_block", "There's a mark on the right thumb that won't come off."), ("Scholar's Reading Cap", "head", "leather", "w_crit", "There must have been a word.")],
}
EPIC_FINALE = ("cv_worth_turning_round_for", [
    ("Polished Hall Boots", "feet", "leather", "a_bighaste", "You left every door open behind you."),
    ("Broken Spectacles Case", "off_hand", "tome", "c_big", "There were twelve. She'll have counted."),
    ("Music Box Locket", "neck", "accessory", "any_healmp", "He's got it in his head now, and he's furious."),
    ("Quartermaster's Shoulders", "shoulder", "plate", "s_bighit", "It's a very long list, and she's in no hurry."),
    ("Stargazer's Band", "ring", "accessory", "any_tank", "It went cold at the other end of the house."),
])
