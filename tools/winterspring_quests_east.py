"""
Winterspring East's quests (56-58): Owl Wing Thicket, Winterfall Village, the Muskeg, the Ice Thistle Hills,
Frostwhisper Gorge and the Ice Thistle Caves, with Everlook's jobs on this side of town. Part of
tools/winterspring_quests.py.
"""
from tools.winterspring_quests_common import (  # noqa: F401
    Q, k, boss, explore, fetch, deliver, gather, carry,
    WE, THISTLE,
    RUSK, SHAELA, GRIZZLE, GABBY, PIP, WICKET, VIZZLE, QUILL, FIZZWICK, TAZZ, MIZZY, ROSALIE, ANAIS, NETTLE,
    BURR, MAELIS, JUNE, RYN,
    OWL_NESTS, MUSKEG_HEART, MUSKEG_WEST, KETTLE, VILLAGE_LOOK, HILLS_N, GORGE_DEEP)


def build(A):
    # ============================================================================== WINTERFALL VILLAGE
    A(Q("wq_what_burr_cant_see", "What Burr Can't See", BURR, 56, 57, "Ashpelt",
        "That's Winterfall Village down there, and it was my mother's village before she married into the "
        "Timbermaw. I watch it from this ridge every day, and every day the smoke over it gets darker. My cousins "
        "would know me the moment I walked in, and they'd tear me apart for being Timbermaw. You they don't know. Go "
        "down into the middle of the village and look at it properly, then come back and tell me what you saw.",
        [explore(VILLAGE_LOOK, "Look at the middle of Winterfall Village", WE)],
        "Look at the totems, and look at the children if there are any. They're the two things that tell you "
        "whether a village is still alive.",
        "The totems are black, and there aren't any children. I didn't want to hear that, and I'm glad I did.\n\n"
        "Something is making them like this, and it isn't only the rot. There's one of them who's worse than the "
        "rest, a big one who sits at the top of the village. I know his name.",
        zone=WE))
    A(Q("wq_ursoltak_the_rotted", "Ursol'tak the Rotted", BURR, 57, 58, "Elder-Cousin",
        "Ursol'tak was my uncle, my mother's eldest brother, and he taught me to fish through the ice when I was a "
        "cub. He was the strongest of the Winterfall and the gentlest, and now he's the worst of them. The rot took "
        "him first and it took him furthest, and the others follow him because they always did. As long as "
        "Ursol'tak the Rotted is alive, Winterfall Village will never come back to itself. Please go down there and "
        "give my uncle the rest the rot won't let him have.",
        [boss("Ursol'tak the Rotted", WE)],
        "If he says my name, don't stop. It won't be him saying it, whatever it sounds like.",
        "He's gone, then. I'll sing for him tonight, the old way, the way he taught me.\n\nThe village is quieter "
        "without him. That isn't the same as better, but it's where better starts.",
        zone=WE, requires_quests=["wq_what_burr_cant_see"]))
    A(Q("wq_eyes_on_the_treeline", "Eyes on the Treeline", NETTLE, 56, 57, "Nettle's",
        "East gate's the road to Winterfall country, and the Winterfall Ursa have started coming right up to the edge "
        "of the trees. They used to trade with us, bark and honey for salt and needles. These days they throw rocks, "
        "and last week one of them threw a log at my sergeant. He's fine, but he's off duty for a fortnight and I'm "
        "doing his shifts. Go out past the treeline and push the ursa back toward their village.",
        [k("Winterfall Ursa", 8, WE)],
        "They're slow, but they're very heavy. Don't let one land on you, because it won't be getting up quickly.",
        "Nothing came out of the trees this morning, and I got to drink my coffee hot for once.\n\nThe sergeant says "
        "he'll buy you a drink when he's back on his feet. He's lying, but it's the thought that counts.",
        zone=WE))
    A(Q("wq_the_den_watchers", "The Den Watchers", NETTLE, 57, 58, "Gatewatch",
        "The ursa were bad enough, but now there are Winterfall Den Watchers in the creek below the village, and they "
        "don't throw rocks. They stand in the water and watch the road, and when a caravan goes past they follow it "
        "all the way to my gate. Nobody can sleep with them standing out there. My captain wants them gone, and for "
        "once I agree with him. Go down to the Winterfall Creek and see off the den watchers.",
        [k("Winterfall Den Watcher", 8, WE)],
        "They're called watchers for a reason. They'll see you long before you see them, so don't bother sneaking.",
        "The creek's empty and the road's quiet. I slept a full night for the first time this month.\n\nWhatever "
        "they were watching for, they won't be telling anyone now.",
        zone=WE, requires_quests=["wq_eyes_on_the_treeline"]))
    A(Q("wq_a_sample_of_the_rot", "A Sample of the Rot", ANAIS, 56, 57, "Clinician's",
        "I was on night shift at Whitehorse General when the lights went out, and I've been the doctor in this town "
        "ever since. Mostly that means frostbite and goblins who've blown themselves up, but this week I had a trapper "
        "who'd been clawed by a Winterfall Ursa. The wound turned black, and the black spread. I cut it out in time, "
        "and I want to know what it was before somebody comes in too late. Bring me scrapings of the rot from the "
        "ursa round Winterfall Village.",
        [fetch("wsq_rot_sample", 5, "Rot Samples from Winterfall Ursa in Winterspring East")],
        "Seal the jar the moment you've scraped it, and keep it away from any cut on your hands. I mean that.",
        "It's alive, in its way. Not alive like a bug, but alive like a mould, and it grows toward warmth.\n\nThat explains why "
        "it came up out of the ground in the cold. It's been looking for something warm to grow into, and the "
        "Winterfall were the first thing it found.",
        zone=WE))

    # ============================================================================== OWL WING THICKET
    A(Q("wq_wisps_in_the_nests", "Wisps in the Nests", MAELIS, 56, 57, "Featherveil",
        "The great owls have roosted in this thicket for a thousand years, and something has been raiding their "
        "nests. I sat up three nights to see what it was, and on the third I saw it: Thicket Wisps, drifting into the "
        "nests and drinking the light out of the eggs. Wisps don't do that, or they never did before the worlds came "
        "together. The owls are attacking anything that moves now, because they can't see the thing that's hurting "
        "them. Drive the wisps out of Owl Wing Thicket before there's no next generation left.",
        [k("Thicket Wisp", 8, WE)],
        "The owls won't know you're helping. Keep clear of the big ones while you work, or they'll take you for a "
        "thief too.",
        "The eggs are warm again this morning. One of them is moving.\n\nI don't know why the wisps changed, and that "
        "worries me. But the owls will sleep tonight, and so will I.",
        zone=WE))
    A(Q("wq_old_moonfeather", "Old Moonfeather", MAELIS, 57, 58, "Moonfeather",
        "Old Moonfeather is the eldest of the great owls, and she was old when my grandmother first came to this "
        "thicket. She lost her own nest to the wisps, every egg in it, and she hasn't been the same since. Now she "
        "dives at the younger owls and drives them off their nests, and the whole roost is coming apart round her. I "
        "can't heal what's wrong with her, and I've tried for a month. Find Old Moonfeather in the thicket and give "
        "her peace.",
        [boss("Old Moonfeather", WE)],
        "Don't look into her eyes. She can hold a mind still with them, and she'll take her time with you while "
        "you're standing there.",
        "The roost settled the moment she fell. The young ones are back on their nests.\n\nI'll keep one of her "
        "feathers by the moonwell. She deserved better than this, and she was beautiful for a very long time.",
        zone=WE, requires_quests=["wq_wisps_in_the_nests"]))
    A(Q("wq_owls_on_the_east_road", "Owls on the East Road", GRIZZLE, 56, 56, "Counting-House",
        "The east road to the muskeg used to be my best road. Now the Owl Wing Screechers dive on every cart that goes "
        "down it, and my carters won't go out without an escort I can't afford. I lost a whole crate of brass fittings "
        "last week to a bird that wanted the shine. Somebody told me the owls are angry because something's raiding "
        "their nests, and I don't care why they're angry. Go east and teach the screechers that my carts aren't "
        "worth the trouble.",
        [k("Owl Wing Screecher", 8, WE)],
        "If you see my brass fittings in a nest, bring them back. I'm not asking you to climb a tree, but I'm not "
        "telling you not to.",
        "The carts are running again, and the carters have mostly stopped complaining.\n\nThat's two roads open on my "
        "watch. When the Steamwheedle board asks how the year went, I'll have something to tell them.",
        zone=WE))

    # ============================================================================== THE MUSKEG
    A(Q("wq_reading_the_muskeg", "Reading the Muskeg", JUNE, 56, 56, "Waterreader's",
        "My grandfather taught me to read a muskeg before I could read a book, out on the land past Fort McPherson. "
        "You read it by where the water stands, where the moss is soft and where the spruce leans over, and you never "
        "walk where you can't see the bottom. This muskeg is the same as ours, but something's moved the water since "
        "spring, and the caribou have stopped crossing where they used to. I'd go myself, but my ankle's still bad from the last time it took me. Go and look at the heart of the muskeg and "
        "the kettle lake beside it, and tell me where the water's standing.",
        [explore(MUSKEG_HEART, "Read the heart of the Muskeg", WE),
         explore(KETTLE, "Read the shore of the kettle lake in the Muskeg", WE)],
        "Step on the hummocks, not between them. If the ground moves under you, step back the way you came and don't argue with it.",
        "The water's risen in the middle, and the hummocks are going under. That's why the caribou cross further "
        "north now.\n\nRosalie in Everlook will want to know. She's been looking for her herd since the snow came.",
        zone=WE))
    A(Q("wq_muskeg_wolves", "Muskeg Wolves", JUNE, 57, 57, "Muskeg-Walker's",
        "Every Muskeg Wolf in the east has learned that the caribou are slow in the deep water, and they wait at the crossings "
        "for them. Back home on the Peel, the wolves and the caribou kept each other honest, and nobody minded. These "
        "wolves are bigger than ours and there are more of them, and the calves aren't getting across at all. Rosalie "
        "would never ask, because her people respect the wolf as much as the caribou. I'm asking, then, because somebody has to. Thin out the muskeg "
        "wolves at the crossings so the calves have a chance.",
        [k("Muskeg Wolf", 8, WE)],
        "They hunt from the reeds at the water's edge. Walk where they can see you and let them come to you.",
        "The calves are crossing again. I watched a whole line of them this morning, nose to tail, all the way "
        "over.\n\nI didn't tell Rosalie it was you. She'll guess, and then she'll pretend she didn't.",
        zone=WE, requires_quests=["wq_reading_the_muskeg"]))
    A(Q("wq_a_letter_for_june", "A Letter for June", QUILL, 56, 56, "Postmark",
        "Half of what comes up the mountain is addressed to places that aren't there any more, and the other half is "
        "addressed to people I've never heard of. This one's for June Tetlichi, at Fort McPherson on the Peel River. "
        "Fort McPherson isn't anywhere I can find, but there's a June Tetlichi living out in the muskeg east of town, "
        "and I'd bet my postbag it's her. The stamp has a caribou on it. Take it out to her in the Muskeg, east of "
        "the gate.",
        [deliver("wsq_letter_june", "Bring the letter to June Tetlichi in the Muskeg")],
        "She lives out where the ground's soft. Mind where you put your feet on the way out.",
        "It's from my cousin in Inuvik. She wrote it the spring before, about the ice breaking up early on the "
        "river.\n\nShe always wrote about the ice, every year. I suppose I'm the one who has to keep an eye on it now.",
        zone=WE, turn_in_npc_id=JUNE,
        grant_items=carry("wsq_letter_june", "A Letter for June Tetlichi", "A soft envelope with a caribou on the "
                          "stamp, addressed to Fort McPherson. The paper smells faintly of woodsmoke.")))
    A(Q("wq_toad_legs", "Toad Legs", FIZZWICK, 56, 56, "Innkeeper's",
        "The goblins who come up from Booty Bay keep asking for toad legs, and I keep telling them I'm out. I was "
        "always out, because there aren't any toads in Winterspring. Then somebody told me about the Muskeg Toads east "
        "of town, as big as a dog and twice as ugly, and my whole menu changed. Fried in butter they're a delicacy, "
        "and in Booty Bay they go for a silver a plate. Bring me legs from the muskeg toads and I'll make us both a "
        "fortune.",
        [fetch("wsq_toad_legs", 8, "Muskeg Toad Legs from Muskeg Toads in the Muskeg")],
        "Don't let them lick you. I don't know what happens if they lick you, and I'd rather not find out in my inn.",
        "Look at the size of these. They'll go for two silver each, with a little garlic.\n\nThe Booty Bay crowd is "
        "going to think they've died and gone home. Your plate's on the house again.",
        zone=WE))

    # ============================================================================== THE CARIBOU (ROSALIE)
    A(Q("wq_where_the_herd_went", "Where the Herd Went", ROSALIE, 56, 56, "Herdwatcher's",
        "My people have lived on the Porcupine River at Old Crow for longer than anyone's counted, and we followed "
        "the caribou every spring. When the worlds came together, the caribou came with us, a whole herd of them, and "
        "I haven't seen them since the first snow. I've walked out looking every day this month, and all I've found are old tracks. June Tetlichi says they're crossing the muskeg further north than "
        "they used to. Go out and find where the herd has gone: the western edge of the muskeg first, then the open "
        "ground below the Ice Thistle Hills.",
        [explore(MUSKEG_WEST, "Look for the caribou on the western edge of the Muskeg", WE),
         explore(HILLS_N, "Look for the caribou below the Ice Thistle Hills", WE)],
        "Look for the trails first, not the animals. A herd leaves a path in the snow like a road, and it's easier to spot than they are.",
        "They're there, the whole herd. You saw them below the hills, with the calves in the middle.\n\nAt home we "
        "called the calving ground the place where life begins. I didn't know if they'd find one here, and they have.",
        zone=WE))
    A(Q("wq_rot_fed_bears", "Rot-Fed Bears", ROSALIE, 56, 57, "Calfwatch",
        "The bears that live along the Winterfall Creek have been eating the rot. They pick it off whatever the "
        "furbolgs leave behind, and it's made them big and strange. The Rot-Fed Bears come down to where the caribou "
        "calve and take the young ones out of the middle of the herd, which no healthy bear would ever do. At home a "
        "bear that took calves like that would be shot, and nobody in my family would argue. Go up the Winterfall Creek and put "
        "the rot-fed bears down.",
        [k("Rot-Fed Bear", 8, WE)],
        "Don't eat the meat, whatever you do. My grandmother would've said so, and she'd have been right.",
        "No bears near the calves this morning. I counted them twice to be sure.\n\nThe herd doesn't know you, and "
        "they'll never thank you. I'll do it for them.",
        zone=WE, requires_quests=["wq_where_the_herd_went"]))
    A(Q("wq_the_patriarchs", "The Patriarchs", ROSALIE, 57, 58, "Calving",
        "The herd has started calving below the Ice Thistle Hills, and that's the worst place it could've chosen. The "
        "Ice Thistle Patriarchs come down off the hills at night and carry calves back up into the caves. I watched "
        "one do it, and it held the calf like a child holds a doll. I can't move the herd, and nobody can move a herd "
        "that's chosen its ground. Go up into the Ice Thistle Hills and deal with the patriarchs.",
        [k("Ice Thistle Patriarch", 6, WE)],
        "They're older and bigger than the yetis you've seen, and they've got more sense. They'll wait for you to "
        "come to them.",
        "The calves are staying put now. Every morning there are as many as there were the night before.\n\nMy "
        "father would've liked you. He'd have told you so, very quietly, and then never said it again.",
        zone=WE, requires_quests=["wq_where_the_herd_went"]))

    # ============================================================================== THE ICE THISTLE HILLS
    A(Q("wq_giants_on_the_hills", "Giants on the Hills", GABBY, 56, 57, "Town Crier's",
        "Hear ye, hear ye, there are giants walking the Ice Thistle Hills! A trapper told me yesterday, and a carter "
        "the day before, and both of them were sober, which is rare. The Frostmaul Giants are as tall as the water "
        "tower and they've been tearing up the hills looking for something. If they come down off the hills, they'll "
        "walk straight through the east gate. Go and see the giants for yourself, and bring the town a story with a "
        "happy ending.",
        [k("Frostmaul Giant", 6, WE)],
        "I'll want one good detail for the front of the sheet: a footprint, a noise, the look on their faces.",
        "The giants are falling, and the hills are quieter! That's tomorrow's headline, in letters as big as I can "
        "afford.\n\nI'll leave out the part where you nearly got stepped on. Heroes don't get stepped on.",
        zone=WE))
    A(Q("wq_ragecrag_the_frostmaul", "Ragecrag the Frostmaul", PIP, 57, 58, "Bountiful",
        "The biggest bounty I've ever written is for a giant called Ragecrag the Frostmaul. He walks the Ice Thistle "
        "Hills and buries anybody he sees under an avalanche, and he's buried four caravans, two survey teams and a "
        "very unlucky goat. The Mayor put up half the bounty and the Steamwheedle board put up the rest. That's more "
        "money than I've ever seen in one line of my book. Find Ragecrag in the hills and close his line for me.",
        [boss("Ragecrag the Frostmaul", WE)],
        "He'll throw the mountain at you, and I mean that. When you hear rocks moving, get out from under them.",
        "Ragecrag, closed, paid and balanced. My hands are lighter than they've been all year.\n\nDon't tell the "
        "Mayor how much the board put in. He thinks they matched him.",
        zone=WE))
    A(Q("wq_the_east_survey", "The East Survey", WICKET, 56, 57, "Cartographer's",
        "East is where it all gets strange. The muskeg wasn't there before the worlds came together, and neither were "
        "half the hills. I sent an apprentice out to map it, and she came back with a drawing of a lake I'm sure was "
        "a forest the week before. Somebody with steadier boots needs to look. Go and survey the owls' thicket, the "
        "middle of the muskeg and the open ground below the Ice Thistle Hills.",
        [explore(OWL_NESTS, "Survey Owl Wing Thicket", WE),
         explore(MUSKEG_HEART, "Survey the middle of the Muskeg", WE),
         explore(HILLS_N, "Survey the open ground below the Ice Thistle Hills", WE)],
        "Count the steps between places if you can. I'll trust your feet more than I trust any map I've drawn lately.",
        "The muskeg's grown since the spring. It's eating the forest from the west.\n\nI'll draw it the way it looks today and "
        "date the sheet. By next year I'll have to draw it again, but at least I'll know which way it's going.",
        zone=WE, requires_quests=["wq_the_west_survey"]))
    A(Q("wq_matriarch_icemaw", "Matriarch Icemaw", RUSK, 57, 58, "Guardsman's",
        "The Ice Thistle Caves are under the hills in the south-east, and the yetis in them have never given the "
        "Guard any trouble. Then Matriarch Icemaw moved in, a yeti bigger than anything I've seen, and the rest of "
        "them started raiding the road. My guards say she's taken the whole cave for her den and she's teaching the "
        "young ones to hunt goblins. I'd rather they learned to hunt something else. Go into the Ice Thistle Caves "
        "and put an end to Matriarch Icemaw.",
        [boss("Matriarch Icemaw", THISTLE)],
        "She's got a slam that'll knock you flat. When she rears up, get out of the way, and don't wait to see "
        "why.",
        "Icemaw's gone, and the yetis have gone quiet. My guards are walking the east road without looking over "
        "their shoulders.\n\nThat's another line in the Guard's book with your name on it.",
        zone=THISTLE))
    A(Q("wq_old_shatterhide", "Old Shatterhide", VIZZLE, 57, 58, "Furrier's",
        "There's a yeti in the Ice Thistle Caves called Old Shatterhide, and his hide is the stuff of legend. It's "
        "silver, it's thick as a mattress and it's tough enough to turn an axe. Every furrier in Kalimdor has heard of "
        "it, and none of them have ever seen one. I want that hide hanging over my counter, and I'll pay whoever brings "
        "me news that he's down. Go into the Ice Thistle Caves and bring Old Shatterhide down.",
        [boss("Old Shatterhide", THISTLE)],
        "He'll bring the roof down on you if he gets angry enough. Fight him away from the walls.",
        "Old Shatterhide, down at last. The skinners say the hide's even better than the stories.\n\nIt's going over "
        "my counter, and every furrier who comes through that door is going to weep with envy.",
        zone=THISTLE))
    A(Q("wq_yetis_on_the_east_road", "Yetis on the East Road", NETTLE, 57, 57, "Eastgate",
        "Since the yetis in the caves went quiet, the Ice Thistle Ravagers have come out of the hills instead. They're "
        "the young males, and they've got nothing to do but fight. Two of them chased a cart right up to my gate "
        "yesterday, and I had to throw a lamp at them to get them to turn round. That was my only lamp. Go out to the "
        "hills and send the ravagers back where they came from.",
        [k("Ice Thistle Ravager", 8, WE)],
        "They'll try to knock you down and sit on you. That's not a joke, so stay on your feet.",
        "No yetis at the gate, and the carts are running. I've ordered a new lamp.\n\nIf they come back, I'll "
        "know who to send for.",
        zone=WE))

    # ============================================================================== FROSTWHISPER GORGE
    A(Q("wq_the_whispering_wraiths", "The Whispering Wraiths", RYN, 57, 58, "Coldvigil",
        "The Watchers keep this gorge because it's the coldest place in Winterspring, and the cold keeps things still. "
        "The Frostwhisper Wraiths have stood in the ice here for thousands of years without moving or making a sound. "
        "Since the worlds came together, they've started whispering, and lately they've started walking. My orders "
        "are to keep them still, and I can't do it alone any more. Go down into Frostwhisper Gorge and put the "
        "walking wraiths back to sleep.",
        [k("Frostwhisper Wraith", 10, WE)],
        "Don't listen to what they say. Some of it will sound like it was meant for you, and none of it was.",
        "Quiet, at last. I'd forgotten how quiet the gorge is supposed to be.\n\nThey were whispering the same word, "
        "all of them. I've heard it before, from the south, from Darkwhisper.",
        zone=WE))
    A(Q("wq_the_word_from_the_south", "The Word from the South", RYN, 58, 58, "Watcher's",
        "The wraiths were whispering a word, and it's a word the Watchers know. It's the name of the seal at "
        "Darkwhisper Gorge, the one we've kept shut for longer than anyone's been alive. If the wraiths here can feel it "
        "weakening, then it's weaker than Warden Frostbrand thinks. Go into the deepest part of Frostwhisper Gorge, where "
        "the ice is oldest, and listen for it. Then take what you hear to the Warden in Everlook.",
        [explore(GORGE_DEEP, "Listen in the deepest part of Frostwhisper Gorge", WE)],
        "If the ice hums, you're close. If it stops humming, step back, because something's listening to you.",
        "You heard it in the old ice? Then Ryn's right, and I've been too slow.\n\nThe seal isn't weakening. It's "
        "breaking, and the cold that kept it shut is the only thing slowing it down. I'll need your help, and "
        "soon.",
        zone=WE, turn_in_npc_id=SHAELA, requires_quests=["wq_the_whispering_wraiths"]))

    # ============================================================================== THE WORKS' NEEDS IN THE EAST
    A(Q("wq_thorium_for_the_boilers", "Thorium for the Boilers", TAZZ, 56, 57, "Boilerman's",
        "Everything in this town runs on steam, and thorium bolts hold every boiler in it together. The cold "
        "gets into the metal and cracks it, and I'm replacing bolts faster than I can make them. The supply from "
        "Booty Bay comes up once a month, if the zeppelin doesn't freeze. There's thorium in the rocks all over "
        "Winterspring, if somebody's willing to dig it out of the snow. Bring me thorium ore and I'll keep this town "
        "from shaking itself apart.",
        [gather("ore_thorium", 8, "Thorium Ore mined in Winterspring")],
        "The best seams are in the hills east of town, where the rock's showing through the snow.",
        "That's a winter's worth of bolts, right there. My apprentices are going to hate you.\n\nThe number four "
        "boiler stopped shaking this morning. That's the one under the Mayor's office, so he'll be pleased too.",
        zone=WE))
    A(Q("wq_bottled_wisp_light", "Bottled Wisp Light", MIZZY, 56, 57, "Wispcatcher",
        "The Thicket Wisps in Owl Wing Thicket have been drinking the light out of owl eggs, and Maelis is furious "
        "about it. I'm furious too, because nobody told me wisps could do that. If they can drink light, they can hold "
        "it, and if they can hold it, I can bottle it. My grandmother made her fortune bottling lightning in Stranglethorn, "
        "and I'm going to make mine with this. Catch me the light out of the thicket wisps before Maelis gets rid of "
        "all of them.",
        [fetch("wsq_wisp_light", 6, "Bottled Wisp Light from Thicket Wisps in Owl Wing Thicket")],
        "Stopper the flask the moment the light's in. It'll try to get out the way it came in.",
        "Look at it drift. It knows I'm here, and it's trying to get closer.\n\nI'm going to try it in a lamp first. "
        "If the lamp doesn't explode, I'm going to be very rich.",
        zone=WE))
