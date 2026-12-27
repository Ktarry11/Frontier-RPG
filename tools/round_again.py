"""Round again: thirty-nine more, everywhere from Deathknell to the Ashen Reach. The twentieth batch of the quests that only open with a prestige. Read by tools/build_climb_story.py.

WHAT THEY'RE ABOUT. Most of these people have got one thing that they always say. This is what happened to it.
"""
A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PLAIN = ("ra_isolde_cold", "ra_sima_far", "ra_ilarien_sealed", "ra_brek_thursday")          # who don't shorten things
PRE, FILE, HEAD = "ra_", "climb_round_again", "ROUND AGAIN"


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
    "gray_chip": ("Chip of Grey Crystal", "It's as dull as a tooth, until you breathe on it.", ["Dulled Crystal Elemental", "Brightvein Gnawer"]),
    "ivy_seed": ("Pod Off the Ivy", "It's ticking at you.", ["Sap-Mad Stag", "Mosshorn Elk"]),
    "case_card": ("Specimen Card", "It says what it is, and somebody's written 'sorry' on the back.", ["Glass-Skinned Specimen", "Botched Experiment"]),
    "noon_post": ("Line Post, Pulled Up", "There are four initials cut in it, all in the same family's hand.", ["Shade-Cutter", "One of His Dogs"]),
    "rod_cable": ("Length of Copper Cable", "Your teeth buzz if you hold it near them.", ["Glassborn", "Rod-Struck Elemental"]),
    "blank_page": ("Blank Codex Page", "It's been numbered already. Somebody was hopeful.", ["Amber Drone", "Crusted Digger"]),
    "rope_yarn": ("Yarn From a Dock Rope", "It's got tar on it, and sea, and a bit of somebody's hand.", ["Drownbell Deckhand", "Drownbell Powdermonkey"]),
    "gull_thimble": ("Thimble, Pecked", "It's far too small for a gull, and he'd worn it anyway.", ["Spit Scavenger Crab", "Bloodsail Swab"]),
    "signal_flag": ("Rag on a Stick", "They've knotted it twice, and then once, and then twice.", ["Galak Windcatcher", "Galak Outrider"]),
    "charter_seal": ("House Seal, Filed Smooth", "You can still feel the tree on it, if you use your thumb.", ["Levy Assessor", "Sun Road Legionary"]),
    "crawfish_trap": ("Crawfish Trap", "It's got a tin tag on it that says 'LANDRY, KEEP OFF'.", ["Creep Gator", "Wetlands Crocolisk"]),
    "drawer_bone": ("Bone the Size of Your Thumb", "It fits into another one, if you know which.", ["Ravasaur Runner", "Young Diemetradon"]),
    "plate_scrap": ("Offcut of Rune Plate", "The rune's wrong. Whoever cut it knew that it was wrong.", ["Loyalist Smelter", "Loyalist Slagcaller"]),
    "crew_tag": ("Ferry Crew Tag", "It's from the Likoni ferry, and it's been kept very clean.", ["Wreckpicker Murloc", "Bargebreaker Crab"]),
    "chart_strip": ("Strip of an Old Chart", "Whoever drew it had never been told what to call anything.", ["Stormscale Naga Raider", "Scourcoast Crab"]),
}

QUESTS = [
    q("kravel_kidding", "Even the Conversation", "razorhill_goblin_trader", "razor_hill", 8, 1,
      "I put up a sign. 'CONVERSATION, TWO COPPER.' It was a joke! I've made that joke to everybody who's ever stood where you're standing. Then a peon came up, a big fellow, and he put down two copper, and he looked at me, and he waited.\n\n"
      "I didn't know what to do. I'm a professional, so I conversed. We did forty minutes. He's got views on pigs. There were *six* of them out there this morning, and there's a line, and I'm making more on it than I do on axes. I've no time to go after my own stock. The Kolkar have been back through the crates.",
      [kill("Dustwind Jackal", 5, "valley_of_trials"), kill("Ashback Basilisk", 4, "valley_of_trials")],
      "That'll be free, that bit. I didn't think you'd want to pay for the asking.",
      "Did you see him leave? He was *whistling*. All I did was say, 'And how did that make the pig feel?'\n\nI've put the price down to one. Don't look at me like that. It's a volume business.", None, POOL="twocopper"),
    q("isolde_cold", "The Water's Cold", "dk_mourner_isolde", "deathknell", 5, 3,
      "The water is cold. It is always cold. I used to say that as though it were the water's fault.\n\nI have been sitting here since before you first came. I have been here every time. You go off up that road, and I think, well, that is that one gone, and then I look up. You are the only person who has come back. I do not know what it is that you're doing. I think that I would like to stand up. I have not tried it for a long time. If the bank were clear, I could walk along it, as far as the willow.",
      [kill("Drowned Wretch", 5, "deathknell"), kill("Plagued Stray", 5, "deathknell")],
      "Do not watch me do it. You may look at the willow.",
      "[She's under the tree. It's about forty paces. She has one hand flat on the trunk.]\n\nIt is a different bit of water, from here.\n\nIt's still cold. I put my hand in. But there is a fish in it, and I had been sitting forty paces away from a fish.", None, POOL="willow"),
    q("stirrat_gray", "What Isn't Coming Back", "sc_quarrymaster", "low_hoist", 16, 1,
      "The reader told me that the gray stuff won't come back. It's dead, he says, and you can't sell it, and you can't hang an island off it. So I've had it carted out and tipped, and there's a heap of it behind the bunkhouse as high as the roof.\n\n"
      "I went out there last night for a smoke, and I breathed on it. That's all I did. It went blue, for about as long as the breath lasted. I've not told the reader. I've not told the crews either, because they'd all be out there *breathing* on it, and I need them on the wall. Get me a bag of it from deeper down, from where it went first. I want to know if it's only cold.",
      [fetch("gray_chip", 8), kill("Fallen Anchor-Stone", 4, "south_shardcut")],
      "Keep it out of your pocket. I'd rather you didn't warm it up without me.",
      "I put it by the stove. That's my whole experiment. I'm a quarrymaster.\n\nIt's been going for six hours now. It's not bright. You couldn't sell it. But I've got a lamp on my desk that I don't have to feed, and I've asked the bunkhouse if anybody'd like one for by their bed.", None, POOL="grayglow"),
    q("sylvane_sorry", "She Said It Back", "lw_sylvane", "loftwood", 13, 2,
      "Halden told me that he was sorry, and I said that it was the kindest thing he'd said to me in a year. I've been thinking about that. I'd had my nose in the air, child. I never told him that I might've been wrong as well.\n\n"
      "I still think that the trees are how it mends! I only wonder if they know when to *stop*. I found a pod on the ivy yesterday, and it was ticking. He'd want to burn it, and I'd want to plant it. So I'm going to do a thing that I've never done, and put a dozen of them on the table between us, and open them up, the two of us, and look.",
      [fetch("ivy_seed", 7), kill("Canopy Lynx", 5, "gilded_canopy")],
      "Walk quickly if the ticking gets faster. I'm nearly sure that it's nothing.",
      "There was a tree in it, all folded up, with every one of its leaves on. And next to it there was a little pair of *shears*. I swear it to you. They were made of wood, and they opened and shut.\n\nNeither of us said a word. He's gone to make some tea. We've put that one in a pot on the windowsill, and we're both going to keep an eye on it.", None, POOL="littleshears"),
    q("oduya_patients", "Case Twelve's Next of Kin", "ls_physician", "lowstair", 18, 1,
      "I had a student in here with a cut hand, and he told me that he'd been bitten by an exhibit. I said, 'Which one?' and he told me the number. Nobody down there's got a name, they've got a number. I'm a doctor. I don't treat *numbers*.\n\n"
      "They made those poor things in jars and they left the jars open. Some of them are past being talked to. But there's a card on every case that says what went into it, and if I had the cards, then I'd know what was hurting them, and I could mix something. I won't cure them. I could take the edge off. I've done it on a ward in Lagos with a lot less.",
      [fetch("case_card", 8), kill("Escaped Homunculus", 4, "lenswold")],
      "If it bites you, come straight to me, and don't tell the Provost.",
      "Look at the back of this one, where it says 'sorry'. And here, look, this one says 'sorry' too. It's all the same hand. There was somebody going round after hours with a pencil.\n\nI've left bowls out, in the gardens, along the wall. They were all empty this morning, and they'd been stacked.", None, POOL="stackedbowls", requires_quests=["lzx_acid_burns"]),
    q("folake_arm", "The Arm That Aches", "cr_mender", "coffer_ring", 21, 2,
      "I came out of the sky with a broken arm. It set a bit crooked, because I did it myself. It aches when somebody's about to fall.\n\n"
      "I don't know why I'm telling you, you'll think I've been at the ether. But it started up on Sunday, and I went and stood on the rocks where they'd found me, and twenty minutes later there was a boy. He came down like a leaf. He's from Ibadan! He went to the same *school*. It's going again now. It's bad, it's right up in the shoulder. There'll be more than one, and the harpies have worked out where to wait.",
      [kill("Wrack Harpy", 6, "coffer_ring"), kill("Nesting Thunderbeak", 5, "coffer_ring")],
      "You catch the ones who scream. I'll do the quiet ones.",
      "That's four, and there's not a bone broken. They're all in blankets, asking what day it is. I told them that it's always the first question, and that it's never the one you want answered.\n\nIt's stopped aching. I could play the piano. I can't play the piano.", None, POOL="crookedarm"),
    q("grint_wet", "The Wettest Silver in the Valley", "hbw_mine_overseer", "western_hillsbrad", 25, 1,
      "There's money in that water. I don't mean *under* it. An old woman washed her knees in the overflow, and she danced at a wedding. I've had forty people up here with buckets since. They'd pay anything! Azurelode was the richest seam in the valley, and now it's the only one that's good for your joints.\n\n"
      "I was all set to put a fence round it. Then I thought about Ashlan, stood at that Face with the water up to his chest, because there was a quota. And I put the fence back in the shed. So it's free. I'm a ruined man. All I want is for the kobolds to quit bathing in it, they leave a ring.",
      [kill("Kobold Tunneler", 6, "western_hillsbrad"), kill("Azurelode Kobold", 5, "western_hillsbrad")],
      "If your knees have been troubling you, then mind you stand in it on the way back.",
      "I've put up benches. I've put up a peg for coats. There's a brass plate, it's only small, and it says 'A. Silvervein, Overseer', and under that it says, 'Come up when you like.'\n\nSomebody left a silver piece on the bench. I didn't ask for it! I've used it to buy a second bench.", None, POOL="goodknees"),
    q("tohanu_garden", "A Garden All of Stone", "lsh_keeper", "long_shadow", 27, 2,
      "I wrote to the buyer. You'll recall that he's an old man, and he'd got a garden in Ratchet, and it was all stone. He'd paid somebody to cut him a bit of shade. I wrote to him that it was a hundred and twelve years of my family that he'd bought, and that it didn't belong to anybody.\n\n"
      "He came here and he walked it. He's eighty, and he came the whole way with a stick, to say that he was sorry, and he'd got a sunburn like a tomato. I sat him down in the edge of it. He didn't say anything for an hour. He's asked if he could do some work. I'm going to have him put the old posts back in, they've all been pulled up for the dogs to chew on.",
      [fetch("noon_post", 8), kill("Noon Vulture", 5, "long_shadow")],
      "They've got initials on them. Mine are the ones that slope.",
      "He's done eleven. He's got no idea how you hold a mallet. When he'd finished the last one, he asked me what the letters were, and I told him who they all were, and he took out a little knife and he looked at me.\n\nI said, 'Go on, then.' He's put his at the very bottom, where the grass'll cover it.", None, POOL="slopedletters"),
    q("tohana_spring", "In the Spring", "sr_spirit_walker", "sun_rock_retreat", 32, 1,
      "I said that I would go up in the spring and tell the eldest what you did. It's spring now. I've gone as far as the second bend.\n\n"
      "I'm not a brave woman. Spirits I can manage, I've known them all my life, and they don't throw rocks. The harpies have built all along the path where it narrows, and they've got a clutch, so they're worse than usual. I've got something for the mountain in this bag. It's not anything holy. It's a pebble. My son found it, and he says that it looks like the mountain, and that it might be lonely.",
      [kill("Windshear Harpy", 6, "stonetalon_east"), kill("Windshear Wind Witch", 5, "stonetalon_east")],
      "Leave the nest be, if you can. It'll be their spring as well.",
      "I told it everything. I did your voice, I hope that you don't mind.\n\nI put the pebble down on the top, and I'd only gone a few steps when I felt it settle. You know how somebody asleep will close their hand, if you put your finger in it? It was like that. I'll have to tell him that he was right.", None, POOL="pebble"),
    q("elin_thirteen", "The Thirteenth Rod", "rh_rodmaster", "rodhaven", 33, 2,
      "Every rod's got a cable, and every cable goes into the rock, and I know where every one of them goes. There's twelve of them. I've drawn it for the apprentices, it's on the wall.\n\n"
      "Last night one of them asked me what the *other* one was for. There's a thirteenth. It's behind the bathhouse, it's thin, and it's old, and it goes up and up, and the cable off it doesn't go into the rock at all. It goes along under the street and into the back of the school. I followed it with a lamp. It comes out at a bell. It's just a little hand bell. Somebody'd wired it up, so that a storm would call the children in. It's been broken for sixty years, and I want it to ring.",
      [fetch("rod_cable", 7), kill("Rod Forest Thunderbird", 5, "stormbelt")],
      "Copper, mind, and not the shiny sort. The shiny sort's got brass in it.",
      "Did you hear that? It went *ding*! You could hear it all down the hill.\n\nThey came in at a run, and they were soaked, and there wasn't one of them who knew why they were running. I've added it to the drawing. I've had to draw it very small, so it looks as if I'd always known.", None, POOL="thirteenth"),
    q("ilarien_sealed", "An Entry That Will Not Close", "kb_codex_master", "kaels_bastion", 40, 5,
      "I sealed your entry. I told you what it would cost me. A sealed entry cannot be amended.\n\nThis morning it was open on my desk. The seal was whole. The page was not. There is a line on it, underneath my last one, and it is in my hand, and I did not write it. It says, 'And then came back.' I have eleven thousand entries, and not one of them has ever *corrected* me. I shall need a new volume. I shall need paper that is used to surprises. The deep drones down in the Tallows line their cells with old pages, and I am told that some of ours got down there.",
      [fetch("blank_page", 8), kill("Soot Curl", 5, "tallows")],
      "I am not alarmed. I would simply prefer not to be alone with it, so please do hurry.",
      "They are numbered. Someone numbered them, and left them blank. I think that it was the first Codex-Master. I think that he had somebody like you.\n\nI have ruled one line across the top, and I have put your name, and I have left it at that. I am not going to seal this one. I find that I would rather like to know what it says next.", None, POOL="nextline"),
    q("sennarath_shelf", "The Shelf of Things He Was Wrong About", "uc_scholar", "undercity", 33, 2,
      "I keep a shelf for the things that I was wrong about. Every scholar ought to. It's behind that curtain, and I don't show it to visitors. It was half a shelf, when you first knew me.\n\n"
      "I've been wrong about gnomes, and I've been wrong about cheese. I've got a whole volume on why nobody would ever come back up that lift a second time, and here you are, spoiling it. I'd like to be wrong about one more thing. I've written down that the Mosshide can't read. I've had it in print for thirty years. And a trader's told me that there's one who sits on a stump, up in the north fen, with a book held the right way up. I'm too old to go. Clear me a path, and I'll send a boy with a primer.",
      [kill("Mosshide Mystic", 5, "wetlands_north"), kill("Fen Mosquito Swarm", 6, "wetlands_north")],
      "If you should see him, don't disturb him. I'd be livid if somebody disturbed me.",
      "The boy left it on the stump, and he hid. It was gone by the evening. This was there instead.\n\n[It's a drawing, in mud, on the back of a page. There's a gnoll, and a book, and there's a small thin person with a curtain behind him, looking round the edge of it.]\n\nI'll need a longer shelf.", None, POOL="wrongshelf"),
    q("torgun_hard", "Remember That When It Gets Hard", "org_elder_2", "orgrimmar", 31, 1,
      "'Remember that when it gets hard.' I've said that to four hundred recruits. I say it, and they thump their chests, and off they go. A girl stopped last week and asked me, 'Remember *what*, Elder? I wasn't there.'\n\n"
      "She's quite right! I've been handing out the end of a story to people who never got the start. So I'm going to tell it properly, from the boats, and it's going to take me nine nights, and it's got songs in it. We've always done it outside, with a fire, up at the old lookout in the Needles. The Galak have been using it. I want it back for nine nights, and after that they can share it.",
      [kill("Galak Wrangler", 6, "southern_thousand_needles"), kill("Galak Windcatcher", 5, "southern_thousand_needles")],
      "I'll need some honey for my throat. That isn't your job, I'm only thinking out loud.",
      "We got to the third night. I'd reached the part with the storm, and I stopped to drink, and a voice at the back said, 'No, Elder, it was the *left* oar.' She'd got it off her great-grandmother.\n\nI've never been so glad to be corrected. I made her stand up and do the rest of it. She was dreadful. She'll be better than I am.", None, POOL="leftoar"),
    q("voren_remember", "What It's For", "org_enchanter", "orgrimmar", 57, 2,
      "'Bring me a blade and I'll make it remember what it's for.' That's my line. It's on the sign. A man brought me one yesterday, and I put my hands on it, and it already knew.\n\n"
      "It was a bread knife. It was the most certain object I've ever held in my life. I've been doing swords for thirty years, and I tell you, there's not one of them that's ever been *sure*. They've all got a question in them. I gave it back to him, and I didn't charge. Now I've got to find out if it's the steel or the bread. I'd like some plain iron that's never been asked to do anything, and there's elementals in Azshara that are full of it.",
      [kill("Forlorn Doomguard", 4, "central_azshara"), kill("Eldarath Construct", 6, "central_azshara")],
      "Don't fight with any of it on the way home. I need it to have no opinions.",
      "It's the bread. I made two the same, and I gave one to a butcher and I gave one to a baker, and a week later I held them both, and I had to sit down.\n\nI'm changing the sign. It's going to say, 'Bring me a blade, and tell me what you'd like it to be for.' It's going to cost me a fortune in paint.", None, POOL="breadknife"),
    q("maeve_attitude", "A Bad Attitude", "uc_enchanter", "undercity", 32, 1,
      "'Bring me your best blade and a bad attitude. I'll improve one of the two.' Everybody always laughs. A young man came down here on Tuesday, and he hadn't got a blade. He'd only got the other thing.\n\n"
      "He'd been dead for a week and he was furious. He kicked my bucket. I said, 'I can't do anything with that, dear, it isn't silver,' and he sat on the floor and he told me about it for three hours. And do you know, I *did* improve it? I've had nine more in since. I've run out of buckets. What I could do with is a few troll charms, the little cross-looking ones with the tongues out. They hold a bad temper beautifully. You put it in, and you hang it on the wall.",
      [kill("Witherbark Berserker", 6, "arathi_central"), kill("Witherbark Venomweaver", 5, "arathi_central")],
      "If you've got one of your own that you'd like to leave with me, there's a hook by the door.",
      "Those are perfect. Look at that one's face! That one's mine. That's four years of being called 'the late Miss Dunmoor'.\n\nThe young man's come to work for me. He does the buckets. He still kicks them, but he's got a feel for which.", None, POOL="tongueout"),
    q("brek_thursday", "Until About Thursday", "bootybay_dockmaster", "booty_bay", 41, 1,
      "I told you that the tide was bought. I told you that it was paid up until about Thursday, and that somebody would have to buy it again.\n\nNobody came to do it. I stood out there on the Thursday, waiting for it to go. It did not go. It has been six weeks. I do not like it. I have been in this trade for thirty years, and nothing that stays when it is not paid for has ever been good news. I went out to the end of the middle pier and I asked it what it wanted. A crab threw a boot at me. I would like fewer pirates between me and the end of that conversation.",
      [kill("Bloodsail Cannoneer", 6, "southern_stranglethorn"), kill("Saltscale Reaver", 5, "southern_stranglethorn")],
      "I will be on the middle pier. Everybody wants the middle one, and it appears that includes the sea.",
      "I asked it again, with nobody shooting. It came up over my shoes, and it went back, and it had left me the *other* boot.\n\nThey are my size. I have been standing on that pier in shoes with holes in them for eleven years. I do not know what I have done to deserve it. I am wearing them. I have not thanked it, because that is not what this is.", None, POOL="otherboot"),
    q("fen_gull", "The Gull With the Thimble", "bootybay_quay_bookie", "booty_bay", 57, 3,
      "He's back, and you know who I mean. He landed on my board at noon, and he's got gray round the beak now, and he looked at the odds, and he looked at me. He'd not got his thimble on. He held up his foot.\n\n"
      "I've had a lot of men stand there who'd lost everything. I know that look. I don't know who takes a thimble off a gull, but there's crabs on that spit that'll take anything that shines, and there's swabs who'd do it for a laugh. I'm offering evens that you don't find it. I'm offering it to *him*, too, and he's put down a fish.",
      [fetch("gull_thimble", 6), kill("Saltscale Salvager", 5, "southern_stranglethorn")],
      "Bring me every one that you find. He'll know it, because he's particular.",
      "It was the fourth one. He put his foot in it, and he stood up straight, and I saluted. I'm not ashamed. There were hats coming off all down the quay.\n\nHe took his winnings in fish. Then he drew me something, on the board, with his beak, in the chalk. It's an X. I've covered it over with a cloth. I'll give you a hundred to one that you can guess what I'm doing on my day off.", None, POOL="pecked"),
    q("wick_hands", "Hands", "stw_doctor", "steamwheedle_port", 43, 1,
      "A dock does that to people. A rope goes, or a load swings. I've set the same fingers so often that I know some of them better than I know the faces.\n\n"
      "I did something foolish, and I bought myself a rope. I wanted to see what they see. I sat up with it, and I unpicked it, and there's one yarn in every rope that's a different color. It's a red one. It's right in the middle. It shows through when the rest has worn to nothing. That's a *warning*, that is, some ropemaker put it there on purpose, and nobody on this dock has ever been told. I'd like a boxful, off old ropes, from ships where it was missed. I'm going to nail it up where they clock in.",
      [fetch("rope_yarn", 9), kill("Gadgetzan Scrapjaw", 4, "northern_tanaris")],
      "Look for the red. If you can see the red, then don't stand under it.",
      "They read it with their fingers, going past. I watched them. Every one of them put up a hand and touched it, like a doorpost.\n\nThere's been nobody in here since Monday. I've cleaned everything. I cleaned it again. It's a terrible thing for a surgeon to say, but I hope that it lasts until I've died of boredom.", None, POOL="redyarn"),
    q("senna_fifth", "The Fifth Berth", "stw_harbourmaster", "steamwheedle_port", 44, 3,
      "Four berths, and I've been turning ships away since the second winter. They wanted me to cut two more out of the rock, and I said what it would cost, and it went on like that.\n\n"
      "There's a ship outside that I can't turn away. She doesn't ask. She's been standing off the bar for three nights, with her lamps lit, and she isn't in any book. On the fourth night I sent a boat, and the boat came back, and the man said that there's nobody on her. There's a table laid, and there's a card on the table, and it says 'Steamwheedle, berth five'. I haven't got a berth five. I've got a cove, though, with a bell in it that nobody's claimed. I want the deckhands out of there. I believe I'm meant to have a berth five.",
      [kill("Drownbell Deckhand", 6, "northern_tanaris"), kill("Drownbell Powdermonkey", 6, "northern_tanaris")],
      "I'm not a superstitious woman. I've simply never seen anybody spell 'Steamwheedle' right the first time.",
      "She came in by herself, on no wind at all, and she tied up. I put a number on the post.\n\nThere was a second card on the table in the morning. I've got it here. It says, 'Thank you. We'd like it for the winter, please, if it's free.' I looked in the book, and it's free. I've put them down as 'party of several'.", None, POOL="berthfive"),
    q("sima_far", "Three Days Out", "fw_lookout", "freewind_post", 32, 1,
      "I can see weather three days out. I cannot see home, and I have tried. I have told everybody that for three years.\n\nThe ones on the rim signal to each other. I found that out through you. I had been writing them up as weather. So I have been watching properly, with a book, and I can nearly read it. It goes twice, and then once, and then twice. They do it at sundown. I believe it means 'here'. I would like to say it back. I will need a flag of theirs, so that I do not do it with an accent.",
      [fetch("signal_flag", 6), kill("Thermal Vulture", 5, "southern_thousand_needles")],
      "I have been practising with a spoon. I did not want to say the wrong thing.",
      "I stood on the rail at sundown, and I said it. Twice, and once, and twice.\n\nThere was nothing for a long time. Then it came back, and then it came back again, from further off, and then again, all along the rim to the west, until it was too small for me. There is only one thing that way. I have been looking for home for three years, and I never thought to *ask*.", None, POOL="twiceonce"),
    q("coralie_west", "As Long as It Isn't West", "wr_skymaster", "wardenrise", 41, 2,
      "I'll fly you anywhere, as long as it isn't west. I've been saying that for so long that the skiffs have started to list. I had a lad of seventeen ask me why, and I said, 'There's a war on,' and he said, 'Yes, but what's *there*?'\n\n"
      "I used to know. I learned to fly out there, over the spires. There's an updraft on the far side of the third one, and if you get it right, it'll put you down as soft as an egg on a little green shelf with a spring on it. I used to eat my lunch there. I want to go and see if it's still there. I'll go up at dawn, and I won't be long, and I'd be glad if there weren't any archers awake.",
      [kill("Veyr Wind-Archer", 6, "veyrward_march"), kill("Raptor War-Bird", 5, "veyrward_march")],
      "If the Commander asks, I'm testing a rudder.",
      "It's still there. It's still *green*.\n\nThere was somebody on it. She was a Veyr, about my age, with her boots off and a sandwich. We looked at each other. I'd got an egg. I'd say that we were both testing a rudder. We've left it that I get Tuesdays.", None, POOL="greenshelf"),
    q("merriweather_blank", "The House With No Seal", "ad_archivist", "ardenhall", 22, 1,
      "Every house on the Sun Road's got a seal, and I keep the record. There's a page in it that's got a name, and it's got a date, and where the seal should be there's only a mark where one was taken off.\n\n"
      "I'd never asked. One doesn't, about a page like that. But I had a tinker's widow in here with her pans, and she put a ring down on my desk to sign with, out of habit, and it had been filed quite smooth, and I turned it to the light and there was a tree on it. She's got no idea. She thinks that it's a thing her grandfather won at cards. There'll be more like her. The Assessors confiscate anything that's round. I'd like to have a look at what's in their pockets, before I say something to an old lady that I can't take back.",
      [fetch("charter_seal", 7), kill("Checkpoint Construct", 4, "crownlands")],
      "They were struck off for feeding people. I looked it up. It was the year of the bad wheat.",
      "That's five of them, all filed, all with the tree. There was a whole family scattered up and down that road, selling pans.\n\nI told her. She thought about it. She said, 'Have I got to stop doing the pans?' I said that there was a seat on the council. She said that she'd bring some for the kitchen, then, because she'd seen that kitchen.", None, POOL="panseller"),
    q("talvani_short", "Where the Falls Are Short", "lb_elder", "mossroof", 45, 2,
      "I stay here, where the boughs are wide and the falls are short. I've said that to every young one who's ever stopped to say hello to me on their way up. It sounds like wisdom. I'm afraid of heights, mon. I always was. I led four hundred people up a *tree*.\n\n"
      "I've been thinking of telling them. There's a boy of nine who won't go on the lift, and they laugh at him, and he comes and sits with me. He thinks that he's the only one. I'm going to go on that lift with him. It'll be in front of everybody. I'd be obliged if there was nothing on the outside of it with teeth, because I'm going to have my eyes shut, and I'll believe anything that I hear.",
      [kill("Sap-Drunk Silverback", 5, "lower_boughs"), kill("Glimmerwing Moth", 6, "lower_boughs")],
      "Don't you tell me how high it is. The boy's already told me.",
      "We screamed the whole way up. I've never heard such a noise. We came out at the top, and there was the war chief and all of his officers, standing there, and I said, 'I'm frightened of heights. I always have been.' And it went very quiet.\n\nThen the war chief put his hand up. And then there were about thirty of them.", None, POOL="handsup"),
    q("ambrose_traps", "Landry, Keep Off", "mh_old_ambrose", "menethil_harbor", 58, 1,
      "This is Terrebonne Parish, and I'll fight anybody who says different. I've been saying that for three years. Yesterday I was out in the pirogue, way up past the last of my markers, and I found one of my traps. I never set a trap up there, cher.\n\n"
      "It's my daddy's. It's got his tag on it. It's got the *dent*. I left that trap in the shed in Montegut, the day that I left. So either I've been right this whole time, or else there's a piece of home that's still coming through, a trap at a time, and I'm not going to sleep until I know. There's gators sitting on the rest of them. They're not Lafourche gators, either, they've got no manners.",
      [fetch("crawfish_trap", 8), kill("Fen Creeper", 5, "wetlands_north")],
      "You see a porch, you holler. There ought to be a porch.",
      "There's eight of them. That's every trap he had. There's crawfish in them, too, good ones. That dwarf from Lafourche has gone for some potatoes.\n\nThere wasn't a porch, huh? That's all right. It was a long line of traps, and he always ran it the same way, and he'd always start at the far end and work home. I'm going to leave a lamp on.", None, POOL="farend"),
    q("rakka_stare", "Mostly Watching Them Stare", "mh_grunt", "menethil_harbor", 34, 1,
      "The envoy talks and I watch his back. In this town that means I watch people look at me. There's a dwarf at the end of the pier who's been doing it since the day that I got here. He doesn't blink. I thought that he wanted to fight.\n\n"
      "He came up yesterday. I put my hand on my axe. He said, 'Is that a Thunder Ridge edge on that? Only I've been trying to see it for two years.' He'd been staring at my *axe*. He's a smith. He was too shy to say. Now he wants to show me his. I said I'd bring something to test them on. There are gnolls in the north fen that've been throwing rocks at the fishermen, and I'd like to be able to say that I've cleared a bit of ground for it.",
      [kill("Mosshide Gnoll", 6, "wetlands_north"), kill("Bluegill Tidehunter", 5, "wetlands_north")],
      "Is there something that you bring to a dwarf's house? I'm bringing an onion.",
      "His is better. I told him so. He went as red as a brick.\n\nHe's going to put his edge on mine, and I'm going to show his boy how to throw it. I was two years in this town, thinking that everybody hated me. I went and stared back at a few of the others today, to see what they wanted. One of them wanted to know where I got my boots.", None, POOL="onion"),
    q("dellwyn_fourth", "Receipt of Four", "hammerfall_apothecary", "hammerfall", 39, 1,
      "I've written four reports, and the Undercity had acknowledged receipt of three. This morning I had a letter. 'We acknowledge receipt of your fourth.' That's all it says. It's taken them two years.\n\n"
      "I turned it over. Somebody'd put on the back of it, in pencil, 'Is it still in the mere? Is it all right? From a clerk.' I'd written four reports on whether that thing was dangerous, and not one person had ever asked me if it was *all right*. So I went and looked, and it isn't. It's thin, and there's crawlers at it, and it keeps going back down to that warm gallery, and there's diggers in there with candles.",
      [kill("Mere Crawler", 6, "arathi_central"), kill("Drywhisker Digger", 6, "arathi_central")],
      "It's shy, so you won't see it. You'll see a ripple that's going the wrong way.",
      "It's eating again. I left it some eels. It took one, and it left me a pearl, and I believe that it thinks we're trading.\n\nI've written a fifth. It's to the clerk. I put, 'It's better, thank you. It likes eels. How are you?' I've no idea how long that'll take. I've asked it to be marked as urgent.", None, POOL="fifthreport"),
    q("nayeli_nine", "The Other Nine", "moj_elder_nayeli", "camp_mojache", 46, 3,
      "I say nine names every night. I've done it for years. I start with my brother, and I finish with a girl called Winu, who was six, and who'd got a blue bead in her hair.\n\n"
      "There was a trader through here last week from the coast, and he'd got a young woman with him to do the talking. I sold her a blanket. She'd be about the right age. She'd a blue bead in her *ear*. I didn't say anything. I've been a fool before, I've run up to a good many strangers. But I've asked where they're camped, it's in the south woods, and I'm going to walk down there with a pot of soup, like you would to any neighbor. I'd be glad of a quiet road. I'm not as steady as I was.",
      [kill("Grimtotem Bonecaller", 5, "high_wilderness"), kill("Longtooth Runner", 6, "high_wilderness")],
      "I'm only taking them some soup. If I say that enough, then I'll be able to do it.",
      "It wasn't her.\n\nHer name's Sena, she's from the Barrens. She'd never heard of a Winu. I must've looked bad, because she sat me down and she ate the soup and she asked me about her, and I told her everything. I'd never told anybody what she was *like*, I'd only said the name.\n\nShe rode out this morning. She'd taken the bead out of her ear, and she'd left it with the pot. I say nine names every night. Last night, one of them was laughing.", None, POOL="bluebead"),
    q("falk_drawer", "The Last Drawer", "rfg_ferrante", "marshals_refuge", 55, 1,
      "Thirty years of pieces the size of my thumb. I've got the drawers here. They came with me, don't ask me why, I'd have thought that they'd send my mother's piano. There's one that I've never been able to do. It's drawer forty. It's a hand, or it's a foot, and there's a bone in it that doesn't belong to anything that ever lived.\n\n"
      "I showed it to Torwa. He scratched his ear and he said, 'That's a runner, that is. She's got a stone in her toe.' She'd got a *stone* in her *toe*! For sixty-six million years I, well, not me personally. I want to do it properly. I want to see one limp. The young ones pick them up on the gravel, they'll have dropped a few, and you'll need to be quick, because of the gorillas.",
      [fetch("drawer_bone", 8), kill("Lakkari Gorilla", 4, "lakkari_basin")],
      "If one of them's got a stone in her foot, take it out. Somebody ought to have.",
      "It goes there, and that goes there. And that's the stone.\n\n[She closes the drawer, and she rests her hand on the front of it.]\n\nFinished. I always thought I'd be sad. There's a runner outside my window every morning, she's got a bit of a hop. I'm going to go out there with a pair of tweezers and a chicken.", None, POOL="drawerforty"),
    q("hagra_wrong", "The Rune That's Wrong", "tp_thane", "thorium_point", 55, 2,
      "Three hundred years, my clan forged for the Firelord, and every plate that left our hands was perfect. I've said that with pride and I've said it with shame. It turns out that it's not even true.\n\n"
      "I had an old offcut on the anvil, and the rune was wrong. It wasn't a slip. It was wrong by a hair, on purpose, by somebody with a very steady hand. It'd have looked fine to a priest. It'd have held for a hundred years, and then on some particular morning it'd have *let go*. I looked at the next one. I think that there was a Coalbeard down there who was sabotaging him, one plate at a time, for the whole of her life, and never told a soul. I want to know which of us it was.",
      [fetch("plate_scrap", 9), kill("Firesworn Guard", 5, "cauldron")],
      "Look for a little tail on the bottom stroke. I can't stop seeing it now.",
      "It's all of them. I laid them out by year, and it's a different hand each time, and they've all got the tail. It was handed down. There's three hundred years of them, mother to daughter, and mine died before she could've told me.\n\nThe last one's no good at all. It's a child's. She's gone over it four times. That'd be my own first plate, that would, and she stood behind me, and she held my wrist, and I thought that she was *correcting* me.", None, POOL="littletail"),
    q("cal_river", "A River Guide With a River", "kg_river_guide", "kargath", 43, 1,
      "I had a dream about Lava Falls. That's a rapid, that's the big one. I woke up with my feet braced. And I lay there, and I could still hear it, man. I got up and I followed it in my socks, about a mile and a half, and there's a *river*.\n\n"
      "It's six inches wide. It comes up out of a crack below the wash, and it goes about forty feet, and it goes back down. It's got a little eddy. It's got a hole you could lose a cork in. I've been running corks on it all week. I'm the only river guide in the Badlands and I'm fully booked. I've got four kids and an orc. But there's a canyon cat that drinks there, and scorpids, and I run a safe trip.",
      [kill("Wash Scorpid", 6, "badlands_south"), kill("Ridge Huntress", 5, "badlands_south")],
      "You've got to sign the waiver. It's a rock. You put your thumb on it.",
      "So the orc's cork got hung up in the hole, right? It's going round and round, and he's down on his hands and knees going, 'HIGH SIDE, HIGH SIDE, EVERYBODY!' He'd only heard me say it the once.\n\nIt's eight inches this morning. I measured it. I'm not saying anything. I'm just going to start carving a paddle.", None, POOL="corks"),
    q("imani_ferry", "Everybody Who Was Aboard", "ts_landing_medic", "tempest_shallows", 55, 1,
      "I send the names out with every boat. I've been doing it since you brought me those papers. Juma Otieno, second engineer, of Kisumu. I've written that one so many times that my hand does it when I'm asleep.\n\n"
      "A boat came in this morning, and there was a reply. It's not from Juma. It's from a cook on a salvage barge, and she says that there's a man who does her engine, and he'll not say where he's from. But he whistles, and she's written down the tune. I read music. It's what the Likoni ferry's horn plays. It's *exactly* that. I want to send him something that'll be proof. The crew had tags, and the murlocs have got them, they like the brass.",
      [fetch("crew_tag", 7), kill("Shallows Snapper", 4, "tempest_shallows")],
      "It's three notes, and then a long one. If you hear anybody whistling it, for God's sake run.",
      "It's this one. 'OTIENO J., 2ND ENG.' I polished it, and I put it in the bag, and I didn't write anything. I couldn't think of what you'd say.\n\nThe barge came in at four. I was on the crate, I was doing somebody's stitches. I heard it before I saw it, three notes and then a long one, and I'm afraid I left that poor man with the needle in.", None, POOL="threenotes"),
    q("mizzi_names", "Whoever Drew It First", "ar_coast_surveyor", "the_ashen_reach", 57, 2,
      "I said that somebody was sailing this coast long before us. I've found their *chart*. There's bits of it, it's on some kind of skin. The naga have been using it to wrap fish.\n\n"
      "And here's what gets me, it's better than mine! I've lost two boats on the Tooth, and it's there, clear as you like, with a little drawing of a man falling over. They've put something by every rock. There's one with a face going 'ooh'. There's one that's got a pair of hands clapping. I've been calling them Hazard One and Hazard Two. I'd like the rest of it. If I'm going to put my name on a chart of this place, then I want to know what it was called by somebody who *liked* it.",
      [fetch("chart_strip", 8), kill("Steamvent Ooze", 5, "ashen_reach")],
      "Don't unroll it too fast. It's old, and it smells of haddock.",
      "It goes all the way round. And there, right at the end, where you'd come back in to harbor, look, there's all the little people standing on the beach. They've got their arms up.\n\nI've thrown mine out. I'm copying this one. I've had a row with the office, they say that you can't have a hazard called Clapping Hands. I said that they'd be welcome to come out here and call it something else to its face.", None, POOL="clappinghands"),
    q("layla_check", "The Guest Who Never Checked Out", "tl_innkeeper", "talrendis_landing", 59, 1,
      "We've got a guest who hasn't checked out, up in room six. My brother gave him the key, he says, it was an elf, very pale, very nice manners, he'd got no luggage. That was in the spring. The bed's never slept in. The key's on the hook every morning, and there's sand on the floor.\n\n"
      "I went up there last night. I thought, right, he owes me for four months. There was nobody there, but the window was open, and there was a little pile of coins on the sill, and they're a *thousand* years old. He's been paying! It's every night. He only wants a room that's got a view. I looked out to see what he's looking at. It's the old promenade. There's people still walking about down there, and I think that he's waiting for one of them to look up.",
      [kill("Court Tormented", 6, "east_azshara"), kill("Court Sentinel", 5, "east_azshara")],
      "I've changed the sheets anyway. You've got to keep standards up.",
      "There were two sets of sand on the floor this morning.\n\nThe key was on the hook, and there was a note under it. My brother read it out to me, he's good with the old writing. It says, 'Thank you for the room. She'd thought that I had gone in without her.' I'm not going to let it again, not for a while. I'll just leave the window open.", None, POOL="roomsix"),
    q("caelin_list", "The One Thing on Both Lists", "tl_conclave_archivist", "talrendis_landing", 57, 2,
      "I catalogue everything that comes out of the ground. The orcs do it as well, and we compare, and we argue. We've agreed on *nothing* in three years. They've got four hundred and six swords down as 'big knife'.\n\n"
      "On Friday we got to item nine hundred. I read out, 'A child's shoe.' And Grashka on the other side of the table read out, 'A child's shoe.' And we both of us stopped. It's the only thing that's ever been on both of the lists in the same words. Neither of us wanted to go on to nine hundred and one. We've decided to look for the other one. It's not science. We've each written down that it's science.",
      [kill("Ravencrest Shade", 6, "west_azshara"), kill("Haldarr Trickster", 5, "west_azshara")],
      "It's the left that we've got. It's about as long as your finger.",
      "We dug for eleven hours, both crews, in the rain, with lamps, and nobody argued. We didn't find it.\n\nOne of the orcs made one. He's got hands like spades, and he sat up all night, and he'd matched the stitching. We've put them in the case together. I said to Grashka, 'What do we call it?' She said, 'A pair.' I've written that down.", None, POOL="apair"),
    q("odile_swim", "Swimming in This One", "wpl_pf_chaplain", "bulwark", 54, 1,
      "I said that I didn't think I'd ever swim in this one. We had a lake at home, and I swam in it every summer, and I've walked round the edge of Darrowmere for three years with my shoes on.\n\n"
      "Ser Aldren told me that they used to have a race. It was from the jetty to the island, on the longest day, the whole town, and the priest always lost. They've been lying at the bottom of it for so long now, and nobody's ever gone in for the *fun* of it. I'm the priest. I've borrowed a costume from Lakshmi, it's got a frill. I'll be about forty minutes. I'd be grateful if whatever's got its eye on the jetty could be persuaded to look somewhere else.",
      [kill("Andorhal Skeleton", 6, "western_plaguelands_south"), kill("Plague-Ridden Wolf", 6, "western_plaguelands_south")],
      "Hold my shoes. And hold my hat. If I'm not to be seen in this, then you'll have to look at a tree.",
      "It was *freezing* in there! I'd got halfway, and I had a cramp, and I thought, well, Odile, this was stupid. And there was something under my hand. It was only for a moment. It was just like when you're learning, and somebody puts their palm flat beneath you.\n\nI lost, of course. There was nobody else in it, and I came in last. Ser Aldren says that it was a very good race.", None, POOL="frill"),
    q("lakshmi_table", "Nobody Goes Hungry", "wpl_pf_innkeeper", "bulwark", 53, 2,
      "I've got the Order's kitchen, and the Forsaken have got the beds. We've been behind the same wall for three years, and I've never cooked for them. They don't eat, you see. Everybody told me that. I'd wave, and they'd wave.\n\n"
      "One of them's been standing outside my window every evening at six. He doesn't come in. I asked him what I could get him, and he was so embarrassed. He said, 'Nothing, ma'am. It's the *smell*. It's the onions. I had a wife.' So I'm going to do it properly. I'm going to put a big table out in the yard, and I'm going to cook for forty people who can't eat a thing, and it's going to be all cardamom. It'll bring down every hungry thing in those fields, I should think.",
      [kill("Dalson's Ghoul", 6, "western_plaguelands_south"), kill("Diseased Black Bear", 5, "western_plaguelands_south")],
      "Is it unkind? I lay awake over it. I've decided that it'd be a lot more unkind to shut the window.",
      "They sat there for three hours, with their eyes shut. There were spoons. The High Executor was next to a farm boy, and she said, 'Plums.' It was all that she said. She'd got her hand over her mouth.\n\nOur lot ate it afterward. I've been asked for it every week, and they've each put in for what they'd like. There's one who only wants toast, a bit burned.", None, POOL="cardamom"),
    q("grumhall_cousins", "You're Late", "es_timbermaw_elder", "emerald_sanctuary", 53, 2,
      "We remember when the Deadwood were our cousins. I said to you that we'd like to remember it with them. It's a good line. I've said it at a lot of meetings.\n\n"
      "I went and did it. I didn't take anybody. I went and stood at the edge of their camp at noon, with a fish in each hand, and I shouted my great-aunt's name. She'd married one. There was a lot of growling. Then an old sow came out, with a stick, and she hit me with it, and she said, '*You're late.*' She's my cousin Burra! She's over ninety. She's kept the place at the table. I'm bringing eleven of us on Sunday. They live very near those mad ones in the ruins, and I'd like us to arrive with all of our fish.",
      [kill("Ruin Prowler", 6, "south_felwood"), kill("Greywood Nightsaber", 6, "south_felwood")],
      "She said to bring the good salt. I don't know which one that is. I'm bringing all of them.",
      "It was the wrong salt.\n\nWe were there for two days. There was a fight, and there was a wedding, or it might have been the same thing, I'd had some of the honey. She showed me the table. There's a paw mark in it for every one of us who left. Mine's there, from when I was two. She made me put my hand in it, and it went in as far as the wrist.", None, POOL="wrongsalt", requires_quests=["fw_hides_for_trading"]),
    q("thornclaw_manners", "Mind Your Manners", "fn_timbermaw_guard", "north_felwood", 55, 1,
      "'Mind your manners up there.' I say it to everybody. I've said it to you every time you've been through. I'd like to ask you something. How did they *do*? I stand here, and people go in, and they come out of the other end of the mountain, and I never find out.\n\n"
      "I've got a list of things that I'd like to know. Did the elf ever take off his hat? Did the one with the goat get the goat through? I had a girl in the winter who was crying, and I let her in without saying it at all, and I've thought about her every day. I want to go up there and ask. It's a day there and a day back. I've never left the door. You could keep it for me, couldn't you, for two days? It's mostly the satyrs.",
      [kill("Jadefire Felsworn", 6, "north_felwood"), kill("Jadefire Rogue", 6, "north_felwood")],
      "You stand there. You put your feet like that. If it's a nice person, then you say the thing about manners.",
      "The goat got through! It's living in the hall. It's got a rug.\n\nShe's all right. She's in the kitchens, and she's fat, and she laughs. She remembered me. She said that I was the first one who hadn't told her how to behave.\n\nDid you have anybody? What did you say to them? That's not bad. I might use that.", None, POOL="thegoat"),
    q("vigdis_roof", "The Roof's Answer", "oh_geomancer", "onyxhollow", 53, 2,
      "I listen to the roof for the Thane. I've got the thickness now, thanks to that surveyor, and I've got how fast it's going, and I did the sum. I've done it nine times. It's four hundred years. I went and told him, and we had a drink.\n\n"
      "Then I went back up to have a listen, for once, without wanting anything. I only lay there. And there's a rhythm to it. I'd always filtered it out! It's somebody's *feet*. It's somebody walking about in the desert up there, and stopping, and there's a tap. It's the surveyor with her hammer. She's knocking on it at the same time every day, just the once, like you'd knock on a neighbor's wall. I'd like to knock back. I'll need the good hammer, and I'll need the bats out of the dome.",
      [kill("Strand Bat", 6, "black_strand"), kill("Castout Digger", 5, "black_strand")],
      "What if it isn't a knock? What if she's only testing the rock? I'll feel such a fool.",
      "I gave it one good clear one, and I waited. There was nothing for about as long as it takes to be embarrassed.\n\nThen it went *knock, knock*. And then it went mad! She must have been jumping up and down. I've got sand in my hair.\n\nWe do it at noon now. It's just the once. It means, 'Still here?' And you do it back.", None, POOL="stillhere"),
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
    "twocopper": _three(8, ("Two Copper's Worth", "ring", P, None, H), ("How Did the Pig Feel?", "head", V, _a("cloth"), I), ("Volume Discount", "waist", T, _a("leather"), A)),
    "willow": _three(5, ("Forty Paces to the Willow", "feet", P, _a("cloth"), H), ("Mourner's Dry Shawl", "back", V, _a("cloth"), I), ("Willow Switch", "main_hand", T, _w("dagger"), A)),
    "grayglow": _three(16, ("Bunkhouse Night-Light", "off_hand", P, None, H), ("Only Cold", "neck", V, None, I), ("Quarrymaster's Whole Experiment", "main_hand", C, _w("mace_1h"), S)),
    "littleshears": _three(13, ("Little Wooden Shears", "main_hand", T, _w("dagger"), A), ("Tree, All Folded Up", "off_hand", P, None, H), ("Bark the Two of Them Agreed On", "chest", C, _a("mail"), S)),
    "stackedbowls": _three(18, ("Stacked Bowls", "off_hand", P, None, H), ("Sorry, in Pencil", "neck", V, None, I), ("Case Twelve's Latch", "wrist", C, _a("mail"), S)),
    "crookedarm": _three(21, ("Set a Bit Crooked", "wrist", P, _a("cloth"), H), ("Like a Leaf", "back", T, _a("cloth"), A), ("Caught the One Who Screamed", "chest", C, _a("mail"), S)),
    "goodknees": _three(25, ("Good for the Joints", "legs", T, _a("leather"), A), ("Peg for Your Coat", "main_hand", V, _w("wand"), I), ("The Second Bench", "two_hand", C, _w("mace_2h"), S)),
    "slopedletters": _three(27, ("Knife for the Very Bottom", "main_hand", T, _w("dagger"), A), ("Sunburn Like a Tomato", "head", V, _a("cloth"), I), ("Hundred and Thirteenth Post", "two_hand", C, _w("mace_2h"), S)),
    "pebble": _three(32, ("Pebble That Looks Like It", "neck", P, None, H), ("Second Bend Boots", "feet", T, _a("leather"), A), ("The Mountain's Closed Hand", "hands", C, _a("mail"), S)),
    "thirteenth": _three(33, ("School Bell, Wired", "off_hand", P, None, H), ("Copper, Not the Shiny Sort", "wrist", C, _a("mail"), S), ("Very Small Thirteenth", "main_hand", V, _w("wand"), I)),
    "nextline": _three(40, ("And Then Came Back", "off_hand", V, None, I), ("Seal That Didn't Hold", "ring", C, None, S), ("Paper Used to Surprises", "back", P, _a("cloth"), H)),
    "wrongshelf": _three(33, ("Wrong About Cheese", "off_hand", V, None, I), ("Drawing in Mud", "neck", P, None, H), ("Fen Boy's Hiding Hat", "head", T, _a("leather"), A)),
    "leftoar": _three(31, ("The Left Oar", "two_hand", C, _w("mace_2h"), S), ("Honey for the Third Night", "neck", P, None, H), ("Girl at the Back's Cloak", "back", T, _a("cloth"), A)),
    "breadknife": _three(57, ("Bread Knife, Quite Certain", "main_hand", T, _w("dagger"), A), ("Iron With No Opinions", "chest", C, _a("plate"), S), ("Pot of Expensive Paint", "off_hand", V, None, I)),
    "tongueout": _three(32, ("Charm With Its Tongue Out", "neck", V, None, I), ("The Bucket He Kicked", "head", C, _a("mail"), S), ("Hook by the Door", "main_hand", T, _w("dagger"), A)),
    "otherboot": _three(41, ("The Other Boot", "feet", C, _a("mail"), S), ("Tide That Stayed", "back", P, _a("cloth"), H), ("Middle Pier Splinter", "main_hand", V, _w("wand"), I)),
    "pecked": _three(57, ("Pecked Thimble", "ring", T, None, A), ("Salute From a Gull", "hands", C, _a("plate"), S), ("X in Chalk", "off_hand", V, None, I)),
    "redyarn": _three(43, ("The Red Yarn", "wrist", P, _a("cloth"), H), ("Surgeon's Third Cleaning", "hands", V, _a("cloth"), I), ("Rope With Years Left in It", "waist", T, _a("leather"), A)),
    "berthfive": _three(44, ("Card for Berth Five", "off_hand", V, None, I), ("Party of Several", "ring", P, None, H), ("Post With a Number On", "two_hand", C, _w("mace_2h"), S)),
    "twiceonce": _three(32, ("Twice, and Once, and Twice", "two_hand", V, _w("staff"), I), ("Practice Spoon", "main_hand", T, _w("dagger"), A), ("Answer From Further Off", "neck", P, None, H)),
    "greenshelf": _three(41, ("Egg, Put Down Softly", "neck", P, None, H), ("Rudder Being Tested", "off_hand", C, _w("shield"), S), ("Tuesdays on the Green Shelf", "feet", T, _a("leather"), A)),
    "panseller": _three(22, ("Ring With a Tree On It", "ring", P, None, H), ("Council Kitchen Pan", "off_hand", C, _w("shield"), S), ("Year of the Bad Wheat", "off_hand", V, None, I)),
    "handsup": _three(45, ("About Thirty Hands", "hands", C, _a("mail"), S), ("Eyes Shut", "head", V, _a("cloth"), I), ("Boy of Nine's Grip", "ring", P, None, H)),
    "farend": _three(58, ("Lamp for the Far End", "off_hand", P, None, H), ("Daddy's Tin Tag", "neck", T, None, A), ("Pirogue Pole", "two_hand", V, _w("staff"), I)),
    "onion": _three(34, ("Something You Bring to a Dwarf", "neck", P, None, H), ("Better Edge", "main_hand", C, _w("axe_1h"), S), ("Where I Got My Boots", "feet", T, _a("leather"), A)),
    "fifthreport": _three(39, ("Marked as Urgent", "off_hand", V, None, I), ("Pearl for an Eel", "ring", P, None, H), ("Mere-Crawler Shell", "shoulder", C, _a("mail"), S)),
    "bluebead": _three(46, ("Blue Bead", "neck", P, None, H), ("Only Some Soup", "off_hand", C, _w("shield"), S), ("Neighbor's Blanket", "back", T, _a("cloth"), A)),
    "drawerforty": _three(55, ("Stone in Her Toe", "ring", T, None, A), ("Tweezers and a Chicken", "main_hand", V, _w("wand"), I), ("Drawer Forty's Handle", "waist", C, _a("mail"), S)),
    "littletail": _three(55, ("My Own First Plate", "chest", C, _a("plate"), S), ("Held Your Wrist", "wrist", P, _a("cloth"), H), ("Wrong by a Hair", "main_hand", T, _w("dagger"), A)),
    "corks": _three(43, ("The Orc's Cork", "neck", C, None, S), ("Paddle, Just in Case", "two_hand", V, _w("staff"), I), ("Socks for a Mile and a Half", "feet", T, _a("leather"), A)),
    "threenotes": _three(55, ("Three Notes and a Long One", "neck", P, None, H), ("Second Engineer's Gloves", "hands", C, _a("mail"), S), ("Needle, Left In", "main_hand", T, _w("dagger"), A)),
    "clappinghands": _three(57, ("Clapping Hands", "hands", T, _a("leather"), A), ("Chart That Smells of Haddock", "off_hand", V, None, I), ("Hazard One, Renamed", "off_hand", C, _w("shield"), S)),
    "roomsix": _three(59, ("Key to Room Six", "neck", V, None, I), ("Two Sets of Sand", "feet", T, _a("leather"), A), ("Changed the Sheets Anyway", "chest", P, _a("cloth"), H)),
    "apair": _three(57, ("A Pair", "feet", P, _a("cloth"), H), ("Big Knife, Item Four Hundred", "main_hand", C, _w("sword_1h"), S), ("Same Words on Both Lists", "off_hand", V, None, I)),
    "frill": _three(54, ("Costume With a Frill", "chest", P, _a("cloth"), H), ("Palm Flat Beneath You", "ring", V, None, I), ("Jetty Plank", "off_hand", C, _w("shield"), S)),
    "cardamom": _three(53, ("It's the Onions", "neck", P, None, H), ("Spoon for Somebody Who Can't", "main_hand", V, _w("wand"), I), ("Place Next to a Farm Boy", "legs", C, _a("mail"), S)),
    "wrongsalt": _three(53, ("Burra's Stick", "two_hand", V, _w("staff"), I), ("Fish in Each Hand", "hands", T, _a("leather"), A), ("In as Far as the Wrist", "wrist", C, _a("mail"), S)),
    "thegoat": _three(55, ("The Goat's Rug", "back", P, _a("cloth"), H), ("Put Your Feet Like That", "feet", C, _a("mail"), S), ("Not Bad, I Might Use That", "ring", T, None, A)),
    "stillhere": _three(53, ("Still Here?", "main_hand", C, _w("mace_1h"), S), ("Sand in Your Hair", "head", V, _a("cloth"), I), ("Noon Knock", "ring", P, None, H)),
}
