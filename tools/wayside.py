"""By the wayside: the levels from seven to thirty-five, and somebody at the side of the road at most of them. The seventeenth batch of the quests that only open with a prestige. Read by tools/build_climb_story.py.

WHAT THEY'RE ABOUT. Being asked for something smaller than last time, by somebody who's got the room to want it.
"""
A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PRE, FILE, HEAD = "wy_", "climb_wayside", "BY THE WAYSIDE"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": min(60, lv + 4), "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def kill(name, count, zone):
    return {"type": "kill", "target": name, "count": count, "zone": zone}


def fetch(item, count):
    return {"type": "fetch", "target": PRE + item, "count": count}


def boss(name, zone):
    return {"type": "kill_boss", "target": name, "count": 1, "zone": zone}


LETTERS, NPCS = [], []

ITEMS = {
    "crow_coat": ("Scarecrow's Coat Button", "It's a wooden one, and somebody's sewn it back on twice.", ["Blighted Grain Thresher", "Solliden Farmhand"]),
    "horse_shoe": ("Shoe Off a Balnir Horse", "The nails are still in it.", ["Ragged Scavenger", "Rattlecage Skeleton"]),
    "ramp_board": ("Plank Off a Lost Island", "It's got somebody's height marked on it, in pencil, going up.", ["Looting Deserter", "Lowmere Looter"]),
    "wooden_leg": ("Oak Leg", "It's a left one.", ["Mud-Lark Leech", "Dry-Dock Crab"]),
    "red_net": ("Knot of Red Netting", "It's the color of a boy's cap.", ["Bog Creature", "Mire Leech"]),
    "ledger_leaf": ("Leaf of the Caravan's Ledger", "Half of it's in Quickfinger's hand.", ["Pool Murloc", "Barrens Hyena"]),
    "flour_sack": ("Dented Bread Tin", "There's still a crust in it.", ["Seam Mite", "Splitstone Scab"]),
    "third_ring": ("Mooring Ring", "It's a sound one. It was only lost.", ["Bloated Corpse", "Marsh Ooze"]),
    "bell_metal": ("Lump of Bell Metal", "It came through a fire, and it's still got a note in it.", ["Field Deserter", "Deep Elem Digger"]),
    "lamp_oil": ("Flask of Good Lamp Oil", "The Ascendancy's seal is on it, and somebody's scratched it.", ["Tithe Yard Legionary", "Tithe Yard Inquisitor"]),
    "pear_graft": ("Cutting From an Old Pear", "The end's been wrapped in a wet cloth by somebody who knew how.", ["Runaway Topiary", "Honeyguard Wasp"]),
    "star_lens": ("Lens Ground for Looking Up", "Everything through it's a little bit farther away.", ["Stray Lens", "Orrery Arm Construct"]),
    "hum_pearl": ("Pearl That Isn't One", "It hums in the key of a boat.", ["Daggerspine Murloc", "Daggerspine Siren"]),
    "survey_tag": ("Surveyor's Brass Tag", "It says 'Iversen', and a number.", ["Azurelode Kobold", "Kobold Tunneler"]),
    "saw_blade": ("Broken Saw Blade", "It fits a cut in a rope to the hair.", ["Crown Survey Construct", "Furrow Gnawer"]),
    "tent_hinge": ("Mess Tent Peg", "It's got little tooth marks round the top.", ["Fel Imp", "Demonspawn Grunt"]),
}

QUESTS = [
    q("pruit_name", "The One in the Green Hat", "brill_scarecrow_tender", "brill", 7, 1,
      "I said that they'd be straw and a coat again, and they were. All but the one. He's at the end of the row, in the green hat, and I've stuffed him four times, and every morning he's facing the other way.\n\n"
      "He isn't doing any harm. He's looking at the road. I asked my wife's sister, who's got a feeling for these things, and she says that somebody must've sewn him up in a dead man's coat, and it's the coat that's waiting for someone. There ought to be a full set of buttons on it, and he's down to one. The threshers have had the rest. I'd like to do him up properly before the cold gets in.",
      [fetch("crow_coat", 6), kill("Mangy Duskbat", 5, "western_tirisfal")],
      "If he turns round while you're out there, wave to him.",
      "He's all done up to the neck now, and he looks very smart. I stood back to look, and I'd swear that he straightened himself.\n\nThere was a woman came by at dusk with a basket. She stopped in the road, and she put her hand up to that hat. I left them to it.", None, POOL="greenhat"),
    q("edric_foal", "Something in the Straw", "et_balnir_edric", "brill", 10, 1,
      "There's hoofprints in the yard. I've been stood here since the farm went, and I swept that yard last night, and there's hoofprints. They're about as big as a teacup.\n\n"
      "She won't come in to me. She's a gray one, she's thin, and I think that she's cold right through, like the rest of us. I've put down straw. If I could hang the old shoes up along the rail, then it'd smell of a stable, and she might chance it. The scavengers went off with them for the iron. And there's a worg been following her, so I'd be glad if there weren't.",
      [fetch("horse_shoe", 6), kill("Bleak Worg", 5, "eastern_tirisfal")],
      "Walk, don't run. You never run round a yearling.",
      "[Edric has his hand flat on the stable door, and he doesn't turn round.]\n\nShe's in there. She's lying down. She only does that if she feels safe, you know.\n\nI'd forgotten what the job was. I thought that it was standing by the gate.", None, POOL="yearling"),
    q("lyra_cloak", "What You Leave in the Hollow", "dh_lyra", "dawnrest", 8, 2,
      "The Hollow's had no king for a year. I told you that it'd settle, and it did, and now it's too settled. The deer have eaten the bark off half the young trees, because there's nothing to keep them moving.\n\n"
      "So I've got a hard thing to do. There's a young bear up by the falls who's got the shoulders for it, and I'm going to let him have the place. I won't have you touch him, he's the one with the torn ear. The prowlers would eat him if he were alone with them, though, and those spiders have strung the whole north side. Give him a fair start.",
      [kill("Duskfall Prowler", 6, "duskfall_woods"), kill("Leafweaver Spider", 6, "duskfall_woods")],
      "If he stands up, look at the ground and walk backward. He's only practicing.",
      "He's scratched the big beech, as high as he could reach. It isn't very high.\n\nI put my own mark underneath, to be fair to him. We'll see who's taller next spring.", None, POOL="tornear"),
    q("odile_marks", "Pencil Marks", "ah_odile", "anchorhold", 9, 1,
      "We break up what comes loose. It's what we've got, so a bit of somebody's kitchen goes into the ramp, and somebody's floor's holding up my tent. I've stopped looking at it too closely.\n\n"
      "Yesterday a carpenter handed me a door frame, and it had pencil marks all up one side of it. It said that Tilly was five, and then that Tilly was six and a half, and it stopped at nine. I had to put my name to it, to say where it should go, and I found that I couldn't. I want every board that's got a mark on it pulled out of the pile and kept. The looters are carrying off the rest to burn, and they won't be reading it first.",
      [fetch("ramp_board", 7), kill("Salvage Thug", 5, "shattered_reaches")],
      "I'm not being soft. We've got other wood.",
      "I had them nailed up along the mess tent, all in a row, where people line up for soup. It's taken a long time to serve supper.\n\nThere's a tall girl who works the winch. She stood with her back against one of them, and she put her hand flat on top of her head, and she'd grown eleven inches.", None, POOL="tilly"),
    q("garrick_axe", "Garrick's Other Axe", "lw_garrick", "loftwood", 14, 1,
      "There's two axes on my wall. That one's for work. The other's got a silver collar on it, and they gave it to me for thirty years with the Pruners. I've never swung it, since it's too good.\n\n"
      "I'm sixty next week, and I'm looking at it, and I'm thinking that it's a stupid thing, an axe that's never cut anything. There's an old snag out past the rootward that wants to come down before it falls on somebody. I'm going to do it with the good one. There are apes in it, and the beetles have got into the heart. Get it clear for me, and then stand well back, because I'm out of practice at showing off.",
      [kill("Goldback Ape", 6, "gilded_canopy"), kill("Bark-Chewer Beetle", 6, "gilded_canopy")],
      "It might not even be sharp. I never thought to check.",
      "I did it in nine strokes! It went over like a gentleman taking off his hat.\n\nThere's a chip out of the blade now, look, just there. It's the best-looking axe I've ever seen in my life.", None, POOL="goodaxe"),
    q("ezzie_legs", "A Matching Pair", "ub_mudlark", "underbed", 12, 2,
      "Do you remember that I'd got a leg? It's oak, and it's a very nice leg. Well, a man's written to me! He lost it off a barge in the year of the big flood, and he's been getting about on a table leg ever since, and he'd like it back, if it's no trouble.\n\n"
      "So I put a notice up. It says, 'LEGS, APPLY WITHIN.' I've had *six* letters. It turns out there was a whole crew that used to go over the side for a bet. I've only got the one! There's more, though, there's always more, you've only got to dig. The crabs use them for doorposts.",
      [fetch("wooden_leg", 6), kill("Bedwater Snapper", 5, "underbed")],
      "Check if it's a left or a right. People are funny about that.",
      "That's five lefts, and a chair. I've written to everybody. I put, 'Bring your own straps.'\n\nThey all came on the same day! They had a race, up and down the bank. I've never been so happy. The chair came third.", None, POOL="legs"),
    q("bill_boat", "The Ship Comes Back", "ratchet_drunk_sailor", "ratchet", 16, 1,
      "She's come in. She's been tied up there since noon, look, with the green rail. That's my ship. She's left without me eleven times, and I've cursed her every night in that tavern, and now she's come in, and the captain's sent a boy up to say that there's a berth.\n\n"
      "I'm sober today, and I don't recommend it. I've got to thinking, you see, that maybe I wasn't late. Maybe I heard the bell every time. If I'm going, then I'm going to pay what I owe first, and I owe Grizzik nine rounds, and I've told him I'd clear the road to the fen for him instead. Only my hands aren't very steady.",
      [kill("Road Bandit", 6, "northern_barrens"), kill("Bandit Outrider", 5, "northern_barrens")],
      "She sails on the evening tide. I'll be on the end of the jetty, or else I won't.",
      "You came to see if I'd gone. That's a kind thing to do.\n\nShe sailed an hour ago. I stood on the end there, and I waved her off, with my own hand, and I didn't miss her this time. I *let* her go. Grizzik's given me a job on the crane.", None, POOL="greenrail"),
    q("kizzle_net", "The Boy in the Red Cap, Again", "nb_coast_sergeant", "northern_barrens", 17, 1,
      "He's got too big for the cap. He came and told me, very serious, he said, 'Sergeant, it won't go on.' He's had it since he washed up here, it's how his sister knew him from the other end of a beach. He won't throw it out, and he won't have another one.\n\n"
      "I'm a demolitions expert! What do I know about hats? But I had a look at it, and it's only net, with a dye on it. You could let it out. There's a bit of that same red net come ashore in the fen, off the same boat, and there's leeches sitting in it. You get me that, and I'll get somebody with smaller fingers.",
      [fetch("red_net", 7), kill("Fenwater Crocolisk", 4, "northern_barrens")],
      "Not a word to him. I've got a reputation, and there's a cannon involved in it.",
      "It fits him! She did it, his sister. She put in a whole new band, and she's a terrible knitter. It looks like a beehive.\n\nHe saluted me. I'm going to go and blow something up.", None, POOL="redcap"),
    q("korvash_wall", "The Other Side of the Wall", "nb_rampart_captain", "northern_barrens", 20, 3,
      "I've held this wall longer than Warden Ilthae held hers. I think about her. I didn't say that at the time, and I'm saying it now because you were there.\n\n"
      "There's an elf who comes down to the strip at sundown and lights a lamp for her. He's never armed. I've had an archer on him every night, and every night I've told the archer to wait. The harpies have noticed him as well, and they don't wait for anybody. I can't put my soldiers out there. It'd be a war by morning. You're not a soldier. You're only somebody out for a walk.",
      [kill("Harpy Sky-Sentry", 6, "northern_barrens"), kill("Harpy Windcaller", 6, "northern_barrens")],
      "I gave you no order. Remember that, if a Warlord should ask you.",
      "He lit it, and he sat for an hour, and he went home. Before he went, he looked up at the wall, and he bowed.\n\nThere's a second lamp down there tonight. It has been put where I can see it from here. We lost people too, that year, and I'd never thought that anyone over there was counting.", None, POOL="twolamps"),
    q("dogan_quick", "Honest Work", "cb_caravan_master", "central_barrens", 17, 1,
      "You found me out over that ledger, and you could've had my hand for it. You let me sweat instead. I've been straight ever since, and I want you to know that it's been *awful*. I've got no money at all.\n\n"
      "I'm paying it back. I've worked out who I shorted, and it comes to a hundred and nine people, and I've done forty. The trouble's that the pages went all over the savannah when the cart tipped, and I can't pay a man if I don't know his name. Hyenas chew anything with salt on it. Help me get the rest of it, and I'll put you down as a witness.",
      [fetch("ledger_leaf", 8), kill("Savannah Prowler", 5, "central_barrens")],
      "There's a widow in there somewhere for six silver. I've been dreaming about her.",
      "Here she is, 'Sashe, six silver, two kodo hides.' I'm going up there tonight.\n\nShe laughed at me. She'd known all along! She said that she'd charged me double for the water, every trip, for nine years. She gave me my supper.", None, POOL="sixsilver"),
    q("tarna_shell", "Forty Years of Crab", "echo_isles_fisher", "echo_isles", 13, 1,
      "Ever since you got my anchor back off that old shell, I got no enemy. You know what dat's like? I row out in the mornin', and I look down, and dere's nobody lookin' up. Forty years I been shoutin' at dat crab.\n\n"
      "So I been down to where he lived. Dere's a shell dere, about so big, wit' a pair of eyes in it, and he pinched me. He *pinched* me! He got de same mean little face. I'm goin' to see dat he grows up right. De lurkers'll have him before he's as big as a plate, unless somebody have a word wit' dem first.",
      [kill("Razorjaw Lurker", 6, "echo_isles"), kill("Reef Stalker", 5, "echo_isles")],
      "Don't you be nice to him. It'll spoil him.",
      "He took my bait dis mornin', and he took de hook, and he took a good bit of de boat. I called him everyt'ing I know.\n\nI rowed home singin'. It's goin' to be a good forty years.", None, POOL="oldcrab"),
    q("arno_bowl", "The Bowl at the End of the Bench", "sc_innkeeper", "low_hoist", 12, 2,
      "I said that there'd be a bowl at the end of the bench for you, for as long as I ran this mess. I meant it. I've put it out twice a day ever since. The cutters thought that I'd gone soft in the head.\n\n"
      "Well, somebody's been eating it. I was pleased, I thought that I'd missed you. Then I sat up to see, and it's a Splitstone lad, about seventeen, and he comes in the back way, and he washes the bowl after. I've left him to it. But he told another one, and now there's five of them, and I'm short of tins. Mine went when the store got turned over. You couldn't get me a few of them back?",
      [fetch("flour_sack", 6), kill("Slagged Crystal Golem", 4, "north_shardcut")],
      "Yours'll be the blue one. I've told them that it's spoken for.",
      "I put out six tonight, and I went and stood in the pantry, and I counted the spoons through the door. There were six.\n\nThey've left a rock on the bench. It's a good one, it's got a bit of light in it. I'm using it to hold the door open.", None, POOL="bluebowl"),
    q("gael_third", "The Lake Pays Up", "sp_ferryman", "silverpine_south", 18, 1,
      "There's three rings, and it's two sound and one gone. I've been running the crossing on two.\n\nIt pulls left. You'd not notice, but I do. Every trip I've leaned on that oar to bring her straight, and I've a shoulder like a bag of nails. The lake keeps a tally, I always say that. I've carried four hundred across, and I never charged the ones who were going to look for somebody. I reckon that it owes me a ring. Go down to the shallows and ask it.",
      [fetch("third_ring", 5), kill("Swamp Ghoul", 6, "silverpine_south")],
      "Pay up front, is the rule. I'll owe you.",
      "That makes three of them.\n\nShe runs true now. I took her out with nobody in her, just to feel it, and I let go of the oar in the middle and I put my hands behind my head.\n\nThere's a tally stick in the bow, with four hundred on it. I've broken it, and I've put it over the side. We're square, the lake and me.", None, POOL="tallybroke", requires_quests=["sps_fenris_crossing"]),
    q("brand_bell", "Pyrewood's Bell", "sp_pyre_hearthwarden", "silverpine_south", 19, 2,
      "They rang it until the rope burned through. That's what I'm told. Then it came down through the tower, and it ran like butter, and that was the end of the bell.\n\n"
      "I've kept fires all my life. I know what they take, and I know what they don't, and they don't take metal. It's all still there. It's in the ditch, it's in the diggings, and there's deserters wearing bits of it round their necks for luck. Get me as much as you can carry. I can't give this village back its people, but I can give it something to call them in with.",
      [fetch("bell_metal", 8), kill("Mine Shambler", 5, "silverpine_south")],
      "It'll be a small one. I've measured it. You could put it on a goat.",
      "[She's hung it from a branch, on a bit of new rope, and she's standing with her back to it.]\n\nYou do it. I find that I can't.\n\n...It's higher than the old one. It sounds like somebody young.\n\nThere's a light gone on, down there. I've watched that street for six years. Do you see it? It's the third house along.", None, POOL="goatbell"),
    q("haskell_wheel", "Turning It Over", "sp_amber_millwright", "silverpine_south", 23, 1,
      "I'm a millwright with no mill. I said that I only got the one ending, and I thought that I'd go off somewhere after it and be useful. I got as far as the bridge, and I turned round.\n\n"
      "The wheel's sound. I had my ear on it. Everybody died round it, and there's ghosts in the loft, and that great daft wheel's been sitting there in the race the whole time with nothing the matter with it but weed. I want to turn it over once. I don't need it to grind anything. There's still a captain of the Deathguard walking the bank who thinks that it's his to hold, and I'm too old to go round him.",
      [boss("Deathguard Captain", "silverpine_south"), kill("Carrion Bird", 6, "silverpine_south")],
      "I've got a pound of grease and a crowbar. It's how I was courted.",
      "Listen to her. That's oak on iron, that's forty tons, and you could rock a baby with it.\n\nThe ghosts came down. They all stood along the rail with their sleeves rolled up. One of them was checking his watch.", None, POOL="wheel"),
    q("yseult_plain", "Something That Isn't a Warning", "sepulcher_bone_carver", "sepulcher", 19, 1,
      "I had a commission. A Deathguard and his wife, they'd like a box. I asked them what it was to warn against, and they looked at one another, and she said, 'It's for buttons.'\n\n"
      "I've carved for eleven years, and it's all been teeth. I sat up with a lovely clean shoulder blade, and I couldn't think of one thing to put on it. So I've asked round for what people *like*. The commander says bears. He went quite pink. I shall need a good piece from one, from a big one, and from the wolves I'd like the small bones, for the hinges.",
      [kill("Zombie Bear", 5, "silverpine_south"), kill("Diseased Wolf", 6, "silverpine_south")],
      "A bear asleep, I thought. With its feet up.",
      "That's the lid. He's got his paw over his nose. I did it four times before I could stop him from looking *ominous*.\n\nThe commander has asked for one. He says it's for his buttons. He hasn't got any buttons, he's in plate.", None, POOL="buttonbox"),
    q("tarrik_quiet", "What's Under the Quarry", "sb_modan_scout", "southern_barrens", 22, 2,
      "It's gone quiet down there. I've listened to that quarry for years, and I hated it, and last week they all stopped digging at once, and that's worse.\n\n"
      "I got close enough to hear two of them talking. They'd found it. Whatever was in that ledger, they'd got a pick through the roof of it, and nobody'd go down. One of them said that there was a breeze coming out, and that it smelled like rain. There hasn't been rain on that side since I was a boy. Grubb's sitting on the hole with a shotgun. Move him off it. I'm not going to go in. I only want to put my face over it.",
      [boss("Foreman Grubb Deepdelver", "southern_barrens"), kill("Bone-Dust Wraith", 5, "southern_barrens")],
      "Don't drop anything in. I've got a feeling about that.",
      "It's true, what they said. It's like putting your head out of a tent in the spring. I could hear water a long way down, and frogs.\n\nI've rolled a stone over it, and I've told nobody but you. The land's keeping something back for later. I'd like to let it.", None, POOL="frogs"),
    q("ivett_dark", "One Night Dark", "cr_lampkeeper", "coffer_ring", 21, 3,
      "I've been keeping a light for thirty years, and it's guided theirs home just the same as ours. I've lost sleep on that. I've had people up here shouting that I ought to put it out.\n\n"
      "Tonight there's a barge coming round the Ring with two hundred people in the hold that the Tithe Yard wants back, and there's an Ascendancy cutter behind it. A light shows you the rocks. It shows *everybody* the rocks. I know every one of those stones by heart, and so does the man who's steering that barge, because I taught him. So for one night, I'm going to be out of oil. It'll look better if somebody stole it.",
      [fetch("lamp_oil", 7), kill("Cargo Lifter Construct", 4, "coffer_ring")],
      "I'll have it lit again by five. I couldn't bear it any longer than that.",
      "You never heard such a crunch. Nobody's hurt, they're all sitting on the Rim's Mouth in their nice cloaks, shouting for a skiff.\n\nThe barge went by under my window without a sound. Somebody in it was holding up a candle, very low down. I think that was for me.", None, POOL="outofoil"),
    q("bramwell_pear", "The Pear Nobody's Named", "ad_gardener", "ardenhall", 21, 1,
      "You graft a pear on to a quince, and you wait seven years, and you're generally disappointed. I put this one in when my wife was alive. It fruited on Thursday. I took a bite of it, and I sat down on the wheelbarrow.\n\n"
      "It's the best I've ever grown, and it's got no name. The rule is that a new fruit's to be named for the Matriarch, and entered, and half of it goes to the levy. I don't think I'm going to enter it. I'd sooner put a tree of it in every cottage garden from here to the wall, before anybody counts them. For that I'll want cuttings, and the topiary's run off with half of my old stock.",
      [fetch("pear_graft", 8), kill("Menagerie Ape", 4, "crownlands")],
      "If you're stopped, they're twigs. You like twigs.",
      "That's sixty-one gardens. I did the last of them by lantern, over a wall, in my socks.\n\nI've called it a Margaret. It isn't written down anywhere. It's only what people will say when they pass you one.", None, POOL="margaret"),
    q("rennick_up", "Looking Up", "ls_astronomer", "lowstair", 19, 1,
      "I've been looking at the ground for a year. It's what the needles do, so I've done it as well, and I've filled nine books, and it's very important work. I walked into a lamp post on Tuesday.\n\n"
      "I lay there on my back. It was a clear night. I thought, good heavens, they're still *there*. I'd become an astronomer because of my grandfather's roof, and a blanket, and a flask of something that I wasn't supposed to have. There's no lens left in this whole place that'll point upward, they've all been reground. If you should come across an old one, I'd be so grateful. It's for a personal matter.",
      [fetch("star_lens", 7), kill("Feral Familiar", 5, "lenswold")],
      "They're heavier than they look. It's all that distance.",
      "Put your eye there. A little to the left. Do you see a smudge, with a sort of a tail? That's nothing at all. It's of no scientific interest.\n\nMy grandfather called it 'the Smudge'. He'd shout good night to it. I've been shouting for ten minutes, and the Provost's come out in her nightgown, and she's having a look.", None, POOL="smudge"),
    q("maestra_furbolg", "Who Left the Honey", "maestras_post_sentinel", "ashenvale_west", 25, 1,
      "There was a jar of honey on the step this morning. I had it tested, and it's only honey.\n\n"
      "The furbolg used to do that, before the Highlands turned. You'd leave them a bit of cloth, and they'd leave you a jar, and no one ever saw anyone. It's been years. There must be one den up there that's got through it with its wits about it, and it's put its head out, and the first thing that it's done is to bring somebody a present. The ravagers will tear it to pieces if they smell that on it. I'm not asking you to find them. I don't want to know where they are. I want the ones who aren't well kept away from it.",
      [kill("Furbolg Ravager", 6, "ashenvale_west"), kill("Furbolg Shaman", 5, "ashenvale_west")],
      "If one of them's carrying something and backs away from you, then let it back away.",
      "It's gone from the step. I left them a bolt of blue wool, my own, I was going to have it for a cloak.\n\nThere's a jar there tonight that's as big as my head. Somebody's put a flower in the lid. I've been a sentinel for six hundred years, and I've had to go indoors.", None, POOL="honeyjar"),
    q("illyen_hum", "Very Quiet About It", "zoram_boatwright", "zoram_strand", 26, 1,
      "I've found out what they are. I said that I'd be quiet, so come closer. They're not pearls. They're what's left when a boat's been loved for a very long time, and it goes down.\n\n"
      "I put one in the keel of a skiff that I was mending. It was only to see. I went to bed, and in the morning she'd come up the sand by herself, and she'd got her nose against my door. I don't think I should've done it. I'd like to do it again. The sirens have been stringing them up for necklaces, over on the Hillsbrad side, and I can't sleep for thinking about all of those boats round somebody's neck.",
      [fetch("hum_pearl", 7), kill("Drowned Castaway", 4, "western_hillsbrad")],
      "Keep them apart in your bag. If they get talking, you'll never hear yourself think.",
      "That one was a coracle. That one's big, it's a merchantman, she's a bit pompous. And this was a toy. Oh, it was only ever in a bath.\n\nI've made a hull for each. I put the little one in with the merchantman, and she's stopped being pompous.", None, POOL="keel"),
    q("pell_level", "Two Fathoms Down", "hbw_mine_surveyor", "western_hillsbrad", 24, 2,
      "It's dropped two fathoms. The water, in the mine. I've got a chalk line on the shaft that I look at with my morning tea, and it's been under since the flood, and there it was, dry, with my own handwriting on it. It says, 'Remember to eat.'\n\n"
      "I was thirty when I wrote that. I'd a team of eleven, and we'd leave our tags on a hook when we went down. They're not on the hook. The kobolds have made candle holders out of them. I know what happened to everyone, it isn't that, they all got out. It's that I never got to hang mine back up. It's the sort of thing that nags.",
      [fetch("survey_tag", 7), kill("Giant Spider", 5, "western_hillsbrad")],
      "Mine's got a dent in it. I sat on it.",
      "That's Joris, and that's Little Pell, she was no relation. Here's the dent.\n\n[He hangs them on the hook, one at a time, and he reads each name out, and he looks at the last one for a moment.]\n\nEverybody's up. I can sign the shift off. It's eleven years late, but I've put the right time on it.", None, POOL="shiftoff"),
    q("maudie_slack", "A Bit of Slack", "bw_ropewright", "bracewell", 28, 1,
      "I doubled them twice, and then I doubled them again, and I'd have doubled them until this whole town was a ball of string. Then the pulling stopped. I went round with my thumb on every rope, and they were all just hanging there, easy, like washing.\n\n"
      "I've nothing to be frightened of, and I don't care for it. My sister says that I should take up something. I've made a swing. It's off the end of the Stilts, it's got ninety feet of the best rope in the sky, and it goes *out*. I've not let anybody on it yet, because there's still blades turning up in the furrows, and I won't have a cut rope on a swing.",
      [fetch("saw_blade", 7), kill("Slipped Root", 5, "tilting_fields")],
      "I've tested it with a sheep. She's asked to go again.",
      "That's the last one, and I've had my thumb on every inch. Now, who's going to go first?\n\nIt was the Reeve! There's six hundred years of grain books in that family, and she kicked her shoes off. You could hear her all the way to the anchor. She's been told that there's a line.", None, POOL="swing"),
    q("tamsin_dark", "Three Hundred and Thirteen", "lh_lamplighter", "lanternhang", 27, 2,
      "Three hundred and twelve, every night, and none of them goes out. I had a girl stop me on the Long Bridge, and she asked me which one was mine. I said that they're all mine. She said, 'No, but which one's *for* you?'\n\n"
      "I went home and I sat in the dark. I do sit in the dark. I'd never noticed. I light the whole town, and I've been going up my own stairs by feel for nineteen years. So I'm hanging one more. It's going to be green. There's a place on the Shelves where the good glass moss grows, and it's got lookouts on it, and the pickers aren't going to let me up there for the asking.",
      [kill("Cut-Rope Lookout", 5, "rootdark"), kill("Cut-Rope Picker", 6, "rootdark")],
      "I'd do it myself, but it's nearly dusk, and I've got three hundred and twelve of them to see to.",
      "There it is. You can see it from the bridge, if you know where to look.\n\nSomebody'd lit it. I'd got to the end of my round, and I was coming home, and it was already lit. I don't know who. I stood underneath it and I felt like a visitor.", None, POOL="greenlamp"),
    q("tavo_trail", "Trails", "sr_refugee_hunter", "sun_rock_retreat", 28, 1,
      "I said that I'd never go back to look. I still say it. But I've been dreaming about the trails, every one, with my feet, and I wake up tired.\n\n"
      "There's young ones in this camp who were carried out of Mulgore on somebody's back. They've never seen a plain. They think that a trail's a thing with a rail on it. So I'm going to teach them here, on the elk, the way that my uncle taught me. You don't follow the foot, you follow what the foot wanted. It needs a quiet hillside. The Grimtotem won't give me that, and the Venture lot can't even walk quietly in their own beds.",
      [kill("Grimtotem Raider", 6, "stonetalon_east"), kill("Venture Co. Bucker", 6, "stonetalon_east")],
      "Leave me the big elk by the ridge. He's agreed to it, or near enough.",
      "There were seven of them, flat in the grass, not breathing. The smallest put her hand on a print, and she shut her eyes, and she said, 'He's thirsty.' She was right. He went straight down to the water.\n\nI slept last night, and I didn't walk anywhere.", None, POOL="thirsty"),
    q("hale_dry", "A Dry Day", "sb_stormwarden", "stormbelt", 30, 2,
      "I've got it here in the log. It's the fourteenth, and at ten in the morning it stopped raining. It stopped for eleven minutes.\n\n"
      "Nobody knew what to do! We all came out. There was a man who'd been born in Rodhaven, he's thirty-one, and he looked at the ground and he asked me what was wrong with it, and it was his shadow. I've been working out the pressure ever since. It's going to do it again, and it's going to be longer, and I'd like every soul on the Breakwater out there to see it. We'll need the rocks clear. Everything with teeth's going to come up to have a look as well.",
      [kill("Glass-Back Crawler", 6, "stormbelt"), kill("Breakwater Eel", 6, "stormbelt")],
      "Bring something to sit on. I'm told that you sit on it, in the sun.",
      "We had nineteen minutes! There was a rainbow, and there was a panic.\n\nI took my coat off. I've had that coat on since I was posted here, and there was a shirt under it that I'd forgotten about, and it's *yellow*. I've put it all in the log. Under 'Remarks', I put, 'Warm.'", None, POOL="nineteen"),
    q("ovid_wheel", "Flour Out, Something Else In", "hbe_mill_caravan_master", "tarren_mill", 35, 1,
      "Flour out, reagents in, twice a month. I've done it for so long that the mules could go without me. Then last month they did. I'd slept right through. I ran two miles in my drawers, and they'd delivered it, and they were on their way home.\n\n"
      "So I've asked myself what I'm for. And I thought about young Davie, lying up there for a fortnight, wondering if anyone had noticed. There's people like that on every road, and I go past them with half a cart empty. I'm going to start stopping. It'll be bread, mostly, and letters. The highwaymen'll have it off me the first time if they think that I've gone gentle, so I'd like them to have a different idea in their heads before I set off.",
      [kill("Syndicate Prospector", 6, "western_hillsbrad"), kill("Hillsbrad Militiaman", 6, "western_hillsbrad")],
      "I've had it painted on the side. It says, 'If you're stuck, shout.'",
      "I got shouted at eleven times between here and the river. There was a man up a tree, and there was a woman having twins.\n\nI've called the mules Notice and Notice Again. It's a joke for Davie. He's coming on as my second.", None, POOL="shout"),
    q("bloodfang_tent", "It Wasn't Imps", "splintertree_grunt", "splintertree_post", 24, 1,
      "The mess tent came down. In the soup. I told Sergeant Krull that it was the wind.\n\n"
      "It was imps. It's always imps. They pulled the pegs out one at a time and they lined them up in order of size. But I'd been awake, see. I'd been awake and I'd watched them do it, and I didn't stop them, because the littlest one couldn't get his out, and he was trying so hard. I gave it a kick for him. Now I've got no pegs, and there's thirty grunts eating under a sheet. I know what you're going to say. Just get them back, will you?",
      [fetch("tent_hinge", 8), kill("Voidwalker Remnant", 4, "ashenvale_east")],
      "If you see a really little one, you could walk a bit slower.",
      "You've got all of them? That's the tent up, and the Sergeant's none the wiser.\n\nThere was one peg left outside my own flap this morning. It'd been polished. It had a bit of ribbon on it. I'm a grunt of the Horde. I've put it in my boot, and if you tell anybody, I'll fight you.", None, POOL="tentpeg"),
    q("daria_statues", "Stopping to Look", "sf_tunnel_warden", "stonefallen", 32, 1,
      "I tell everybody the same thing. Follow the smoke, and don't stop to look at the statues. I've said it to nine hundred people. It's good advice, because if you stop, you freeze.\n\n"
      "It thawed a bit on Sunday, and I thought that I'd have a look at one. Just the one. She's got a loaf under her arm. She's a giant, she's twelve feet tall, and she was carrying a loaf home, and it's got a *bite* out of it. I've done them all since. There's two of them arguing. There's an old man who's stopped to do up his boot. I'd been telling people not to look at them as if they were rocks. The stalkers sleep behind them, and I want to be able to walk a person round and introduce them.",
      [kill("Step Stalker", 6, "stonefallen"), kill("Stairwell Wraith", 6, "stonefallen")],
      "Wear two pairs of gloves. You'll want to touch the loaf, because everybody does.",
      "I took the first lot round this afternoon. It takes an hour. I've got names for them, they're only ones that I made up.\n\nSomebody'd put a scarf on the old man. And one of the children asked if the two who are arguing ever made it up, and I said, 'Look at their other hands.' They're holding on to each other, down where you'd never see it.", None, POOL="loafbite"),
    q("halric_letter", "Twenty Years of Not Writing", "rd_last_warden", "rootdark", 31, 2,
      "They know that I'm down here now. You told them. Aster came down on a rope with a pie in her teeth, and she shouted at me for an hour and a quarter.\n\n"
      "I thought that they'd want me to come up. I'd got my reasons all ready. She said, 'No, you daft old man, we want to come *down*.' There's four of them who want to be wardens. They've made their own staves. One's fourteen, and she's got better knots than I have. I can't have them in this hall with what's living in the mat, it was only ever me before, and I never minded being bitten.",
      [kill("Rootmat Crawler", 6, "rootdark"), boss("Broodkeeper Skrell", "rootdark")],
      "I've swept the floor. I found my other boot. It's been twenty years.",
      "I gave them the oath tonight. I had to stop in the middle of it. The last time that I heard it said by more than one voice, there were nine of us, and it rang off the roof.\n\nIt rang off the roof. I'm not the last of anything. I'll have to change the sign.", None, POOL="fourmore"),
    q("kasimir_shaft", "The Two Who Didn't", "rh_runaway", "rodhaven", 33, 2,
      "There were three of us in that shaft, and I'm the one who's here. Their names were Ngozi and Pete. I've told that story a lot, since you shut off the pump. People buy me a drink for it.\n\n"
      "I always stop at the part where I got out. I've never said the rest, so I'm saying it to you. I had hold of Pete's sleeve, and I let go of it. It was him or both of us, and he *knew*, and he pushed my hand off. He pushed it off. I've been telling people that I lost my grip. The galleries have drained out now. I'd like to go down and put something there with the right words on it, and the Yard's still got enforcers walking that level.",
      [kill("Press Yard Enforcer", 6, "stormbelt"), kill("Press Yard Overseer", 5, "stormbelt")],
      "I'm going in behind you. I won't get in your way. I know where the floor is.",
      "I cut it in the wall, right where the water was. 'Ngozi went first, to see if it was safe. Pete let go, so that I wouldn't have to.'\n\nI've been thinking that I ran away from there. I didn't, did I? I was *sent*.", None, POOL="sleeve"),
]

SPOTS, TOPICS, FIGHTS, BOSSES, TUNE, BOSS_TUNE = {}, {}, {}, {}, {}, {}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


#: three things each, and between the three there's something for the hitters, the casters and the healers or the tanks
def _three(lv, a, b, c):
    return (lv + 4, [a, b, c])


T, C, V, P = "of the Tiger", "of the Champion", "of the Sorcerer", "of the Prophet"
POOLS = {
    "greenhat": _three(7, ("Green Hat, Facing the Road", "head", P, _a("cloth"), H), ("Pruit's Stuffing Needle", "main_hand", T, _w("dagger"), A), ("Dead Man's Good Coat", "chest", C, _a("mail"), S)),
    "yearling": _three(10, ("Teacup Hoofprint", "neck", V, None, I), ("Balnir Stable Halter", "waist", T, _a("leather"), A), ("Swept-Yard Broom", "two_hand", C, _w("mace_2h"), S)),
    "tornear": _three(8, ("Torn Ear's Tuft", "back", T, _a("cloth"), A), ("Mark Underneath", "ring", C, None, S), ("Web Off the North Side", "hands", V, _a("cloth"), I)),
    "tilly": _three(9, ("Tilly, Six and a Half", "off_hand", P, None, H), ("Eleven Inches Taller", "legs", C, _a("mail"), S), ("Winch Girl's Wraps", "wrist", T, _a("leather"), A)),
    "goodaxe": _three(14, ("The Good Axe, Chipped", "two_hand", C, _w("axe_2h"), S), ("Silver Collar", "neck", V, None, I), ("Cutter's Best Boots", "feet", T, _a("leather"), A)),
    "legs": _three(12, ("Barge Leg, Left", "main_hand", C, _w("mace_1h"), S), ("Bring Your Own Straps", "waist", T, _a("leather"), A), ("The Chair Came Third", "off_hand", P, None, H)),
    "greenrail": _three(16, ("Berth Not Taken", "neck", T, None, A), ("Crane Operator's Gloves", "hands", C, _a("mail"), S), ("Last Bell Before Noon", "off_hand", P, None, H)),
    "redcap": _three(17, ("Cap Like a Beehive", "head", V, _a("cloth"), I), ("Sergeant's Soft Spot", "ring", P, None, H), ("Short Fuse", "main_hand", T, _w("dagger"), A)),
    "twolamps": _three(20, ("Second Lamp on the Strip", "off_hand", P, None, H), ("Order That Wasn't Given", "ring", C, None, S), ("Archer's Lowered Hand", "hands", T, _a("leather"), A)),
    "sixsilver": _three(17, ("Hundred and Ninth Name", "off_hand", V, None, I), ("Honest Purse", "waist", T, _a("leather"), A), ("Sashe's Kodo Hide", "legs", C, _a("mail"), S)),
    "oldcrab": _three(13, ("Good Bit of de Boat", "off_hand", C, _w("shield"), S), ("Hook He Took", "main_hand", T, _w("dagger"), A), ("Mean Little Eyestalk", "neck", V, None, I)),
    "bluebowl": _three(12, ("The Blue Bowl", "off_hand", P, None, H), ("Doorstop With a Light in It", "main_hand", C, _w("mace_1h"), S), ("Back Way In", "feet", T, _a("leather"), A)),
    "tallybroke": _three(18, ("Oar That Runs True", "two_hand", V, _w("staff"), I), ("Ring the Lake Owed", "ring", C, None, S), ("Ferryman's Rested Shoulder", "shoulder", T, _a("leather"), A)),
    "goatbell": _three(19, ("Bell You Could Put on a Goat", "neck", P, None, H), ("Hearthwarden's Tongs", "main_hand", C, _w("mace_1h"), S), ("Third House Along", "back", V, _a("cloth"), I)),
    "wheel": _three(23, ("Pound of Grease", "hands", C, _a("mail"), S), ("Ghost's Rolled Sleeve", "wrist", V, _a("cloth"), I), ("Haskell's Crowbar", "main_hand", T, _w("mace_1h"), A)),
    "buttonbox": _three(19, ("Bear With His Feet Up", "neck", P, None, H), ("Hinge Made From a Wolf", "wrist", T, _a("leather"), A), ("Commander's Only Button", "ring", C, None, S)),
    "frogs": _three(22, ("Breeze From Below", "back", T, _a("cloth"), A), ("A Long Way Down, Frogs", "neck", P, None, H), ("Stone Rolled Over It", "off_hand", C, _w("shield"), S)),
    "outofoil": _three(21, ("Out of Oil", "off_hand", V, None, I), ("Candle Held Low", "main_hand", P, _w("wand"), H), ("Cutter Captain's Wet Boots", "feet", C, _a("mail"), S)),
    "margaret": _three(21, ("A Margaret", "neck", P, None, H), ("Socks for Going Over Walls", "feet", T, _a("leather"), A), ("Only Twigs", "main_hand", V, _w("wand"), I)),
    "smudge": _three(19, ("Roof Blanket", "back", P, _a("cloth"), H), ("Lens for the Smudge", "off_hand", V, None, I), ("Lamp Post, Slightly Bent", "two_hand", C, _w("mace_2h"), S)),
    "honeyjar": _three(25, ("Jar as Big as Your Head", "off_hand", P, None, H), ("Bolt of Blue Wool", "back", T, _a("cloth"), A), ("Six Hundred Years of Not Crying", "head", C, _a("mail"), S)),
    "keel": _three(26, ("The Toy From the Bath", "ring", P, None, H), ("Pompous Figurehead", "off_hand", C, _w("shield"), S), ("Coracle Paddle", "two_hand", V, _w("staff"), I)),
    "shiftoff": _three(24, ("Tag With a Dent", "neck", C, None, S), ("Remember to Eat", "waist", T, _a("leather"), A), ("Chalk Off the Shaft", "main_hand", V, _w("wand"), I)),
    "swing": _three(28, ("Ninety Feet of the Best", "waist", T, _a("leather"), A), ("Reeve's Kicked-Off Shoes", "feet", V, _a("cloth"), I), ("The Sheep's Turn", "legs", C, _a("mail"), S)),
    "greenlamp": _three(27, ("The One That's for You", "off_hand", P, None, H), ("Glass Moss Lens", "neck", V, None, I), ("Stairs by Feel", "feet", T, _a("leather"), A)),
    "thirsty": _three(28, ("What the Foot Wanted", "feet", T, _a("leather"), A), ("Tavo's First Dream Off", "neck", P, None, H), ("Hand on the Print", "hands", C, _a("mail"), S)),
    "nineteen": _three(30, ("The Yellow Shirt", "chest", V, _a("cloth"), I), ("Somebody's Own Shadow", "back", T, _a("cloth"), A), ("Something to Sit On", "off_hand", C, _w("shield"), S)),
    "shout": _three(35, ("Notice Again's Bridle", "waist", T, _a("leather"), A), ("If You're Stuck, Shout", "neck", P, None, H), ("Wheel Spoke", "main_hand", C, _w("mace_1h"), S)),
    "tentpeg": _three(24, ("Peg With a Ribbon", "main_hand", T, _w("dagger"), A), ("Sheet Thirty Grunts Ate Under", "back", C, _a("cloth"), S), ("Lined Up by Size", "ring", V, None, I)),
    "loafbite": _three(32, ("Loaf With a Bite Out", "off_hand", C, _w("shield"), S), ("Two Pairs of Gloves", "hands", P, _a("cloth"), H), ("Old Man's Bootlace", "waist", T, _a("leather"), A)),
    "fourmore": _three(31, ("The Fourteen-Year-Old's Knot", "waist", C, _a("mail"), S), ("Halric's Other Boot", "feet", P, _a("cloth"), H), ("Homemade Stave", "two_hand", V, _w("staff"), I)),
    "sleeve": _three(33, ("Pete's Sleeve", "wrist", T, _a("leather"), A), ("Ngozi Went First", "neck", V, None, I), ("Pick That Cut the Words", "two_hand", C, _w("axe_2h"), S)),
}
