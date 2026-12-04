"""
Winterspring South's quests (58-60): the Moraine, the Glacier Foot, the Mazthoril Slopes, the Frostsaber Run, the Hyjal
Border, the Darkwhisper Approach, and the two dungeons, Mazthoril and Darkwhisper Gorge, all given in Everlook. Part
of tools/winterspring_quests.py.
"""
from tools.winterspring_quests_common import (  # noqa: F401
    Q, k, boss, explore, fetch, deliver, gather, carry,
    WS, MAZ, MAZ_LAIR, DWG, RIFT,
    RUSK, ILANA, SHAELA, GABBY, WICKET, QUILL, NIXA, FIZZWICK, TAZZ, MIZZY, KRANK, ROSALIE, BUD, KARIN, ANAIS,
    TOMAS, VAEL, ISE, AERIS,
    MORAINE, MORAINE_W, FOOT, RUN, BORDER, BORDER_E, APPROACH)


def build(A):
    # ============================================================================== THE GLACIER FOOT
    A(Q("wq_meltwater", "Meltwater", TOMAS, 58, 59, "Porter's",
        "I carried packs for climbers out of Caraz for half my life, and I've never seen an icefall this loud. The "
        "glacier sheds water all day, and the water stands up and walks. The Meltwater Elementals come down off the "
        "foot of the ice and wash away anything in their path, and last night they washed away half our camp. Ximena "
        "says they're only water and they'll freeze again by winter, and she's usually right. This time I'd rather not "
        "wait, so please break up the meltwater elementals round the Glacier Foot.",
        [k("Meltwater Elemental", 8, WS)],
        "Don't fight them in the river. They're stronger in the water than out of it, and so is the current.",
        "The camp's dry this morning, and so are my boots. That's the first time in a week.\n\nIn the Cordillera "
        "Blanca the glaciers were shrinking every year. This one's doing the opposite, and nobody can tell me why.",
        zone=WS))
    A(Q("wq_old_meltmaw", "Old Meltmaw", TOMAS, 59, 59, "Icefall",
        "There's a yeti that lives under the icefall, and the climbers in our camp call him Old Meltmaw. He comes out "
        "when the ice breaks and carries off whatever he finds, and last week what he found was one of our packs with "
        "all the ropes in it. Ropes we can replace, but he came back for the porter who was carrying it, and the porter "
        "only just got away. At home we'd call this a bad mountain and go somewhere else. There's nowhere else to go, "
        "so please find Old Meltmaw at the Glacier Foot and end him.",
        [boss("Old Meltmaw", WS)],
        "He'll wait for the ice to fall and come out under the noise. Listen for the crack, then look for him.",
        "He's gone, and the porter's got his ropes back, more or less.\n\nXimena said you'd manage it. She's usually "
        "right, so I'm going to stop being surprised.",
        zone=WS, requires_quests=["wq_meltwater"]))
    A(Q("wq_a_letter_for_tomas", "A Letter for Tomas", QUILL, 58, 58, "Long-Travelled",
        "This letter's come further than any I've ever carried. It's addressed to Tomas Quispe, care of a climbers' "
        "lodge in a place called Caraz, and the stamp has a mountain on it that I don't recognise. There's a Tomas "
        "Quispe carrying packs at the Glacier Foot down south, and I've decided that's him. I'd like to think "
        "somebody would do the same for a letter of mine. Take it south to the Glacier Foot and hand it to him.",
        [deliver("wsq_letter_tomas", "Bring the letter to Tomas Quispe at the Glacier Foot")],
        "The road south runs through the West or the East, so pick whichever side you'd rather walk.",
        "This is from my daughter, from Lima. She's telling me the baby has my nose.\n\nThe baby would be three "
        "now, walking and talking. I'll keep this in my pack, under the ropes, where it'll stay dry.",
        zone=WS, turn_in_npc_id=TOMAS,
        grant_items=carry("wsq_letter_tomas", "A Letter for Tomas Quispe", "A long envelope with a mountain on the "
                          "stamp, addressed to a climbers' lodge in Caraz. The corners are soft from travel.")))
    A(Q("wq_essence_that_wont_freeze", "Essence That Won't Freeze", TAZZ, 58, 59, "Pipefitter's",
        "I've got a hangar full of shredders that won't start in the cold, because the water in their radiators "
        "freezes solid overnight. My apprentice says the Meltwater Elementals at the Glacier Foot are made of water that "
        "never freezes, however cold it gets. If that's true, it's the most valuable thing in Winterspring, and nobody's "
        "noticed. I've been an engineer for forty years, and I've never wanted something this badly. Bring me essence "
        "from the meltwater elementals down south.",
        [fetch("wsq_meltwater_essence", 6, "Meltwater Essence from Meltwater Elementals at the Glacier Foot")],
        "Bring it back in sealed flasks. If it gets out, it'll go looking for the river.",
        "It's true, every word of it. I left a flask out on the roof all night, and it's still sloshing.\n\nEvery shredder in the "
        "hangar is getting a dose. By next week we'll have the whole fleet moving.",
        zone=WS))
    A(Q("wq_yeti_ribs", "Yeti Ribs", FIZZWICK, 59, 59, "Hearthside",
        "The chimaera's sold out, the toad legs are sold out, and the Booty Bay crowd want something new. A climber at "
        "the Glacier Foot told me the Icefall Yetis down south are good eating, if you can get the meat off the bone. "
        "I've never cooked a yeti, and I've never heard of anyone who has, which means nobody else in Kalimdor is "
        "serving it. That's the kind of thing that makes an inn famous. Bring me ribs from the icefall yetis and "
        "I'll put Everlook on the map.",
        [fetch("wsq_yeti_ribs", 5, "Racks of Yeti Ribs from Icefall Yetis at the Glacier Foot")],
        "Bring the whole rack. I'm going to smoke them over spruce, and you can't smoke half a rib.",
        "These are enormous. I'll need a bigger smoker, and possibly a bigger inn.\n\nThe first rack goes on the "
        "spit tonight. If anybody asks what it is, I'm saying it's a family recipe.",
        zone=WS))

    # ============================================================================== THE MORAINE AND THE RUN
    A(Q("wq_gold_in_the_moraine", "Gold in the Moraine", BUD, 58, 58, "Goldpanner's",
        "A glacier grinds up everything it passes over and dumps it at its edge, and that heap is called a moraine. "
        "Any gold the glacier ground out of the mountains ends up in it. That's how the old-timers found the "
        "big strikes up the Klondike, and I've a feeling it's the same down south. My eyes aren't what they were, and "
        "I'd like someone young to look. Go down to the Moraine in the south and tell me what's in the gravel.",
        [explore(MORAINE, "Look at the gravel in the middle of the Moraine", WS)],
        "Look for the rusty-coloured gravel. That's where the iron is, and where there's iron, there's often gold.",
        "Rust-coloured gravel all through it, and bright flecks in the sun? That's a strike.\n\nThe trouble is the "
        "stones walk down there. I'll need to deal with that before I stake anything.",
        zone=WS))
    A(Q("wq_the_walking_stones", "The Walking Stones", BUD, 58, 58, "Prospector's",
        "The Moraine Stone Elementals down south have swallowed half the gold in the moraine. Every time one of them "
        "walks over a seam, the gold ends up inside it, and they wander off with it in their bellies. In Dawson we'd "
        "have called that theft, and we'd have hanged a man for less. You can't hang a rock, but you can break one. "
        "Go down to the Moraine and bring me the gold out of the stone elementals.",
        [fetch("wsq_gold_stone", 6, "Gold-Flecked Stones from Moraine Stone Elementals in the Moraine")],
        "Break them along the seams, where the colour shows. The rest of the rock's worthless.",
        "Look at that colour. That's the best I've seen since Bonanza Creek.\n\nI'll split it with you, fair and "
        "square. That's the sourdough way, and it's the only way I know.",
        zone=WS, requires_quests=["wq_gold_in_the_moraine"]))
    A(Q("wq_moraine_wolves", "Moraine Wolves", KARIN, 58, 58, "Harnessed",
        "I take my team south across the Moraine every week, to carry supplies to the camps at the Glacier Foot. Lately "
        "every Moraine Wolf on the snow wants to run alongside us, closer every time, and the dogs are getting jumpy. On the "
        "Quest we'd see wolves sometimes, but they never came near a team in harness. These ones come within a "
        "sled's length and they don't back off when I shout. Go south and thin out the moraine wolves before they "
        "work up the nerve to try.",
        [k("Moraine Wolf", 10, WS)],
        "They'll try to split you from the trail. Keep the open snow at your back and they'll lose interest.",
        "We ran the Moraine this morning, and not a single wolf. The dogs were singing at the end of it.\n\nThat's "
        "what huskies do when they're happy. I'd sing too, but I'd scare the wolves back.",
        zone=WS))
    A(Q("wq_the_southern_trail", "The Southern Trail", KARIN, 59, 59, "Trailbreaker's",
        "I want to run a mail trail from Everlook to the far camps in the south, a proper one, with marked stops and a "
        "team on it every week. The Yukon Quest is a thousand miles from Fairbanks to Whitehorse, and I ran it with "
        "worse dogs on worse snow than this. Before I put my dogs on a trail, though, I walk it myself, or I get somebody "
        "else to. My dogs trust me to know where the bad ice is, and I'd like to keep it that way. Go and check the snow on the west side of the Moraine and out on the Frostsaber Run.",
        [explore(MORAINE_W, "Check the snow on the west side of the Moraine", WS),
         explore(RUN, "Check the snow out on the Frostsaber Run", WS)],
        "Look for overflow, where the water comes up through the snow. It'll freeze a dog's feet in a minute.",
        "Hard-packed and no overflow? That's a trail, and it's a good one.\n\nI'll put the first team on it next "
        "week. Rosalie's asked me to keep an eye out for her caribou on the way.",
        zone=WS, requires_quests=["wq_moraine_wolves"]))
    A(Q("wq_the_southern_herd", "The Southern Herd", ROSALIE, 59, 59, "Caribou",
        "Some of the herd didn't stay in the east. Karin says she's seen caribou down on the Frostsaber Run in the "
        "south, a few dozen of them, and the Frostsaber Prowlers are hunting them in the open snow. My people never "
        "let a herd go hungry or hunted if they could help it, even a small one that's wandered off on its own. This "
        "is the last thing I'll ask of you for them. Go south to the Frostsaber Run and thin the prowlers that are "
        "following my caribou.",
        [k("Frostsaber Prowler", 8, WS)],
        "The prowlers hunt alone, but they hunt close together. When you see one, there's another within a stone's "
        "throw.",
        "The southern herd's grazing in the open again. Karin saw them this morning, every one of them.\n\nYou've "
        "done for my caribou what I couldn't. When I get home, if I ever do, I'll tell them about you.",
        zone=WS, requires_quests=["wq_where_the_herd_went"]))

    # ============================================================================== THE SOUTHERN SURVEY AND THE BORDER
    A(Q("wq_the_south_survey", "The South Survey", WICKET, 59, 59, "Wicket's",
        "The south is the last part of Winterspring I've got left to map, and it's the part I'm most afraid of. There "
        "are dragons in the caves, demons in the gorge and a wall of light at the border, and none of them are on any "
        "map I've drawn. My hands shake a bit, these days, when I'm drawing something I haven't seen. Every caravan that goes south is guessing, and guessing gets carters killed. Go and survey the "
        "west side of the Moraine, the Glacier Foot and the Frostsaber Run.",
        [explore(MORAINE_W, "Survey the west side of the Moraine", WS),
         explore(FOOT, "Survey the Glacier Foot", WS),
         explore(RUN, "Survey the Frostsaber Run", WS)],
        "Don't go near the gorge, and don't go near the border. I'll map them from what other people tell me.",
        "That's the whole of Winterspring, then, west to east and north to south. My first complete map in three "
        "years.\n\nI'm putting your name in the corner, where the surveyor goes. It's yours more than it's mine.",
        zone=WS, requires_quests=["wq_the_north_survey"]))
    A(Q("wq_growing_too_fast", "Growing Too Fast", AERIS, 59, 59, "Greenwarden",
        "Beyond that light is Hyjal, and Hyjal is closed to everyone, for now. The trees on this side of the border are "
        "growing faster than they should, a year's growth in a week, and their roots are pushing up through the snow. "
        "My order sent me here to watch the border and nothing more. Watching is all I've done for a season, and I need "
        "to know how far it's spread. Go and look at the trees where the light meets the snow, and further east along "
        "the border.",
        [explore(BORDER, "Look at the trees where the light meets the snow", WS),
         explore(BORDER_E, "Look at the trees further east along the Hyjal Border", WS)],
        "Don't touch the light, and don't step through it. Nobody who's tried has come back to say what's there.",
        "Spreading east, then, and faster than last month. The roots are reaching for something.\n\nI'll send word "
        "to Moonglade tonight. They won't like it, but they'll want to know.",
        zone=WS))
    A(Q("wq_the_border_sentries", "The Border Sentries", AERIS, 59, 60, "Sentinel's",
        "Every Hyjal Border Sentry is a guardian grown out of the border's trees, and they used to stand still and let "
        "anyone pass. Since the trees started growing, the sentries have started walking, and they attack anything that "
        "comes near the light, druids included. One of them broke my arm a week ago, and I'm still using the other one. "
        "Whatever is pushing at the border is pushing them too. Go along the Hyjal Border and stop the sentries before "
        "they walk any further from the light.",
        [k("Hyjal Border Sentry", 6, WS)],
        "They're made of wood and old magic. Fire works, but I'll be very unhappy if you burn down my forest.",
        "They've stopped walking, and the ones still standing are standing still again.\n\nThat buys us time. I "
        "don't know what it's buying it for, but time is all a warden can ask for.",
        zone=WS, requires_quests=["wq_growing_too_fast"]))
    A(Q("wq_seeds_from_the_border", "Seeds from the Border", MIZZY, 59, 60, "Borderseed",
        "The wisps at the Hyjal border are carrying seeds out of the light, and every seed they drop starts growing "
        "before it touches the ground. Aeris Greenwarden is worried sick about it, and I'm fascinated. A seed that grows "
        "that fast could feed a whole town through the winter, or it could eat the town, and I'd like to know which. "
        "My mother always said I'd poison myself one day finding out. Bring me seeds from the Hyjal Border Wisps.",
        [fetch("wsq_border_seed", 6, "Hyjal Border Seeds from Hyjal Border Wisps")],
        "Keep them in a tin, not a bag. They'll root through a bag in an hour.",
        "It's already split open, and it's growing toward the window. That's either very good or very bad.\n\nI'm "
        "keeping it in a jar on my bench where I can watch it. If it gets out, I'll scream.",
        zone=WS))
    A(Q("wq_golden_sansam", "Golden Sansam", ANAIS, 59, 59, "Feverward",
        "My clinic's running out of everything, and the thing it's running out of fastest is golden sansam. It's the "
        "only thing up here that brings down a fever, and since the Darkwhisper Approach opened up I've had a lot of "
        "fevers. At Whitehorse General I'd have ordered a case of something from the pharmacy and had it the next day. "
        "Here I've got a goblin with a mule. Gather golden sansam for me out in the snow.",
        [gather("herb_golden_sansam", 6, "Golden Sansam gathered in Winterspring")],
        "You'll find the best of it in the south, round the moraine. Bring the whole plant, roots and all.",
        "That'll last me a month, if nobody else gets burned by a demon.\n\nSomebody will, though. Somebody always does.",
        zone=WS))

    # ============================================================================== THE MAZTHORIL SLOPES
    A(Q("wq_the_dragons_guard_too_hard", "The Dragons Guard Too Hard", VAEL, 58, 59, "Frostquill",
        "Magister Coldspark sent me to watch Mazthoril, and I've been watching it for three weeks. The blue dragons "
        "don't usually guard their caves this hard, and they don't usually guard the slopes at all. The Mazthoril "
        "Whelps and the dragonspawn have pushed out as far as the river, and they attack anyone who comes within sight "
        "of the door. My orders are to watch, but I can't watch from inside a block of ice. Push back the whelps and "
        "the Mazthoril Dragonspawn on the slopes so I can see what they're guarding.",
        [k("Mazthoril Whelp", 8, WS), k("Mazthoril Dragonspawn", 6, WS)],
        "The whelps are small, but they breathe frost like their parents. Don't let them surround you.",
        "They've pulled back to the door, and they're watching it now instead of me.\n\nThat tells me more than "
        "anything else has. They're not guarding the slopes. They're guarding what's behind them.",
        zone=WS))
    A(Q("wq_azurescale", "Azurescale", VAEL, 59, 60, "Azure",
        "There's a drake on the Mazthoril Slopes called Azurescale, and she's the one who leads the others. Every time I "
        "get close enough to see the door, she comes down out of the sky and drives me off. I've sent three letters "
        "to Magister Coldspark asking for help, and she's sent back three letters telling me to keep watching. Now I've "
        "got you. Bring down Azurescale on the slopes, then take my report to the Magister yourself.",
        [boss("Azurescale", WS)],
        "She'll dive from very high up. When her shadow gets small and fast, move.",
        "Vael's report, and Azurescale down? That's two things I've been waiting a month for.\n\nVael's right that they're "
        "guarding something, and the cold is coming from the same place the guarding is. I've been circling this "
        "for too long, and it's time we went in.",
        zone=WS, turn_in_npc_id=ILANA, requires_quests=["wq_the_dragons_guard_too_hard"]))
    A(Q("wq_a_frozen_eggshell", "A Frozen Eggshell", "item:wsq_egg_shard", 59, 60, "Eggshell",
        "You took a curved shard of eggshell off a Mazthoril Dragonspawn. It's blue and thick as a shield, and it's "
        "frozen right through, colder than the snow around it. Dragon eggs don't hatch in ice, and no dragon "
        "would leave one there. Somebody kept this egg cold on purpose, for a long time. Magister Ilana Coldspark in "
        "Everlook has been asking about the dragons at Mazthoril.",
        [deliver("wsq_egg_shard", "Bring the frozen eggshell to Magister Ilana Coldspark in Everlook")],
        "It's colder than it should be, even here. Wrap it in something before it frosts your hands.",
        "Eggshell, and frozen from the inside out. That's not a broken egg. It's one that's being kept.\n\nThe "
        "flight is keeping eggs alive in the cold, under the mountain, and I'd stake my seat on it. That's why the "
        "cold is pouring out of Mazthoril.",
        zone=WS, turn_in_npc_id=ILANA))
    A(Q("wq_blue_drake_scales", "Blue Drake Scales", KRANK, 59, 59, "Drakescale",
        "A blue drake scale is the size of a dinner plate and so cold it frosts your gloves. The engineers in the Works "
        "want them for cooling plates in the boilers, and the armourers in Orgrimmar want them for shields. I want them "
        "for the money. The Mazthoril Drakes on the slopes down south shed them in the snow, but I'd rather you took "
        "them straight off the source. Bring me scales from the Mazthoril Drakes.",
        [fetch("wsq_drake_scale", 5, "Blue Drake Scales from Mazthoril Drakes on the Mazthoril Slopes")],
        "Wear thick gloves. I lost the skin off two fingers to one of these, and I'd like you to keep yours.",
        "Look at the shine. You can see your breath in it.\n\nThe engineers and the armourers are going to bid each "
        "other up, and I'm going to sit back and watch.",
        zone=WS))

    # ============================================================================== THE DARKWHISPER APPROACH
    A(Q("wq_the_light_from_the_south", "The Light from the South", GABBY, 59, 59, "Headline",
        "Hear ye, hear ye, there's a green light in the south! You can see it from the Glacier Foot at night, rising out "
        "of Darkwhisper Gorge, and every carter who comes back from the south has a different story about it. One says "
        "it's demons, one says it's dragons and one says it's the end of the world. My readers deserve the truth, and "
        "the truth sells better than any of those. Go down to the Darkwhisper Approach and see what's making the "
        "light.",
        [explore(APPROACH, "Look at the light rising over the Darkwhisper Approach", WS)],
        "Keep your distance. A story's no good to me if the person who saw it doesn't come back.",
        "Demons walking out of a crack in the ground, and the snow burned black round it. That's not a headline, "
        "that's a warning.\n\nI'm putting it on the front anyway, in red. People need to know, and they'll listen "
        "to me before they listen to the Mayor.",
        zone=WS))
    A(Q("wq_holding_the_mouth", "Holding the Mouth", ISE, 59, 60, "Nightfrost",
        "Darkwhisper Gorge was sealed long before your grandparents were born. The seal's breaking, and the demons are "
        "walking out through the cracks faster than I can send them back. The Darkwhisper Felguard come first, and the "
        "Darkwhisper Doomguard come after them, and every night there are more. I'm holding the mouth with whoever "
        "Everlook sends me, and lately that's been nobody. Clear the felguard and the doomguard off the Darkwhisper "
        "Approach so I can hold it a little longer.",
        [k("Darkwhisper Felguard", 6, WS), k("Darkwhisper Doomguard", 4, WS)],
        "The doomguard fly, and they'll come down on you from above. Keep one eye on the sky.",
        "That's a night's rest for my Watchers, maybe two. I'll take it.\n\nThere's one who leads them out, a big one "
        "with a piece of the gate in his hands. He's the reason the cracks are getting wider.",
        zone=WS))
    A(Q("wq_vathrax_the_gatebreaker", "Vathrax the Gatebreaker", ISE, 60, 60, "Gatebreaker",
        "Vathrax the Gatebreaker is the demon who leads the others out of the gorge. He carries a stone from the seal "
        "itself, and he's been using it to pry the cracks open wider every night. I've fought him twice, and I've lost "
        "twice, and the second time I lost two of my Watchers with me. If he isn't stopped, the Approach will fall, and "
        "after the Approach the Glacier Foot. Bring down Vathrax, then take word to Warden Frostbrand in Everlook "
        "that it's time.",
        [boss("Vathrax the Gatebreaker", WS)],
        "He's slow to swing and quick to hit. Get inside his reach and stay there.",
        "Vathrax is dead? Then Ise has held the mouth, and I've no more excuses to give her.\n\nThe seal is breaking "
        "from the inside, and nothing we do on the Approach will stop that. Somebody has to go into the gorge. I'll "
        "need you for that.",
        zone=WS, turn_in_npc_id=SHAELA, requires_quests=["wq_holding_the_mouth"]))
    A(Q("wq_a_broken_ward_stone", "A Broken Ward-Stone", "item:wsq_ward_stone", 60, 60, "Wardstone",
        "You took a chip of grey stone off a Darkwhisper Felguard. A Watcher's ward is cut into it, and the ward is "
        "still flickering, weakly, the way a candle does at the end. Somebody broke this off the seal at Darkwhisper "
        "Gorge and carried it out. The demons are taking the seal away with them, one piece at a time. Warden Shaela "
        "Frostbrand in Everlook would want to see it.",
        [deliver("wsq_ward_stone", "Bring the broken ward-stone to Warden Shaela Frostbrand in Everlook")],
        "Carry it carefully. The ward's still holding a little, and you don't want to be the one who breaks it.",
        "This is a piece of the first seal-stone. My grandmother's grandmother cut these wards.\n\nIf they're "
        "carrying pieces of it out, they're not just breaking the seal. They're taking it apart, and they mean "
        "for it never to close again.",
        zone=WS, turn_in_npc_id=SHAELA))
    A(Q("wq_imp_stolen_goods", "Imp-Stolen Goods", NIXA, 59, 60, "Stampmaster",
        "The Darkwhisper Imps have found the road north, and they've found the carts on it. They steal anything that's "
        "small and shiny and smuggle it back to the gorge, and some of what they steal is my customs stamps. A demon "
        "with a customs stamp can wave anything through my gate. I take that very personally, and so does the Mayor. Go "
        "down to the Darkwhisper Approach and take back what the imps have stolen.",
        [fetch("wsq_imp_goods", 6, "Bundles of Imp-Stolen Goods from Darkwhisper Imps")],
        "They'll try to run with it. Imps are fast, but they're greedy, and they won't drop what they're carrying.",
        "My stamps, all of them, and a pocket watch I'll be returning to a very relieved dwarf.\n\nThe gate's mine "
        "again. Nothing gets through it without my say, and that includes demons.",
        zone=WS))
    A(Q("wq_infernal_cinders", "Infernal Cinders", TAZZ, 59, 60, "Cinderforge",
        "Steam runs on coal, coal runs out, and I've found something better than coal. The Gorge Infernals walking out "
        "of Darkwhisper are made of fel-burnt stone that never stops burning. One cinder off an infernal would heat a "
        "boiler for a month. Warden Frostbrand says I'm mad, and Dr. Mercier says I'll poison the whole town. I say "
        "they're both right, and I'll be careful. Bring me cinders from the Gorge Infernals on the Darkwhisper Approach.",
        [fetch("wsq_infernal_cinder", 5, "Infernal Cinders from Gorge Infernals on the Darkwhisper Approach")],
        "Carry them in something iron. They'll burn through leather before you've made it halfway home.",
        "It's been glowing on my bench all morning, and it hasn't cooled a degree.\n\nI'm going to test it in the "
        "number six boiler, which is the one furthest from anybody's house. Just in case.",
        zone=WS))
    A(Q("wq_fel_ichor", "Fel Ichor", ANAIS, 60, 60, "Physician's",
        "The Watchers coming back from the Approach have burns I don't know how to treat. They're not fire burns and "
        "they're not frost burns. They're green round the edges, and they spread. I've seen a lot of strange things since "
        "the lights went out in Whitehorse, but I've never seen a wound that hates the thing it's in. If I can study "
        "what's doing it, I can stop it. Bring me ichor from the Darkwhisper Felguard on the Approach.",
        [fetch("wsq_fel_ichor", 5, "Flasks of Fel Ichor from Darkwhisper Felguard")],
        "Use glass, not metal, and stopper it tight. It'll eat through a cork in about an hour.",
        "It's acid, but it's also alive, the same way the rot was alive. Different, but the same idea.\n\nI can make "
        "something that stops it spreading, I think. It won't be pretty, and it'll hurt, but it'll work.",
        zone=WS))
    A(Q("wq_medicine_for_the_watchers", "Medicine for the Watchers", ANAIS, 60, 60, "Fieldmedic",
        "I've made a salve that stops the fel burns spreading. It stings like nothing you've ever felt, and it works, "
        "which is the only part that matters. Watcher Ise Nightfrost is holding the mouth of Darkwhisper Gorge with "
        "a handful of Watchers, and every one of them is burned. I'd take it to them myself, but I've got a clinic "
        "full of goblins and only two hands. Carry the salve down to Watcher Ise on the Darkwhisper Approach.",
        [deliver("wsq_fel_salve", "Bring Dr. Mercier's salve to Watcher Ise Nightfrost on the Darkwhisper Approach")],
        "Tell her to put it on thin, and to bite down on something first. She'll thank me later.",
        "From the human doctor in Everlook? Then she's kept her word, and I owe her more than I can say.\n\nThis "
        "will put three of my Watchers back on their feet by morning. That's three more swords at the mouth.",
        zone=WS, turn_in_npc_id=ISE, requires_quests=["wq_fel_ichor"],
        grant_items=carry("wsq_fel_salve", "Dr. Mercier's Salve", "A heavy tin of grey salve that smells of "
                          "sansam and something sharper. The label says, in very firm handwriting, APPLY THINLY.")))

    # ============================================================================== MAZTHORIL (the dungeon, given in Everlook)
    A(Q("wq_frostwarden_ylthas", "Frostwarden Ylthas", ILANA, 58, 59, "Coldspark",
        "The blue dragonflight has kept Mazthoril's caves for longer than Everlook has stood, and since the worlds came "
        "together the magic coming out of them has turned strange and much colder. Eske Halvard's readings prove the "
        "cold is spreading, and it'll reach the town by next winter. Frostwarden Ylthas holds the inner door, and his "
        "line has held it for generations without letting anyone past. My teachers in Silvermoon would tell me to "
        "negotiate, and I tried that, and he froze my courier solid. Go into Mazthoril and get past Ylthas.",
        [boss("Frostwarden Ylthas", MAZ)],
        "He'll write runes into the floor as he fights. Watch where you stand, and never stand on one twice.",
        "Ylthas has fallen, and the inner door of Mazthoril is open for the first time in living memory.\n\nI'd "
        "hoped it wouldn't come to that. There's a study at the top of the halls, full of books on cold. Whoever "
        "keeps it knows exactly what the flight is doing.",
        zone=MAZ, requires_quests=["wq_the_glacier_that_grows"]))
    A(Q("wq_arcanist_neltheria", "Arcanist Neltheria", ILANA, 59, 59, "Arcanist's",
        "Arcanist Neltheria keeps the study at the top of Mazthoril's halls, and she wears the shape of a high elf mage. "
        "She came to Silvermoon once, years ago, and lectured on the preservation of living things in extreme cold. I "
        "sat in the front row and took notes, and I never suspected she wasn't one of us. Everything the flight is "
        "doing down there, she's the mind behind it. Go up to her study in Mazthoril and stop her.",
        [boss("Arcanist Neltheria", MAZ)],
        "She'll fight as a mage until she starts losing. When the sleeves come back, the claws come out.",
        "So it was Neltheria all along. I've still got my notes from her lecture, and I'll be reading them very "
        "differently tonight.\n\nHer "
        "books are about keeping eggs alive in ice, and the deep lair is where she was keeping them. There's an old "
        "drake on the flight's hoard down there, and he guards the way.",
        zone=MAZ, requires_quests=["wq_frostwarden_ylthas"]))
    A(Q("wq_hoardkeeper_rimescale", "Hoardkeeper Rimescale", ILANA, 59, 60, "Hoardkeeper's",
        "Below Mazthoril's halls is the Deep Lair, and Hoardkeeper Rimescale lies between you and it. He's an old drake, "
        "scarred and half blind, coiled on the flight's frozen hoard. He's guarded it so long he can't remember what "
        "half of it's for, and he'll bury anyone who touches a coin. My order would ask me to bring back the hoard for "
        "study, and I'm asking you to leave it where it is. Go down into the Deep Lair and get past Rimescale.",
        [boss("Hoardkeeper Rimescale", MAZ_LAIR)],
        "Don't touch the gold. I mean it, because he'll know, and he'll bury you under it.",
        "Rimescale's gone, and the way to the deepest cavern is open.\n\nShe's down there, Azurmaw, the eldest of "
        "them. Every bit of cold coming out of the mountain is hers, and she's pouring it into the eggs.",
        zone=MAZ_LAIR, requires_quests=["wq_arcanist_neltheria"]))
    A(Q("wq_azurmaw_eldest_of_mazthoril", "Azurmaw, Eldest of Mazthoril", ILANA, 60, 60, "Eldest's",
        "Azurmaw is the eldest of the blues at Mazthoril, and she lies curled round a clutch of eggs that came through "
        "when the worlds came together, sealed in ice. Every bit of cold pouring out of the mountain is hers, poured into "
        "those eggs to keep them alive. If she keeps pouring, the glacier will reach Everlook in two winters and bury "
        "it. Half the town thinks she's a mother protecting her young, and they're not wrong. Go down to the deepest "
        "cavern of Mazthoril and stop Azurmaw before the cold reaches us.",
        [boss("Azurmaw, Eldest of Mazthoril", MAZ_LAIR)],
        "She'll fight hardest when you're close to the eggs. Don't fight her beside them if you can help it.",
        "Azurmaw is dead. I felt the cold break this morning, all at once, like a fever.\n\nThe eggs are still down "
        "there, sealed in their ice. Without her, they'll stay that way until somebody decides what's right, and "
        "that isn't a decision I'm going to make tonight.",
        zone=MAZ_LAIR, requires_quests=["wq_hoardkeeper_rimescale"]))
    A(Q("wq_the_shardmother", "The Shardmother", KRANK, 59, 59, "Shardmother's",
        "The engineers tell me there's a guardian in Mazthoril's Crystal Gallery made out of the mountain itself, blue "
        "crystal all the way through. They call her the Shardmother, and when you break her she shatters into shards and "
        "pulls herself back together. A single shard of living crystal would make me the richest goblin in Winterspring. "
        "I've already got a buyer, and he's already paid me, so this is more urgent than it sounds. Go into Mazthoril and "
        "break the Shardmother for good.",
        [boss("The Shardmother", MAZ)],
        "Hit her hard and all at once. If you give her a breath between blows, she'll mend whatever you broke.",
        "She's broken, and the shards stayed broken. The engineers have been arguing over them since breakfast.\n\n"
        "My buyer's going to be very happy. So am I, which is rare enough to mention.",
        zone=MAZ))

    # ============================================================================== DARKWHISPER GORGE (given in Everlook)
    A(Q("wq_gatewarden_zhaarok", "Gatewarden Zhaarok", SHAELA, 60, 60, "Frostbrand",
        "The Watchers kept Darkwhisper Gorge sealed for a very long time, and since the worlds came together something "
        "down there has been pushing at the seal and winning. The first demon through was a felguard called Gatewarden "
        "Zhaarok, and he broke the first seal-stone with his hands. He carries the biggest piece of it strapped to his "
        "arm as a shield, and our own wards flicker on it while he fights. I can't bear to see them used that way. Go "
        "into Darkwhisper Gorge and take the seal-stone back from Zhaarok.",
        [boss("Gatewarden Zhaarok", DWG)],
        "Get round behind him if you can. A felguard that size can't turn quickly with that much rock on his arm.",
        "Zhaarok's dead, and the stone's ours again, what's left of it.\n\nThe gorge goes deeper, though. There's "
        "something down there that speaks in other people's voices, and it's turned two of my Watchers against each "
        "other already.",
        zone=DWG, requires_quests=["wq_the_word_from_the_south"]))
    A(Q("wq_the_whisperer", "The Whisperer", SHAELA, 60, 60, "Whisperer's",
        "The Whisperer gives the gorge its name. Nobody who's met it agrees on what its voice sounds like, because it "
        "speaks to each of them in somebody else's. It spoke to me in my mother's voice, and I nearly walked into the "
        "pit to answer her. It doesn't fight you so much as turn your friends against you, one doubt at a time. Go into "
        "Darkwhisper Gorge and silence the Whisperer.",
        [boss("The Whisperer", DWG)],
        "Whatever it says to you, it's lying. Even if it says something you've always wanted to hear.",
        "Silent, at last. I can't remember the last time the gorge was quiet.\n\nThe Rift's below it, where the seal "
        "itself was kept. There's a Watcher down there, or there was. We sent her in to hold the seal from the "
        "inside ten thousand years ago, and none of us thought she'd still be alive.",
        zone=DWG, requires_quests=["wq_gatewarden_zhaarok"]))
    A(Q("wq_the_bound_watcher", "The Bound Watcher", SHAELA, 60, 60, "Seal-Keeper's",
        "Her name is in the oldest roll we Watchers keep, at the very top, in ink so faded you can barely read it. She "
        "was sent into the Rift to hold the seal from the inside for as long as it took. It took ten thousand years, "
        "and when the seal broke, its chains fused into her arms. She isn't evil, but she's bound to the thing she "
        "spent her life keeping shut, and she can't stop fighting for it. Go down into the Rift and set the Bound "
        "Watcher free.",
        [boss("The Bound Watcher", RIFT)],
        "She'll ask you to finish it, even while she's fighting you. Listen to that part.",
        "She's free at last. Her name goes back in the roll tonight with a line under it, which is how we mark a Watcher "
        "whose watch is over.\n\nThere's one more. The doom lord who broke the seal is standing at the Rift, and "
        "he's waiting for the rest of his kind.",
        zone=RIFT, requires_quests=["wq_the_whisperer"]))
    A(Q("wq_lord_ixarath", "Lord Ixarath, Breaker of Seals", SHAELA, 60, 60, "Sealbreaker's",
        "Lord Ixarath is the doom lord who broke the seal, and he's the last thing standing between Winterspring and the "
        "Rift. He wears the broken seal-chains round his wrists like trophies, and behind him the Rift is open. More of "
        "his kind are waiting on the other side for him to make it wider. My Watchers can hold the mouth, but nobody "
        "can hold it forever, and we've already held it for longer than we should've had to. Go to the bottom of the "
        "Rift and end Lord Ixarath.",
        [boss("Lord Ixarath, Breaker of Seals", RIFT)],
        "Don't look into the Rift behind him. Whatever's on the other side, it's looking back.",
        "Ixarath is dead, and the Rift is narrowing. It won't close on its own, but it won't open any further either.\n\n"
        "The Watchers will hold it from here. That's what we're for, and for the first time in a long time, it feels "
        "like we can.",
        zone=RIFT, requires_quests=["wq_the_bound_watcher"]))
    A(Q("wq_grothak_the_pit_fed", "Grothak the Pit-Fed", RUSK, 60, 60, "Pitwatch",
        "Warden Frostbrand's handling Darkwhisper Gorge, and she'd tell me to keep my nose out of it. There's a demon "
        "on the rim of the fel pit in there called Grothak the Pit-Fed, four arms and a mouth, and the felhounds that "
        "feed off his scraps have been coming north as far as the Glacier Foot. Two of my patrols ran into them last "
        "week. That makes it the Guard's business, whatever the Warden says. Go into Darkwhisper Gorge and stop "
        "Grothak feeding.",
        [boss("Grothak the Pit-Fed", DWG)],
        "Stay away from the edge of the pit. If he gets those arms round you, he'll throw you in.",
        "Grothak's gone, and the felhounds are scattering without him. My patrols came back whole last night.\n\n"
        "I didn't tell the Warden. She'll find out, and she'll be cross, and she'll be right.",
        zone=DWG))
