# -*- coding: utf-8 -*-
"""Sheet 9: eight companions for the Wetlands, the Badlands, the Searing Gorge and the Burning Steppes
(claude/recruit_art_prompts_sheet9.md, 9 Dec 2026).

Kyle: "Lets clear recruits first for wetlands, badlands, stepps, and gorge... maybe about 8 recruits in total? lets have
5 white guys, 2 latinos, and 1 middle eastern", and "feel free to remove the ban on class specs. We can have resto and
feral druid." A mature intake, late thirties to about fifty. Two to a region, at the region's levels.

The recruit-overhaul voice: whole sentences said out loud, contractions, no clipped fragments, no "it's not X, it's Y",
no dashes. ASCII names (Cardenas, Belanger, Hallgrimsson) so the group-line guard reads them. Every one of them carries
what the Integration cost him, and the outcomes vary: Beau, Gilberto, Einar and Saif end well, Wyatt and Mathieu end
sad, and Ulises and Jack never get the answer.
"""

TRAITS = {
    "beau_druid": "Big, easy and generous, the first to laugh and the last to say what's wrong. He jokes about "
                  "everything except the one thing, and he drinks a little more than he lets on.",
    "ulises_druid": "Bright, curious and talkative, happier in this world than he's ever been, and guilty about that "
                    "in a way he can't explain. He names every plant out loud and teaches whether you asked or not.",
    "wyatt_ranger": "Easygoing, funny and restless, the kind of man who's halfway up something before you've finished "
                    "arguing about it. He's never once talked about the day he came through without changing the "
                    "subject.",
    "gilberto_paladin": "Dignified, patient and courteous in the old way, with a dry humour that sneaks up on you. He "
                        "builds things to last a hundred years, and he expects the same of people.",
    "mathieu_primalist": "Quiet, steady and stubborn, a man who says one sentence where another would say ten. He "
                         "counts heads without meaning to, and he doesn't forgive himself easily.",
    "einar_tinker": "Cheerful, practical and frank, with a joke for every disaster and a valve for every problem. He "
                    "misses his kids every hour and has decided that being miserable won't help them.",
    "jack_warrior": "Laconic, dry and easy company, the best man in a crisis and the worst at staying anywhere. He "
                    "doesn't talk about himself, and he's very good at getting you to talk about yourself instead.",
    "saif_hunter": "Composed, courteous and proud, with a very good eye and a very long memory. He's warmer than his "
                   "manners suggest, and he'll wait a year for somebody's respect rather than ask for it.",
}

BATCH = {
    # =================================================================================================================
    # BEAU THIBODEAUX (Druid, Feral, tank, 35). Wetlands South, the bayou by the Arceneaux landing.
    # =================================================================================================================
    "beau_druid": {
        "greeting": "Well, come on up out of the water before something bites you. I'm Beau, and if you're hungry "
                    "there's a pot on, and if you're not, you're lying.",
        "backstory": "Beau ran a shrimp boat out of Houma for twenty years, the Miss Renee, named for his wife. Renee and "
                     "their daughter Claire were up in Baton Rouge that weekend looking at the university, and he'd "
                     "stayed home for the opening of the season. The light came while he was out on the bay, and the "
                     "bayou came through with him into the Wetlands. He lives out on the water past the Arceneaux "
                     "landing now, and he cooks for anybody who passes. Some nights he turns into a bear, which he says "
                     "is the second strangest thing that's happened to him this decade.",
        "before": "He grew up on the water in Terrebonne Parish, the son and grandson of shrimpers, and he never wanted "
                  "to do anything else. He met Renee at a fais do-do when he was nineteen and married her a year later, "
                  "and Claire came along when he was twenty-nine and changed everything about him.\n\n"
                  "He coached her softball team for six years without knowing a single rule, and they won the parish "
                  "twice anyway.",
        "adjustment": "The first winter he waited at the landing every day for a boat that was never going to come up "
                      "the channel. Odile Arceneaux finally sat him down and told him to stop staring at the water and "
                      "start pulling his weight, and he's been grateful to her ever since.\n\n"
                      "The bear came the night a crocolisk took a boy off a skiff. Beau went in after him without "
                      "thinking, and he came up out of the water on four legs with the boy in his jaws, unhurt. Nobody "
                      "at the landing has ever made a fuss about it, which he appreciates.",
        "now": "He keeps a camp on stilts past the landing, runs a few lines, and cooks a gumbo that the Arceneaux "
               "children would walk through fire for. He's the one they send when something big comes out of the "
               "water.\n\n"
               "He keeps a chartreuse fishing spoon on a ring at his belt that Claire painted when she was eleven. He's "
               "never once fished with it, because he'd never risk losing it.",
        "forward": "He wants to find Renee and Claire, and he's very careful never to say so out loud, because saying "
                   "it makes it hurt.\n\n"
                   "Failing that, he wants to keep the Arceneaux children fed and keep everything with teeth on the "
                   "other side of the channel.",
        "look": "Cajun man from Louisiana, 46, tall with broad shoulders, thick dark-brown hair pushed back and "
                "silvering at the temples, a short dark beard grey at the chin, sun-browned skin, warm brown eyes. "
                "Druid leathers in bayou greens and browns under a bearskin mantle, claw-tipped gauntlets, Spanish "
                "moss caught in the fur, a chartreuse fishing lure hanging at his belt.",
    },
    # =================================================================================================================
    # ULISES CARDENAS (Druid, Restoration, healer, 31). Menethil Harbor, the drowned shore by the herbalist.
    # =================================================================================================================
    "ulises_druid": {
        "greeting": "Careful where you step, please, those little sticks in the mud are my mangroves, and they're the "
                    "only thing holding this shore together. My name's Ulises, and do you want to see something "
                    "wonderful?",
        "backstory": "Ulises studied mangroves for fifteen years at the institute in Xalapa, and he spent most of them "
                     "knee deep in the lagoon at La Mancha counting crabs. He was out on the lagoon when the light came, "
                     "with a shirt pocket full of seed pods, and he waded ashore at Menethil while the harbour was still "
                     "sinking. He planted the pods in the drowned row because he didn't know what else to do, and they "
                     "grew, and then the land started listening to him. His mother had stopped knowing who he was "
                     "before any of this happened, and he still doesn't know where she is.",
        "before": "He was the first in his family to go to university, and his mother told everyone in her street "
                  "about it for twenty years. He did his doctorate on red mangroves, and he could talk for an hour about "
                  "the way their roots hold a coastline together if you let him.\n\n"
                  "For the last two years before the Integration he drove up to Xalapa every Sunday to sit with his "
                  "mother, who called him by her brother's name and was always pleased to see him. Emilio, his "
                  "partner of six years, a schoolteacher with a terrible singing voice, came with him every time and "
                  "made her laugh.",
        "adjustment": "The harbour was going under when he arrived, and nobody had time for a wet Mexican with a pocket "
                      "full of seeds. He planted them anyway in the mud of the drowned row, and three weeks later they "
                      "were knee high, which isn't possible.\n\n"
                      "The healing came the same way, slowly and then all at once. He laid his hands on a dockhand with "
                      "a crushed leg because nobody else was coming, and the leg remembered how to be a leg.",
        "now": "He works the drowned shore beside the herbalist, Wenna Thorne, planting mangroves along the edge of the "
               "harbour, and he heals whoever comes to the door. He's never been happier in his work, and he feels "
               "guilty about it every single day.\n\n"
               "He keeps a field notebook in a waterproof pouch and a hand lens on a cord, and he's filled four "
               "notebooks since he arrived, all with plants nobody on Earth has ever drawn.",
        "forward": "He wants to plant a living wall of mangroves around the whole harbour so it stops drowning, and he "
                   "thinks he can do it in ten years.\n\n"
                   "He also wants to know what happened to his mother, and to Emilio, who was at home in Xalapa that "
                   "morning. He's made a kind of peace with the idea that he may never find out.",
        "look": "Mexican man from Veracruz, 41, lean and fit, black wavy hair threaded with grey, salt-and-pepper "
                "stubble, warm brown skin, dark eyes, a warm open face. Deep green druid robes with roots and leaves "
                "woven through the shoulders, a twisted mangrove-wood staff with a soft green light, a field notebook "
                "in a waterproof pouch and a hand lens on a cord.",
    },
    # =================================================================================================================
    # WYATT SORENSEN (Ranger, Farstrider, ranged, 38). Badlands North, the slot canyons.
    # =================================================================================================================
    "wyatt_ranger": {
        "greeting": "Hey there, stranger, if you're looking for the easy way through these canyons, there isn't one, "
                    "but I know the fun way. I'm Wyatt, and I promise the fun way is only a little bit dangerous.",
        "backstory": "Wyatt guided climbers out of Moab for fourteen years, up the towers and fins of the desert, and "
                     "he was good enough at it that people flew in from Europe to rope up with him. He was halfway up "
                     "Castleton Tower with his best friend Dev Kessler on belay when the sky changed. When he looked "
                     "down, the ledge Dev had been standing on was gone, and the rope below him was cut clean. He came "
                     "down somewhere else entirely, and he hasn't stopped climbing since.",
        "before": "He grew up in Salt Lake and ran away to Moab at nineteen to live in a van and climb, which his "
                  "parents forgave him for eventually. He met Dev on his second day there, and they climbed together for "
                  "twenty years.\n\n"
                  "He was married once, briefly, to a woman who said he loved rock more than her, and the man he was "
                  "with after her said the same thing. He's still not sure either of them was wrong.",
        "adjustment": "He spent the first month walking the foot of every spire in the Badlands, calling Dev's name. "
                      "The orcs in Kargath thought he'd lost his mind, and for a while he thought so too.\n\n"
                      "Then he started climbing again because it was the only thing that made his head go quiet, and the "
                      "Horde scouts noticed that he could get to places nobody else could. They gave him a bow, and it "
                      "turned out he was a natural.",
        "now": "He scouts the slot canyons of the Badlands North for Kargath, and he climbs everything in them because "
               "it's there. The geologists from Moab hire him to get them to rock they can't reach.\n\n"
               "He still carries his chalk bag and a single locking carabiner on the back of his belt, the one that was "
               "clipped to the rope the day it was cut.",
        "forward": "He wants to know what happened to Dev, and he's afraid of the answer, which is why he hasn't "
                   "looked very hard.\n\n"
                   "He also wants to put up a new route on every spire in the Badlands, and name the best one after his "
                   "friend.",
        "look": "American man from Utah, 39, tall, lean and wiry like a climber, sun-bleached sandy hair going grey at "
                "the sides, a short sandy beard grey at the chin, tanned skin, bright blue eyes. Ranger leathers in "
                "desert tan and rust red under a hooded short cloak, a long recurve bow, red dust on his boots, a "
                "chalk bag and a steel carabiner at his belt.",
    },
    # =================================================================================================================
    # GILBERTO BACA (Paladin, Retribution, melee, 44). Badlands South, his family's chapel among the hoodoos.
    # =================================================================================================================
    "gilberto_paladin": {
        "greeting": "Buenas tardes, friend, you're welcome to rest in the shade of the chapel, and you're welcome to carry an "
                    "adobe brick on your way out, if you've got the arms for it. I'm Gilberto Baca.",
        "backstory": "Gilberto's family has lived in Chimayo, in northern New Mexico, for nine generations. He laid "
                     "adobe for a living and carved santos in the evenings the way his grandfather taught him. When the "
                     "light came, the high desert came through into the Badlands, and so did the little chapel his "
                     "great-great-grandfather built on the family land, with its roof gone. He's been rebuilding it "
                     "ever since, brick by brick, with whoever will help, and the Light came to him while he was "
                     "defending it.",
        "before": "He married Yolanda when he was twenty-two, and they raised a son and a daughter in the house his "
                  "grandfather built. She died in the winter of the sickness, three years before the Integration, and "
                  "he carved a santo for every month of the first year after.\n\n"
                  "His children had moved to Albuquerque for work. He used to complain that they never visited, and "
                  "now he'd give anything to complain about it again.",
        "adjustment": "He woke up on his own land with the chapel standing and everything around it wrong. The hoodoos "
                      "were taller than any he'd seen, and the sky was a different colour, and the first ogres came "
                      "over the ridge on the third day.\n\n"
                      "He stood in the chapel door with a mason's hammer because there was nowhere else to stand. "
                      "Something answered him there, warm and gold and very patient, and the ogres went back over the "
                      "ridge and haven't come again.",
        "now": "He's raising the chapel's walls again in adobe, with Earthborn from the canyons and a few orcs from "
               "Kargath who like the work. He says the roof will go on when the vigas are cut, and not a day before.\n\n"
               "He keeps a little carved Guadalupe in a pouch at his belt, painted by his grandfather in 1961. He says "
               "it's the only thing in the world he'd run back into a burning building for.",
        "forward": "He wants the roof on the chapel and a Mass said under it, with everybody who helped standing "
                   "inside.\n\n"
                   "He wants his children to walk in one day and find it the way it was, and he's not sure whether "
                   "that's a hope or a prayer.",
        "look": "Hispano man from northern New Mexico, 49, trim and broad-shouldered, short black hair gone silver at "
                "the temples, a neat salt-and-pepper moustache and short beard, brown skin, dark eyes. Retribution "
                "paladin plate in worn silver and adobe-red with a sun on the chest, a two-handed sword with a faint "
                "golden glow, a carved Guadalupe in a pouch at his belt and a mason's trowel.",
    },
    # =================================================================================================================
    # MATHIEU BELANGER (Primalist, Mountain King, tank, 47). Thorium Point, the freed people's yard.
    # =================================================================================================================
    "mathieu_primalist": {
        "greeting": "You're new here, so stand on the stone and not the crust, because the crust lies. My name's "
                    "Mathieu.",
        "backstory": "Mathieu mined nickel at Creighton in Sudbury for twenty years, two kilometres underground, on a "
                     "crew of six. They were at the face when the light came, and when the dust settled they were in "
                     "the slave pits of the Searing Gorge, with Dark Iron overseers standing over them. They worked "
                     "the pits for a year and a half before the Thorium Brotherhood broke in. Mathieu walked out. Most "
                     "of his crew didn't, and he still counts them every morning in his head.",
        "before": "He was born in Sudbury, the son of a miner, and went underground at nineteen because his father "
                  "said it was honest and it paid. He married Chantal, who ran a hair salon on Elm Street, and they "
                  "had two boys who play hockey and never once wanted to go down a mine.\n\n"
                  "He was the crew lead for eight years. His partner at the face was Rejean Lacroix, who'd been beside "
                  "him for fifteen of them and talked enough for both.",
        "adjustment": "In the pits he told his crew to keep their heads down and wait, because that's what you do "
                      "underground when something goes wrong. He's been asking himself ever since whether that was "
                      "right.\n\n"
                      "The rock started answering him in there, quietly, the way it never had in Sudbury. By the time "
                      "the Brotherhood came he could hold up a tunnel with his hands, and he did, long enough for forty "
                      "people to get out under it.",
        "now": "He lives at Thorium Point with the freed people in the yard behind the quartermaster's, and he goes "
               "back into the Gorge with the Brotherhood whenever they ask. He stands in front, because somebody has "
               "to, and the rock listens to him.\n\n"
               "He still wears his brass check tag, number 742, on a cord at his collar. Underground, the tag on the "
               "board is how they know you came up.",
        "forward": "He wants to know what happened to the rest of his crew, every one of them, and Rejean most of "
                   "all.\n\n"
                   "After that he wants to go home to Chantal and the boys, if there's a home left, and if there isn't, "
                   "he wants to build one where nobody ever has to go underground again.",
        "look": "French-Canadian man from Sudbury, 44, athletic and strong, cropped dark-brown hair greying at the "
                "sides, a short dark beard with grey, fair skin with grey rock dust in the creases, grey-blue eyes. "
                "Primalist plate in dark iron and slate studded with raw stone, a one-handed axe in each hand, a brass "
                "miner's check tag numbered 742 at his collar.",
    },
    # =================================================================================================================
    # EINAR HALLGRIMSSON (Tinker, Invention, healer, 50). The Cauldron, with the forward vent team.
    # =================================================================================================================
    "einar_tinker": {
        "greeting": "Hello there, and mind the crust, it's thinner than it looks, which is true of most things in this "
                    "valley. I'm Einar, and I fix whatever's leaking, people included.",
        "backstory": "Einar was a geothermal engineer at the Svartsengi plant on the Reykjanes peninsula, and he grew up "
                     "in Grindavik before the eruptions emptied it. He was in the control room when the light came, and "
                     "he walked out of the plant into the Searing Gorge with a wrench in one hand and a pressure gauge "
                     "in the other. Dr. Hallsdottir's people took him in at once, because an engineer who knows heat is "
                     "worth his weight in thorium here. His children were in Copenhagen with their mother, and he "
                     "hasn't heard a thing.",
        "before": "He grew up in a fishing town that sat on top of a volcano, which he says explains his sense of "
                  "humour. He trained in Reykjavik and spent fifteen years making the ground pay everybody's heating "
                  "bill.\n\n"
                  "He and Solveig divorced kindly when the children were small, and she moved them to Copenhagen for "
                  "her work. He flew out every month to see Katrin and Oli, and he'd booked the next flight the week "
                  "it happened.",
        "adjustment": "He spent the first week being useful, because that was easier than thinking. By the second week "
                      "he'd built a pressure valve for the Brotherhood's bath house out of a dwarf's helmet and a "
                      "length of pipe, and they've treated him like a prophet ever since.\n\n"
                      "The healing came out of the machines. He built a little pump to keep a burned crewman's wounds "
                      "clean, and it worked far better than it should have, and he decided not to ask why.",
        "now": "He works the Cauldron with Helga Sveinsdottir's forward vent team, capping the angry vents before they "
               "blow and patching up whoever gets caught when they do. He's cheerful about it, mostly.\n\n"
               "He wears a pressure gauge strapped to his chest like a badge. It reads the air, and it's saved the "
               "team twice, and it's also the last thing he took off the wall at Svartsengi.",
        "forward": "He wants to know Katrin and Oli are safe. He's decided, very deliberately, to believe they are "
                   "until somebody tells him otherwise.\n\n"
                   "In the meantime he wants to put the Cauldron's heat to work, piping it up to Thorium Point so "
                   "nobody there spends another winter cold.",
        "look": "Icelandic man from the Reykjanes peninsula, 42, fit, short light-blond hair fading to silver at the "
                "temples, a short reddish-blond beard with some grey, fair skin, pale blue eyes. Tinker mail and a "
                "leather harness in soot-grey and brass, a pack of pipes and valves venting steam, a wrench-headed staff "
                "with a green gauge, a pressure gauge strapped to his chest.",
    },
    # =================================================================================================================
    # JACK RIORDAN (Warrior, Fury, melee, 53). Flame Crest, the Herders' Yard.
    # =================================================================================================================
    "jack_warrior": {
        "greeting": "G'day to you, mate, and if you're after the Herd-Master, he's counting horses again, so give him a minute. I'm "
                    "Jack, and I'm only here till something more interesting turns up.",
        "backstory": "Jack drove cattle across the Kimberley for thirty years, from station to station and road to "
                     "road, and he never stayed in one place long enough to call it home. He was walking twelve "
                     "hundred head down the Gibb River Road when the light came, and he came through onto the Burning "
                     "Steppes on his stock horse, Banjo, with a whip in his hand and not a single cow. The Nine Banners "
                     "took him in because he could ride, and the orcs at Flame Crest took him in because he could "
                     "fight. Banjo died in the second winter, and Jack hasn't ridden the same since.",
        "before": "He grew up on a cattle station out of Fitzroy Crossing, the third of four boys, and left school at "
                  "fourteen to ride. He married once, a nurse in Broome called Kate, and it lasted three years because "
                  "he was never home.\n\n"
                  "He's been to every pub between Broome and Kununurra, and he says the beer was terrible in all of "
                  "them and he'd give a year of his life to drink one now.",
        "adjustment": "The Steppes felt like home straight away, all that open country and the fire on the horizon, "
                      "and that unsettled him more than anything else could have. He'd never felt at home anywhere.\n\n"
                      "He fought his first black dragonkin with a stockwhip and a borrowed sword because it was going "
                      "for the Banners' horses. The orcs gave him two swords after that, and told him to stop using the "
                      "whip in front of their wolves.",
        "now": "He works the Herders' Yard at Flame Crest with the Herd-Master and the Banners' remounts, and he goes "
               "out with the Horde whenever there's something worth fighting. He sleeps in a different place every "
               "week.\n\n"
               "He carries Banjo's old stockwhip coiled on his hip, the one he cracked over twelve hundred head of "
               "cattle, and he hasn't cracked it since the horse died.",
        "forward": "He doesn't know what he wants, and he says that's never bothered him before. It bothers him a bit "
                   "now.\n\n"
                   "If he's honest, he'd like a horse he trusts the way he trusted Banjo, and a reason to stay "
                   "somewhere longer than a season.",
        "look": "Australian man from the Kimberley, 47, tall and rangy, greying sandy-brown hair under a wide-brimmed "
                "bush hat, grey stubble, deeply sun-browned skin, green eyes. Warrior plate in red-dust browns and dull "
                "steel over a long stockman's oilskin coat, a sword in each hand, a coiled leather stockwhip at his "
                "hip.",
    },
    # =================================================================================================================
    # SAIF AL KETBI (Hunter, Beast Mastery, ranged, 56). The West Steppes, at the Nine Banners' camp.
    # =================================================================================================================
    "saif_hunter": {
        "greeting": "As-salaam alaikum, and please, stand to my right, she doesn't like strangers on her left. I'm Saif, "
                    "and this is Najma, and she's already decided whether she likes you.",
        "backstory": "Saif flew falcons in Al Ain, as his father and grandfather did, and he trained them for the "
                     "desert hunts and the winter races. He was out at a camp in the sands with his young saker, Najma, "
                     "when the light came, and he came through onto the West Steppes with her on his glove and nothing "
                     "else. The Nine Banners took him in, and their eagle hunters took one look at his falcon and "
                     "laughed. Aigerim, who leads them, still calls Najma a toy bird, and Saif is still waiting for her "
                     "to stop.",
        "before": "He grew up in the oasis town of Al Ain, among the date palms, the eldest of five, and his father put "
                  "a falcon on his wrist when he was six. He worked for the municipality planning roads, which he says "
                  "was the dullest job in the Emirates, and he spent every free hour in the desert.\n\n"
                  "He married Mariam at twenty-six, and they have three children. The youngest, Hamdan, was seven, and "
                  "had just started asking to hold the falcons himself.",
        "adjustment": "He prayed on the grass the first night, facing a direction he guessed at, and he still isn't "
                      "sure he guessed right. Najma stayed on his glove all night and wouldn't leave it.\n\n"
                      "The Banners fed him and gave him a horse, which he rode badly for a month. He hunted for the "
                      "camp with Najma to repay them, and he brought in more than any eagle that winter, which made him "
                      "very popular with the cooks and very unpopular with Aigerim.",
        "now": "He rides with the Nine Banners in the West Steppes, hunting for the camp and watching the burn line "
               "with the eagle hunters. He's courteous to all of them, and patient, and he never once raises his "
               "voice.\n\n"
               "He keeps Najma's little leather hood with the red tassel at his belt, the one his father made. She "
               "doesn't need it any more, and he can't stop carrying it.",
        "forward": "He wants to go home to Mariam and the children. He prays for it every day, and he's careful not to "
                   "let it turn into despair.\n\n"
                   "Here, he wants Aigerim to fly her eagle beside his falcon and call it a hunt, not a joke.",
        "look": "Emirati man from Al Ain, 43, lean and elegant, black hair under a loosely wrapped sand-coloured "
                "headscarf, a neatly trimmed black beard with a touch of grey, warm brown skin, dark eyes. Hunter "
                "leathers in sand, white and dark brown with a long light coat, a recurve bow, a saker falcon on a "
                "leather glove, a little falcon hood with a red tassel at his belt.",
    },
}
