"""Long roads: a second time over the middle and the high country (the Backwater, the Underdark, the Wetlands, Desolace, the world tree, the Hinterlands,
Moonglade, Deadwind and the burning islands), for somebody who's been through before. The eleventh batch of the quests that only open with a prestige. Read by
tools/build_climb_story.py.

WHAT THEY'RE ABOUT. Work. Most of these people have a trade, and they've got better at it since you were last here, and they'd like to show somebody.
"""
from tools.first_steps_again import kill, look, say

A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PRE, FILE, HEAD = "lr_", "climb_long_roads", "LONG ROADS"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": min(60, lv + 4), "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def fight(fid, label):
    return {"type": "fight", "target": PRE + fid, "count": 1, "label": label}


def fetch(item, count):
    return {"type": "fetch", "target": PRE + item, "count": count}


def boss(name, zone):
    return {"type": "kill_boss", "target": name, "count": 1, "zone": zone}


LETTERS, NPCS = [], []

ITEMS = {
    "barrel_hoop": ("Barrel Hoop", "It rolls uphill if you let go of it.", ["Barrel Rustler", "Uphill Eel"]),
    "tin_bath": ("Tin Bath Plug", "There's a chain on it, and half of a duck.", ["Deckhand Who Stayed On", "Haulage Ganger"]),
    "spore_letter": ("Folded Cap", "It opens when you breathe on it, and there's a pattern inside.", ["Myconid Tender", "Mycelial Husk"]),
    "gator_tooth": ("Gator Tooth With a Notch", "Somebody's been keeping count of something.", ["Bayou Alligator", "Alligator Snapper"]),
    "chain_link": ("Link of a Dragon's Chain", "It's been filed nearly through, from the inside.", ["Dragonmaw Chain-Handler", "Dragonmaw Grunt"]),
    "salt_glass": ("Pane of Salt", "You can see somebody through it who isn't there.", ["Mirrorback Basilisk", "Mirror Wisp"]),
    "tap_spile": ("Bloodsail Tap", "It's still dripping, and it's gold, and it smells like the whole summer.", ["Bloodsail Sap-Tapper", "Bloodsail Cutthroat"]),
    "storm_feather": ("Thunderhawk's Primary", "Hold it up, and all the hair on your arm points the same way.", ["Thunderhawk", "Cloudtop Wyvern"]),
    "dream_bark": ("Bark With a Face Asleep in It", "It mumbles if you hold it too tight.", ["Dream-Touched Treant", "Dream Bough Darter"]),
    "tumbled_glass": ("Badge Off a Coat", "It's gone black. That's how you know that it was working.", ["Spectral Servant", "Three-Age Wolf"]),
    "stone_drum": ("Vilebranch Drumskin", "It's still going, very faintly, a bit behind the beat.", ["Vilebranch Soul-Drummer", "Vilebranch Headhunter"]),
    "warm_ore": ("Lump of Quiet Ore", "All the rest of it hums. This one's holding its breath.", ["Crag Earth Elemental", "Ashplain Basilisk"]),
}

QUESTS = [
    # ------------------------------------------------------------------------------------------------ rivers
    q("two_doors", "A Lady's Shoe", "bkw_falls", "backwater", 19, 1,
      "It's forty barrels, two doors, a rowboat and a lady's shoe. I write it all down. I've got four books of it now, and I thought that I ought to do something with them, so I read them out at the Harvest Supper.\n\nThere was a woman at the back who stood up. She said, 'What sort of shoe?' It was a brown one, with a strap. She'd got the other one on. She'd been wearing it for three years, with a slipper. Well, then they *all* wanted to know. I'm doing a stall on Saturday, everybody's to come and find their own. "
      "The rustlers have been skimming the best of the barrels off the top, and there's things in those barrels. I'd like to have it all there. I'd hate for somebody to come and look, and for it to be the one thing that's missing.",
      [fetch("barrel_hoop", 6), kill("Cider-Drunk Boar", 5, "backwater")],
      "If you should see a piano, come and get me. It'd make my year.",
      "You ought to have been there! There was a man who got his front door back. He carried it off home on his shoulder, whistling, and he stood it up against the old one, and he goes in through the both of them.\n\nI've eleven things left on the table. This one had your name in it. I didn't write that.", "tin_baths"),
    q("tin_baths", "A Load of Tin Baths", "bkw_captain", "headwaters", 21, 1,
      "She was on her way to Southshore with a load of tin baths, and I jumped when she started to climb. I drowned twice, and neither of them took. I've been sat on this bank ever since, looking at my own ship halfway up a hill.\n\nI could've gone and got her. I've been thinking about that. I told everybody that I was waiting for the river to turn. Well, it's turned! It's been the right way round for a year. I'm not waiting for the river. It's just that Captain Oakes went down with her, and I didn't. "
      "I'm going to go up there and finish the job. There's four hundred people in Southshore who are still expecting a bath. The lads who stayed on have got the plugs, and they're not going to like seeing me.",
      [fetch("tin_bath", 7), kill("Haulage Toll-Man", 5, "headwaters")],
      "Tell them that it's the First Mate. Tell them that she's late, and that she knows it.",
      "They'd kept my bunk made up. They'd kept it for four years, and somebody'd been putting a hot brick in it.\n\nWe'll be in Southshore on Thursday. I've got them all scrubbing. I've had a bath myself, and I'll tell you now, I'd never tried one before, and they're *marvelous*.", None, POOL="river"),
    q("holding_on", "Hold On!", "wwd_walker", "wandering_wood", 12, 1,
      "I shout 'Hold on!' and the trees lift, and everybody grabs a rail. That's the job. I stood here for a whole winter with my mouth open, ready, and it never came. Then you went and had a word with that front tree, and off we went, and I shouted it so loud that I lost my voice until March.\n\nHere's my trouble. They've started to walk at night. It's only a few steps, they're practicing, because they're *excited*. I wake up, and we're in a different field, and there's a cow in the bath. "
      "It's bringing things up out of the ground. The twigs that got left behind all want to come along now, and they're hanging on to the roots, and the young trees are tripping over them. I can't have a town fall over in the dark. I'd never live it down.",
      [kill("Twig That Got Left Behind", 7, "wandering_wood"), kill("Leaf-Pile Spider", 5, "wandering_wood")],
      "If you feel it go, don't be brave. Just get hold of something.",
      "We did nine miles last night, and nobody spilled a drop. I stood at the front with a lamp and I *whispered* it.\n\nThe Tail-Watcher counted us in this morning. There's one more tree than there was. It's only small. It's run to catch up.", None, POOL="wood"),
    # ------------------------------------------------------------------------------------------------ under the ground
    q("nobody_will_fund", "Nobody Will Fund It", "kb_naturalist", "kaels_bastion", 34, 1,
      "I told you that the fungus is the largest single thing that any of us has ever stood on, and that nobody'd fund it. I've since been funded. It was eleven silver, and a chair.\n\nI've been sitting in the chair. If you sit still for a good long while, the caps near your feet fold themselves up. Then the ones a bit further off do it. It goes all the way out to the edge of the light, and then, about four hours later, it comes *back*. It's not the same pattern when it comes back. I've been drawing them. "
      "It's one very large animal, and I believe that it's writing to somebody on the other side of the cavern, and that they write back. The Tenders deliver it. I'd like to borrow some of the post.",
      [fetch("spore_letter", 7), kill("Lattice Sentry", 5, "crystalline_underdark")],
      "I shall put them all back. I've promised it out loud, and it folded something at me.",
      "I've had them open all night with a lamp and a very fine brush. I've got it, I think. It's the same four shapes, over and over.\n\nIt isn't writing to somebody else. The one end of it's gone so far from the other end that it's forgotten. It's sending to find out if it's *still all right*. And it is. It writes back every time, and it says, 'I'm here.'"),
    # ------------------------------------------------------------------------------------------------ the bayou, the salt
    q("old_bonnies_count", "Old Bonnie's Daughter", "ws_thibault", "wetlands_south", 34, 1,
      "Mama runs the landing and I run the water. I know every channel from here to the pass, and which ones the dragons sleep in, and I'd have told you that there wasn't a thing in this bayou that could surprise me.\n\nThere's a gator. She came up under the pirogue last night, she's bigger than the boat. She could've had me. She put her chin up on the side, and she looked at me, and she's got a tooth with a notch in it. I put that there! I was six. I'd pulled her out of a trotline, back home, back in Terrebonne, and Daddy held her mouth shut. "
      "So she came through with us, and she's been here this whole time. And there's a pack of the others that's moved in on her water. I'm not saying that she's family. I'm saying that I know which side I'm on.",
      [fetch("gator_tooth", 6), kill("Sawgrass Cottonmouth", 5, "wetlands_south")],
      "She's the one with half a tail. You leave her be, and she'll leave you be, probably.",
      "I took her out a chicken. She ate it real ladylike.\n\nThen she went under, and she came up again with this, and she laid it on the side of the boat, and she backed off. It's Daddy's knife. It went over the side of the truck the night that the water came. I'm going to go and show Mama.", "filed_through"),
    q("filed_through", "From the Inside", "ws_defector", "wetlands_south", 35, 1,
      "Twelve years I wore the Dragonmaw's colors. I put chains on dragons, and I was good at it, and I left it in the reeds one night and I walked out. You've heard that part of it. I tell it well.\n\nI don't tell anybody about the links. I'd file them. It was only the one, on each chain, on the inside, where it'd rub. I couldn't let them go, they'd have had my head. But I thought, if you're strong enough, and you're angry enough, and you've got long enough, then that's the one that'll give. I've never known if any of them did. "
      "There's still chain going down into those pens every night. Bring me the links. I'll know my own file.",
      [fetch("chain_link", 8), kill("Dragonmaw Flamebinder", 4, "wetlands_south")],
      "It's a notch on the slant, because I'm left-handed.",
      "That one's mine, and it's *snapped*. It's gone right through at the slant. That's three of them.\n\nThere's a red who flies over the landing, of a morning. She's got a bald ring all around the one leg. She never comes down. I always thought that she was looking for me so that she could burn me. I think I'll go and stand out in the open tomorrow, and see.", None, POOL="bayou"),
    q("reasonable_reason", "A Very Good Reason", "hammerfall_deathguard", "hammerfall", 35, 1,
      "I watch the east gate. Everything that's come through it in two years has been a kobold, an ogre, or a man with a very good reason. I've got a book of the reasons. There's one that says, 'I'm looking for my hat.'\n\nLast night there was a knock, and there wasn't anybody there. There was a loaf of bread. It was the same the night before. I thought that it might be poisoned, so I ate some, I can't come to any harm by it. It was very good. It'd got rosemary in. "
      "I sat up to see who it was. It's an old woman from one of the farms, and she's *living*, and she walks four miles in the dark to leave a loaf for the dead man at the gate, because she'd heard that nobody ever brings me anything. There are ogres on that road. She walks right through the middle of them with a basket. Somebody's got to do something, and I can't leave the gate.",
      [kill("Boulderfist Ogre", 8, "arathi_west"), kill("Syndicate Footpad", 5, "arathi_west")],
      "If you should meet her, say that it's not true that nobody brings me anything. And then say thank you.",
      "She came right up and knocked, tonight, and she didn't run off. I opened it. I said, 'Good evening, madam. Have you got a reason?'\n\nShe said, 'You looked cold.' I've written that down. It's the best one in the book."),
    q("panes", "Somebody Who Isn't There", "dsth_geologist", "desolace_south", 38, 1,
      "I spent nine summers in Death Valley because it was the closest thing to Mars that we had. You remember the salt. You remember that it grows in panes, down on the pan, as thin as window glass, and that the basilisks lick it.\n\nI put one up in my window to dry. There was somebody on the other side of it. I went round, and there was nobody there. I came back, and there he was. He's got a clipboard. He's in a blue shirt, and he's got a lanyard on, and he's holding up a rock and talking about it. It's Badwater, and it's a field trip! It's a Tuesday in about 2019, and I'm in the back row, and I'm *not paying attention*. "
      "It's in the salt. The salt was there, and it's kept it. I want every pane that I can lay my hands on. I'm going to take notes this time.",
      [fetch("salt_glass", 7), kill("Salt-Lost Pilgrim", 5, "desolace_south")],
      "Pack them in something soft. Oh, and if you look through one and there's a thin girl with a sunburn, that's me, don't laugh.",
      "I've got four whole lectures. I've got the bit about the borates that I failed.\n\nThere's one here with nobody in it. It's just the valley, at about six in the morning, and there's nothing moving, and the light's coming down the mountain. I've put that one over my bed.", None, POOL="salt"),
    # ------------------------------------------------------------------------------------------------ the tree
    q("whole_summer", "Paid in Sap", "rw_dockhand", "rootwater_isle", 43, 1,
      "I built every lift on this tree, and the trolls paid me in sap, and I said that it was the best deal I ever made. I've put a bit by. I've got eleven barrels under the bed.\n\nI had one on my pancakes on Sunday. I had just a spoon, and I could smell my mother's kitchen, and I could hear the *radio*. I don't know what a radio is! It wasn't my mother! It was somebody's, though. I went and asked Tazjin, and he said, well, what did I think that the tree was drinking? It's got its roots in both worlds. It's got everybody's summers in there. "
      "And those Bloodsail are bottling it and selling it for *hair oil*. I'm a goblin, I know what a thing's worth. That's not worth money. I want every tap off every root on this beach.",
      [fetch("tap_spile", 8), boss("Tapmaster Grell", "rootwater_isle")],
      "I've never said that before. 'That's not worth money.' I've got to go and sit down.",
      "She's stopped bleeding. I've plugged every one of the holes with a cork, and I've said sorry to each cork.\n\nI rolled my eleven barrels back and I poured them out round the roots. It took me all day. It was the stupidest thing that I've ever done. I slept like a log.", "last_ladder"),
    q("last_ladder", "The Knots at This End", "ub_ladderkeeper", "upper_boughs", 47, 1,
      "My grandfather hung the last ladder up there, above the cloud, and I keep the knots on this end. I check them every morning, and every night. I've never been up it. Isn't that something? I've got the only ladder to the top of the world, and I've had my back to it for thirty years.\n\nIt's been shaking. I felt it with my hand. There's somebody at the top who's been checking *their* knots. They do it a minute after I do. I've started giving it a bit of a tug, and I get one back. "
      "I'm going up. I've packed a bag. But the wyverns have got nests all along the first half of it, and there are thunderhawks after that, and I'm fifty-eight, and I've only ever climbed the one step.",
      [fetch("storm_feather", 6), kill("Gale-Rider Harpy", 6, "upper_boughs")],
      "Get me some feathers, if you can. I'm told that it's cold, and I'd like to have a hat.",
      "I did it! I went all the way up, with my eyes shut for most of it. There's a little platform, and there's a stool, and there was an old fellow there with a rope in his hand, with his back to me, checking a knot.\n\nHe's one of the Aetherians. He said, 'I've been meaning to come down.' He's been meaning to for forty years! We had our sandwiches. We've agreed to swap, on Fridays.", None, POOL="tree"),
    # ------------------------------------------------------------------------------------------------ the forest and the glade
    q("warm_roots", "It Mumbles", "fe_dreamwatcher", "twin_colossals", 48, 2,
      "The stones in Moonglade are warm at night, and so are this tree's roots. The Circle sent me to find out if it's the same warmth. I've been here for four years with my hand on a root, and I've an answer, and I haven't sent it.\n\nThey're talking in their sleep. It isn't just the sleepers in the Barrow Dens, it's the trees. There's one oak here that says 'no, after you,' over and over. And I put my ear to it one night, and I understood it. It's the other half of what somebody's saying in Moonglade. It's one conversation. It's *very* slow, and it's four hundred miles across, and it's about whose turn comes next to wake up. "
      "I'd like to hear the rest. The treants have got bits of it in their bark. If they come at you, it's only that you've stepped on a dream.",
      [fetch("dream_bark", 7), kill("Ravenwind Raider", 5, "twin_colossals")],
      "Don't say anything to them. You'd be surprised what gets into a dream.",
      "I've put the pieces in order. They're all being so careful of each other. 'You go first.' 'No, I couldn't.' There's a very small one, right at the end, and it says, 'I'll do it. I don't mind.'\n\nI've sent that one on to the Circle. I put, 'Somebody's going to wake up. She sounds nice.'", "planks"),
    q("planks", "The First Thing That You Remember", "mg_carver", "moonglade", 56, 1,
      "The first thing that I remembered was my mother's kitchen on Lewis, so I carved it into a plank, and now everybody carves one. We've got two hundred and six of them, all along the wall, and people go up and down it of an evening, just looking.\n\nThere's somebody been adding to them. It's the wee details. I'd left the kettle out of mine, I couldn't remember what it looked like. I went by on Sunday, and there's a kettle in it, and it's *right*. It's got the dent. Danny's got his boys on his, only from behind, he could never get the faces. They've turned round. "
      "I sat up with a lamp, and it was an owl, and it was a cat, and it was a sort of a mist, all taking turns with my good chisel. I think that it's the Dream. I think it's being kind. But it's come a long way to do it, and there are hungry things that've followed it down the pass. I'd like for it not to be bothered.",
      [kill("Winterspring Screecher", 7, "winterspring_west"), kill("Winterspring Snow Wolf", 7, "winterspring_west")],
      "I've left it a clean plank and a cup of tea. I wasn't sure about the tea.",
      "The tea's gone. It's done the plank. It isn't anywhere that I know, it's no kitchen of ours. It's a hut, and there's a road, and there's somebody setting off.\n\nThere's your plank, then. I've put it up at the end. I thought that you'd have one by now, and you never said.", None, POOL="plank"),
    q("behind_the_beat", "A Bit Behind the Beat", "hin_drum", "hinterlands_east", 49, 1,
      "I drum when the sun goes down, and I don't stop until I can't hear them. There used to be a slow one up there, and it was in time with your heart, and you had to get in between.\n\nThey've gone quiet, mostly. They're coming down. But there's a few of them left who'll not put the sticks away, and I'll tell you what I've noticed, they've lost the count. They've been late for a month, and it's getting worse. There's nobody walking up there for them to drum to, and they don't know how fast to go. I'm a drummer. It's like watching somebody try to come down a stair that isn't there. "
      "Bring me their skins. I'll put them on my own frames, and I'll sit on the beach, and I'll play them home.",
      [fetch("stone_drum", 6), kill("Saltwater Snapjaw", 6, "hinterlands_east")],
      "If you catch yourself walking in time to it, then stop, and hop.",
      "You hear that? That's eleven drums, and there's only the one of me. They're playing themselves. I'm only doing the bass.\n\nThere's a fire up on the third landing, and there's somebody dancing. Granny's got her shoes off."),
    # ------------------------------------------------------------------------------------------------ Deadwind and the burning islands
    q("badges", "Names and Readings", "dw_kenji", "aridens_watch", 56, 1,
      "At Fukushima we wrote our names and our readings on a sheet, at the end of every shift. Here I write them on the board. I've never missed one, and there are four years of them, and I keep them all.\n\nEverybody who goes out has a badge on. It's a bit of film in a clip. It goes dark, the more that you've had, and when it's black, you come home and you don't go out again. There were nineteen who didn't come home. I've got the names. I haven't got the readings. The columns are empty. "
      "It isn't going to help them. I know that. But I've sat with the families, and it's the first thing that they ask you. They want to know how bad it was. I would like to be able to turn the board round, and say, 'This is what they did.' You'll find the badges on the servants, up by the tower. They pick up anything that shines.",
      [fetch("tumbled_glass", 7), kill("Shard Wraith", 6, "deadwind_east")],
      "Read me your own before you leave, and read it to me again when you're back.",
      "This is Mr. Halloway's. It's completely black. He'd have known. He'd have known on the second day, and it's dated the ninth.\n\nI've filled it in. I've done all of them. I've underlined it. And yours is nearly clear, look, there's hardly anything, that's a very good reading. I'm so pleased. I'm going to go and write it up.", None, POOL="badge"),
    q("horses_wont", "As Far as a Horse Will Go", "sc_road_rider", "scorch", 59, 1,
      "This is as far as a horse will go. Past here the ground's glass. I wait, and I hold the reins for anybody who walks in, and I hold them until they walk back out.\n\nI've got eleven horses here that nobody's come back for. I won't turn them loose, and I won't sell them. I brush them. That grey one there belonged to a girl of the Third Banner, and every time that the wind's from the mountain she puts her ears up. I don't mean the way that a horse does for a noise. It's the way that a horse does for *somebody*. "
      "She did it this morning, and then she walked out onto the glass by herself. She's never done that. She's standing there now, about a hundred paces out, and she won't come back, and there are hounds.",
      [kill("Scorch Hound", 8, "scorch"), kill("Glasshide Crawler", 6, "scorch")],
      "Her name's Sholpan. She'll take sugar from you, and she'll want to be told that she's good.",
      "She wasn't by herself. You saw who was with her. She'd got one arm over that horse's neck, and she'd walked on glass for two days, and she said to me, 'You kept her brushed.'\n\nI've got ten horses. I used to say that as if I was waiting to give up on them.", None, POOL="horse"),
    q("quiet_ore", "Holding Its Breath", "ar_works_assayer", "ashen_reach", 56, 1,
      "I weigh and test every load of ore that comes out of that mine. It's four hundred a day. I can tell you the grade with my eyes shut, by the hum. All of it hums, a bit. It's the mountain.\n\nWe had a lump come up on Monday that didn't. I put it on the scale, and it weighed nothing. I took it off, and it weighed nine pounds. I put it back, and I said, 'Come on,' and it weighed what it ought to, right away, as if I'd caught it out. I've been in this trade for twenty-six years. I've never had a rock look *guilty*. "
      "Dr. Arakawa says that the ground does the same thing right before it goes up. It holds its breath. I want to know if there's one lump of this or if it's the whole island. It'll be on the crags, where the big ones walk about.",
      [fetch("warm_ore", 7), kill("Sulphur Raptor", 5, "ashen_reach")],
      "Put your ear to it. If it's humming then you can leave it where it is.",
      "It's seven, and they're all doing it. The doctor's gone a funny color. He's moving the camp half a mile back, and he's doing it *tonight*.\n\nIt went at ten past four this morning. There's a hole where my scales were. There were ninety people sleeping in those sheds, and there's not one of them with so much as a singed eyebrow. I'm keeping this one. It's humming again.", "a_value"),
    q("a_value", "Every Tree, Every Seam, Every Hole", "ts_landing_surveyor", "tempest_shallows", 54, 3,
      "I'm surveying this island for the underwriters. Everything needs a value written next to it. I've done every tree, every seam of ore, and every hole in the ground. I'm up to eleven thousand lines.\n\nI've got one left. It's the view. I walked up over the Greenbelt to do the last of the trees, and I came out on the top, and it was about six in the evening. I got my pencil out. That was in the spring. I've been up there every night since. I can't get a number that I'm happy with. "
      "The underwriters have written to say that they're sending a man. They want to blast that ridge for a road. I need more time! I need for it to be quiet up there, so that I can take him up, and stand him in the right place, and give *him* the pencil.",
      [kill("Ashfur Gorilla", 6, "tempest_shallows"), kill("Canopy Panther", 6, "tempest_shallows")],
      "It's got to be six o'clock. It's not the same at five.",
      "He was up there for an hour and a half. He'd brought a hammer and some little flags. He put the flags back in his bag.\n\nHe wrote it in himself. He's got lovely handwriting. It says, 'Ridge, one. Not to be touched. We couldn't afford it.'", None, POOL="view"),
]

SPOTS, TOPICS, FIGHTS, BOSSES, TUNE, BOSS_TUNE = {}, {}, {}, {}, {}, {}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "wood": (15, [("Rail for Holding On", "main_hand", "of the Champion", _w("mace_1h"), S), ("Whisperer's Lantern", "off_hand", "of the Prophet", None, H), ("Twig That Caught Up", "ranged", "of the Sorcerer", _w("wand"), I)]),
    "river": (24, [("Brown Shoe With a Strap", "feet", "of the Tiger", _a("leather"), A), ("First Mate's Hot Brick", "off_hand", "of the Prophet", None, H), ("Tin-Bath Breastplate", "chest", "of the Champion", _a("mail"), S)]),
    "bayou": (38, [("Daddy's Knife", "main_hand", "of the Tiger", _w("dagger"), A), ("Link, Snapped at the Slant", "neck", "of the Champion", None, S), ("Bald-Ring Anklet", "ring", "of the Prophet", None, H)]),
    "salt": (41, [("Pane With Nobody in It", "off_hand", "of the Sorcerer", None, I), ("Field-Trip Lanyard", "neck", "of the Prophet", None, H), ("Badwater Treads", "feet", "of the Champion", _a("mail"), S)]),
    "tree": (49, [("Hat of Thunderhawk Feathers", "head", "of the Tiger", _a("leather"), A), ("The Knot at the Other End", "waist", "of the Prophet", _a("cloth"), H), ("Cork With an Apology", "ring", "of the Champion", None, S)]),
    "plank": (58, [("Kettle With the Right Dent", "off_hand", "of the Prophet", None, H), ("Good Chisel, Shared With an Owl", "main_hand", "of the Tiger", _w("dagger"), A), ("After-You Oak's Bough", "two_hand", "of the Sorcerer", _w("staff"), I)]),
    "badge": (59, [("Nearly Clear Badge", "neck", "of the Champion", None, S), ("Shift-End Pencil", "ranged", "of the Sorcerer", _w("wand"), I), ("Underlined Readings", "off_hand", "of the Prophet", None, H)]),
    "horse": (62, [("Sholpan's Sugar Pouch", "waist", "of the Tiger", _a("leather"), A), ("Two Days on Glass", "feet", "of the Champion", _a("plate"), S), ("Third Banner's Brush", "off_hand", "of the Prophet", None, H)]),
    "view": (58, [("Six in the Evening", "ring", "of the Sorcerer", None, I), ("Underwriter's Unused Hammer", "main_hand", "of the Champion", _w("mace_1h"), S), ("Guilty-Looking Stone", "neck", "of the Tiger", None, A)]),
}
