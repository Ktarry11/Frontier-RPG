"""Salt roads: the sky, the odd places and the sea, for somebody who's come round again. The sixteenth batch of the quests that only open with a prestige. Read by tools/build_climb_story.py.

WHAT THEY'RE ABOUT. All of these people had something put right for them, once. This is what they've done with it. It's mostly small: somebody goes skating, somebody mends a roof, and somebody learns a second word.
"""
A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PLAIN = ("sa_broken_left_words",)          # the unjoined one doesn't use contractions
PRE, FILE, HEAD = "sa_", "climb_salt_roads", "SALT ROADS"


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
    "survey_pin": ("Bent Survey Pin", "It was straight when it went in.", ["Overloaded Construct", "Scrap-Walker"]),
    "warden_link": ("Splinter of the First Anchor", "It hums when you hold it out over the edge.", ["Chain-Wind Elemental", "Overflow Elemental"]),
    "sheet_music": ("Page of a Tune With No End", "Somebody's written 'keep going' at the bottom of it.", ["Hush-Boy Wrecker", "Gull Who Can't Stand the Tune"]),
    "old_wish": ("Penny With a Wish Still On", "It's heavier than a penny ought to be.", ["Wish to Be a Bit Taller", "Wants His Penny Back"]),
    "small_fire": ("Coal in a Cupped Hand", "It doesn't burn you. It only wants putting down somewhere.", ["One Who Puts Them Out", "Soldier, Let Go"]),
    "splint": ("Splint the Size of a Door", "There's a joke written on the inside of it.", ["Orderly on the Long Shift", "Brace That Walks Its Rounds"]),
    "good_slate": ("Good Slate", "It rings when you knock on it.", ["Slate That Slid", "Stone-Thief in a Wet Coat"]),
    "warm_flake": ("Flake That Won't Melt", "You can see a very small street in it.", ["Loose Snowflake", "Draft Through the Crack"]),
    "coal_sack": ("Sack of Stolen Coal", "It's got the Steward's stamp on it.", ["Coal Thief", "Coal Thief Firestarter"]),
    "upside_seed": ("Seed That Falls Up", "You've got to keep it in a pocket with a flap.", ["Red Squirrel With Opinions", "Hart With Leaves On"]),
    "lamp_glass": ("Lamp Chimney, Not Cracked", "It's the first one that you've found.", ["Garden Sorting Drone", "Gallery Keeper"]),
    "wet_sandal": ("One Sandal", "It's the left. It's always the left.", ["Sandals, Worn Through", "Macaque With Your Staff"]),
    "salt_block": ("Cone of Clean Salt", "It's been licked, but only the once.", ["Dune Addax", "Roof Scuttler"]),
    "rhyme_egg": ("Warm Pebble, Warmer Than It Should Be", "You could swear that it turned over.", ["Plume Cinder", "Ridge Pterrordax"]),
    "word_shell": ("Shell With a Word in It", "The word's 'hello'. You can't tell who it's to.", ["Street Neighbour", "Row Spitter"]),
    "toni_chalk": ("Stub of Blue Chalk", "It's been carried a good long way in somebody's sock.", ["Splitstone Cart-Robber", "Splitstone Lookout"]),
    "clock_spring": ("Very Small Spring", "It's off something that used to sing.", ["Tin Soldier, Wound Up", "Mouse With a List"]),
    "driftwood": ("Bit of Somebody's Boat", "It's painted yellow on the one side.", ["Barnacled Lurker", "Spur Crab"]),
    "sea_glass": ("Bead of Trench Glass", "It's got a light in it, and it's not a reflection.", ["Trench Hagfish", "Drowned Thrall"]),
    "bell_rivet": ("Rivet With Tooth Marks", "Something's been trying to pull it out.", ["Holdfast Crawler", "Silt Eel"]),
}

QUESTS = [
    # ------------------------------------------------------------------------------------------------ the sky
    q("bartosz_level", "Three Degrees", "af_tilt_surveyor", "keelstone", 53, 1,
      "It was four degrees, and climbing. I measured it every morning. On Wednesday I measured it and I got three and a half, and I threw the instrument across the room, because it's a good instrument and I thought that it'd died. I went and picked it up, and I said that I was sorry, and I measured it again.\n\n"
      "It's down to three. It's *coming back*. I've not told anybody. I've been the man who says that the island's falling over, and I've been doing it for so long that they've stopped asking me to parties. I need to be very sure of this. My pins have been pulled up all along the west side, the machines think that they're litter. Get me my pins, and I'll know by tomorrow whether I'm a fool.",
      [fetch("survey_pin", 8), kill("Garden Repair-Drone", 5, "anchorfields")],
      "If I'm wrong about it, then we never had this talk.",
      "It's two and three quarters. I've checked it with a bowl of soup.\n\nI went into the inn and I stood on a chair and I said, 'I've got news about the tilt,' and they all groaned. Then I told them. A woman who I've never spoken to picked me up off the floor.", None, POOL="tilt"),
    q("ebbe_ending", "A New Ending", "af_old_warden", "keelstone", 54, 2,
      "I said that I'd rather not add a new ending. I've had that story word for word from my grandfather, and it always stops at the same place. 'And it fell, and there was dust.' You don't change it. That's the whole point of a story like that.\n\n"
      "My granddaughter's seven. I told it to her last night, and I got to the dust, and she said, 'And then what?' Well, I opened my mouth to tell her that there wasn't any more. And I thought about the First Anchor, and about who went up there. So I'd like to give her a bit of the chain to hold while I tell her the rest. There's splinters of it blowing about in the wind. You'll have to catch the wind first.",
      [fetch("warden_link", 7), kill("Shelfrunner Hare", 4, "anchorfields")],
      "How would you like to be described? I've put you down as tall.",
      "'And it fell, and there was dust. And then somebody came up the road.' That's how it goes on. She made me do it four times.\n\nShe told it to her doll this morning. She'd got every word, only in hers you've got a horse.", None, POOL="ending"),
    q("gale_other_knee", "The Other Knee", "slk_gale", "slack_tide", 45, 2,
      "It's my *other* knee. I've got the one that does rain, and I've had it for sixty years, and I know it like my own mother. The other one's never said a word. Well, it went off on Sunday night like somebody'd let a cat loose in it.\n\n"
      "I don't know what it's for! I've been writing it down. It isn't rain, and it isn't snow. It goes when that big gull comes over, and it goes when somebody's lying. It went off something terrible when I walked down past the pens. The sheep have been shrinking again, and there's soil that's got up and gone for a stroll. I think that it's a knee for things being where they shouldn't. Go and put a few of them right for me, and I'll sit here with my foot up and I'll tell you if it eases.",
      [kill("Walking Topsoil", 6, "slack_tide"), kill("Tide-Line Scavenger", 5, "slack_tide")],
      "Shout when you've done one. I'll shout back.",
      "Oh, that's better. That went off one at a time, like buttons.\n\nI've worked it out, you know. It went again when you came in at the gate. You're not from anywhere near here, are you, my love? It's all right. It doesn't hurt. It's more of a tickle.", None, POOL="otherknee"),
    q("osric_launch", "Launching Her", "slk_reeve", "slack_tide", 45, 3,
      "She's got her bell. I hung it on her bow myself, and I stood back, and I thought, that's forty years' work, and there she sits, and she's never been wet. She's got a family of ducks in her.\n\n"
      "I've asked everybody. There's nineteen of us who could push, and it's only two hundred yards, and the tide's in on Friday. My father laid that keel. He used to say that a boat that's never been launched is a shed. I've moved the ducks. There's rays lying all along the slip where the water used to be, and they don't care to be stepped over, and old Barnacle-Back's sat himself down right at the bottom of it.",
      [kill("Beached Ray", 7, "slack_tide"), boss("Old Barnacle-Back", "slack_tide")],
      "I've got a bottle for the bow. It's only elderflower, but it's what there was.",
      "She *floated*, bless her! I don't know why I'm surprised. She went down that slip like she'd been leaning on the door.\n\nI rang it. I rang it when she was in, and I'd got hold of the rope, and I found that I didn't mind letting go of it. The ducks have come back, they're following her round.", None, POOL="launch"),
    q("skezz_lights", "All Four Barges", "cw_harbourmaster", "cinderwharf", 57, 1,
      "I lost four barges the season that I met you. I've not lost one since, and it's making me twitch. Every night I stand on that wharf and I count them in, and they *all come in*, and I go to bed and I lie there. I've bitten my nails down to the elbow.\n\n"
      "You know what it is, I've never had a quiet season. I don't know what one looks like. So I've sent for some paint. I'm going to do the bollards. I thought that I might do them all yellow. But there's still a few of those Hive reavers coming up out of the sand by the landing, the pilots don't mention it, they only sort of hurry. You'd be doing me a kindness.",
      [kill("Hive Reaver", 5, "black_strand"), kill("Hive Swarmer", 6, "black_strand")],
      "Do you think yellow? Priya says yellow. She says that it's good for claims.",
      "Every pilot I've got walked off his boat tonight. They *walked*, I tell you. There was one of them who'd got his hands in his pockets.\n\nI've done nine bollards. I got some on my hat. I slept right through, and I dreamed about a duck.", None, POOL="bollard"),
    q("priya_good_luck", "A Form for Good Luck", "cw_claims_clerk", "cinderwharf", 57, 2,
      "I assess losses. I've got a form for bad luck, and I've got a form for bad seamanship, and there's a third one that's for acts of dragons. Last month a pilot came to my window, and he said that he'd like to report that his boat *hadn't* sunk. It ought to have. He'd gone straight over the Last Lurker in the dark, and it'd looked up at him, and it had gone back to sleep.\n\n"
      "He wanted it written down somewhere. I hadn't got a form for that, so I made one. I've had sixty of them since. People are queuing. I'd rather not have to see him at the other window, though, so would you take the Lurker off my books? And there's trampling going on in the gloomcaps that's bringing the road down.",
      [boss("The Last Lurker", "black_strand"), kill("Gloomcap Trampler", 5, "black_strand")],
      "Take a form with you. You'd be surprised at what you'd put.",
      "Did you fill it in? Let me see. 'I went down there, and I came back.' Yes, that's what most of them say.\n\nI do still think about that container ship, you know. I'd filed it under losses. I got it out last night, and I moved it over to the other drawer. I'm here, aren't I?", None, POOL="goodluck"),
    q("lloyd_barley", "The First Loaf", "sf_rime_farmer", "stonefallen", 34, 1,
      "I cut it! It was the barley that froze where it stood, the night that the Breath came. I'd been looking at it out of my window for years, all in its rows. I took a scythe to it on Monday, and it rang like a drawer full of spoons, and I brought it in and I put it by the fire, and it *thawed*. It's good barley. It's four years old, and it's as sweet as you like.\n\n"
      "There's enough for one loaf each, for everybody. We've got an oven, and we've got a miller. We haven't got any coal. The Steward counts it out by the lump, and it's gone missing, sacks and sacks of it, and I'm not going to ask her for more. She'd give it to me, that's the trouble. She'd give me her own.",
      [fetch("coal_sack", 7), kill("Furrow Shardling", 5, "stonefallen")],
      "You can smell it already, can't you? No, neither can I. I keep on thinking that I can.",
      "Well, there it is. It hasn't risen. It's about the weight of a boot.\n\nI gave the Steward the first slice. She put butter on it, and she stood there chewing, and she looked out at the snow. She said, 'That's summer, that is.' She had to go off and see to something.", None, POOL="loaf"),
    q("ingrid_ration", "Steward Halvorsen's Day Off", "kw_steward", "kindlewatch", 34, 3,
      "I'm the one who decides who gets coal. I've done it every morning for four winters. I know who's got a baby, and who's got a cough, and who'll tell me that they're fine when they're not. I've never got it wrong. I've not slept past four, either.\n\n"
      "They had a meeting without me. They've told me that I'm having a day off, and that Gethin's doing the coal. I said no, and they'd hidden my boots. So I'm going skating. There's a frozen tarn up there past the terraces, I've looked at it every day and I've wanted to, and I've never said. There's a lynx that dens beside it, and the wraiths come down at noon. I don't suppose that you'd go up first?",
      [kill("Snowdrift Lynx", 5, "stonefallen"), kill("Breath Wraith", 6, "stonefallen")],
      "I used to be good. I was nine, but I was good.",
      "I fell over eleven times! I've got a bruise here that's the shape of Norway.\n\nGethin gave everybody the same. He couldn't stand to choose. So they all brought some back, and they left it on my step, and there's more there now than there was when I started.", None, POOL="skates"),
    q("femi_wednesday", "Sick on Wednesdays", "upd_postie", "underbough", 33, 1,
      "I do Hillsbrad on Mondays, I do here on Tuesdays, and I'm sick on Wednesdays. I had a think about it. It isn't the going down, and it isn't the coming back up, it's the *turning over* in the middle. If there was something to hold on to at the halfway, I'd be a new man.\n\n"
      "Wilhelmina's got an idea, and it's a daft one. She says that you want a tree. You plant one down here with a seed that falls up, and one up there with a seed that falls down, and they'll meet. I could go hand over hand! It'd take thirty years. I've done nineteen of them, what's thirty? The squirrels have got the seeds. They know that they've got them, too, you want to see their faces.",
      [fetch("upside_seed", 8), kill("Root That Wants a Hand", 4, "underbough")],
      "Keep them in a pocket with a flap. I lost four that way, they're probably in Brill.",
      "I put the one in this morning, and I had to hold it down with my foot. I'll do the other on Monday.\n\nI've written it a letter. It's for whoever's doing the round when they meet. I said, 'Hold on here, and shut your eyes, and count to four.'", None, POOL="halfwaytree"),
    q("wilhelmina_flat", "A Very Flat Field", "upd_gardener", "underbough", 34, 2,
      "They're having a do for me. I'm eighty-seven on Saturday, and the committee would like to know what I want. I said that I'd got everything, and I'd like to be left alone. Then I lay awake, and I thought, that isn't true, you old fibber. I want to sit in a flat field.\n\n"
      "I was born in one. It hadn't got anything in it. You could see your own mother coming from three miles off. There's hardly a level yard left in this whole wood, and what's left has got moles in it. They come up from underneath, or they come *down*, I never know what you're meant to call it. If you could keep them quiet for an afternoon, and see to that hill that walked off, because it's gone and sat down in the only flat bit that there was.",
      [kill("Sky Mole", 7, "underbough"), boss("The Hill That Walked Off", "underbough")],
      "I don't want any speeches. You can tell them that I said so.",
      "It was as flat as a plate. I had a chair, and a cup of tea, and I sat there and I looked at nothing for three hours.\n\nThey'd all hidden behind the trees, in case I wanted anything. I could see every one of them. I didn't let on. It was the nicest birthday that I've ever had.", None, POOL="flatfield"),
    # ------------------------------------------------------------------------------------------------ the odd places
    q("elspeth_slow", "Something Slow", "wav_fiddle", "under_the_wave", 37, 1,
      "It's so *quiet*. I didn't touch my fiddle for a month. I sat on my step and I listened to the shutters. Then I started to miss it. It wasn't that tune, I'd sooner eat the bow. I thought that I'd like to play something slow.\n\n"
      "I don't know anything slow! I've been playing the one jig since I was nineteen. I asked Barnaby and he only looked at me. But there was all sorts of music on those ships, before the sea got hold of it, and it's washed up. The wrecker lads have got it, they're using it to light their pipes. If you could find me the pages with the big round notes on, the ones with nothing in the middle, then those are the slow ones.",
      [fetch("sheet_music", 8), kill("Tide-Hound Off the Lead", 4, "under_the_wave")],
      "I might not be any good at it. It's a different elbow.",
      "Hush for a minute, and listen to this one.\n\nThere, and you can hear all the way down to the bottom of it, can't you? There was a couple stopped on the front, and they weren't dancing. They'd only got hold of each other's sleeves. I'm never going to play anything fast again until Thursday.", None, POOL="slowtune"),
    q("barnaby_wrong", "A Wrong Note", "wav_squeeze", "under_the_wave", 37, 2,
      "I played a wrong note. It was the first one in my life. I was doing the evening bit, nobody'd asked me to, I do it because I like it now, and my thumb slipped, and out it came. Everybody stopped where they were. I thought that they were going to throw something.\n\n"
      "Old Elspeth said, 'Do that again.' So I did it on purpose! It was *horrible*. It was lovely. I've been trying them all out since, and there's hundreds of them, there's one down here at the end that sounds like a goat in a well. I'd never have known. Only it's got the crabs worked up. They'd learned the old one, and they're very set in their ways, and there's a dozen of them out there on the sand clacking at me in three-four.",
      [kill("Crab in Three-Four Time", 7, "under_the_wave"), kill("Drip Off the Wave", 5, "under_the_wave")],
      "Come back at eight. I'm going to do the goat one.",
      "They clapped, all of them. They didn't clap in *time*, either. It was all over the place. I've never heard anything like it.\n\nThe sea did it too, did you notice? About a minute after. It came up the beach, and it went 'glonk'.", None, POOL="wrongnote"),
    q("philippa_leftover", "The Wishes Nobody Came Back For", "wsh_warden", "sunken_queen", 23, 1,
      "There's a drawer. I don't show people the drawer. It's for the ones that had already come true, before they got down here. You'd be amazed at how many there are! Somebody throws in a penny for it to stop raining, and it stops, and they walk off home, and there's the wish still lying at the bottom with nothing to do.\n\n"
      "I can't put them with the others. They only mope. I thought that I'd give them back, so that somebody could have another go with them. I've got a list of the town. There's one little lad who wished to be taller, and he's six foot three now, he's a drayman. The rest of them have got loose, and they're up and down the shaft asking everybody if they'd like anything.",
      [fetch("old_wish", 7), kill("Green on the Copper", 5, "sunken_queen")],
      "Don't put one in your pocket by mistake. You'll be ever so lucky, and you'll hate it.",
      "I took the drayman his. He looked at it, and he laughed, and he said that he didn't need it. Then he stood on his toes, and he got a kitten down out of a gutter for somebody, and he gave the penny to *her*.\n\nWell, now I've got to start another drawer.", None, POOL="drawer"),
    q("jem_rung", "The Four Hundredth Rung", "wsh_rope", "sunken_queen", 23, 2,
      "The ladder's been a great success. We get thirty a day. They come down, they have a cup of tea with Philippa, and they go up again and they tell everybody that it's not a bit like falling. There's only the one thing the matter with it. I've never been up it.\n\n"
      "People ask me. They say, 'What's it like at the top, Jem?' I say, 'It's lovely.' I've been on this rope for eleven years, and I went on it straight from a wish, I'd wished for a job with a view. Well, I'm going up on Sunday. I've told everybody, so I've got to. There's ponies on the landings, or they're nearly ponies. They're no trouble on the flat. You don't want to meet one on a ladder.",
      [kill("Nearly a Pony", 6, "sunken_queen"), kill("Wish That It'd Stop Raining", 5, "sunken_queen")],
      "If I'm not back by supper, it's because I've stopped to look at something.",
      "There's a *market*. There's a man up there who sells nothing but buttons. I bought a bun. I leaned over the edge of the well, and I looked down, and it went all dark at the bottom, and I thought, that's me doing that.\n\nI came back. It's my job, isn't it? I've a view of the whole thing now, though.", None, POOL="rung"),
    q("ishaan_four", "The Empty Ring on the Chart", "wbw_mayor", "nadir", 39, 1,
      "You'll remember that there's one short. It's four hundred and five fires in the west, and there ought to be one more. I said that nobody's ever lit it, because it's the khan's own. I've had it on the wall here, a little empty ring in pencil.\n\n"
      "There was a boy who came up to me with his hat off. He's one of the ones who got let go. He was a soldier, over there. He said, 'I know where it goes, sir. I carried the wood for it.' He'd like to put it back. He can't do it by himself, because he'd need a light from all the rest of them, that's how it's done, you take a bit from everybody's. There's some that would sooner have it dark. They go round with wet sacks.",
      [fetch("small_fire", 9), kill("Kolkar, Let Go", 4, "nadir")],
      "Carry them low, and out of the wind. The boy says to talk to them.",
      "I'd got the pencil in my hand. There it was! It's not a very big one. It's about what you'd cook an egg on.\n\nI've filled in the ring. I went to count them, out of habit, and I found that I didn't need to. You can *tell*, when they're all in.", None, POOL="khanfire"),
    q("reed_walk", "Tamsin Reed Walks It", "wbw_runner", "nadir", 40, 2,
      "I can do the whole of the gold road in a night. I've done it four hundred times, and I've only ever seen it from above and going fast. Watcher Mehra asked me what color the doors are, at the Crossroads. I didn't know! I've run over that place every night for three years.\n\n"
      "I'm going to walk it. I'm going to stop at every one, and look down through the floor, and see what they've got on the table. I've bought a notebook. It's going to take me a week. There's things out past the second bend that'll go for you if you're slow, though. I've never had to know about that, because I've never been slow.",
      [kill("Hyena, Other Side", 6, "nadir"), kill("Raptor, Other Side", 6, "nadir")],
      "What's a good thing to look at first? I don't know how you do it.",
      "They're blue, nearly all of them! There's one that's green, that's the smith's, and he's got a cat. There's a woman who sits up sewing with her feet in a bucket. I lay down on my front and I waved to her, and I know that she can't see me.\n\nShe looked up at the ceiling, though. She said something. I think that it was, 'Slow down.'", None, POOL="blue_doors"),
    q("torvald_hand", "He Squeezed", "bnc_hand", "ossara", 50, 1,
      "It was Nibs who was on. He'd done the lamp, and he'd got the fire going, and he was sitting there with his back against the thumb, eating a pie. He says that it moved. I said, 'Moved how?' He said, 'It gave me a squeeze.'\n\n"
      "Well, we've all been down there since. Nobody's had anything. I put it to the wife, and she said that you don't squeeze somebody's hand because they've got a lamp, you do it because they're *there*. So we've stopped looking at it, and we're only going to sit. I'd like it kept peaceful. There's a tooth-puller going about in a kerchief, and there's beetles, and I'd not want anything to be hurting him while he's making up his mind.",
      [kill("Tooth-Puller in a Kerchief", 5, "ossara"), kill("Bone-Boring Beetle", 7, "ossara")],
      "Bring a pie, if you're coming. It's that sort of evening.",
      "I'd dropped off. I woke up at about three, and it was cold, only I wasn't, because he'd put his finger round me. It was like being behind a wall.\n\nI haven't told the others. I said that it was very nice and quiet. They'll each get their turn.", None, POOL="squeeze"),
    q("ignacio_ladder", "The One at the Back", "bnc_teeth", "ossara", 50, 2,
      "I got the ladder. I borrowed it from the smith, and I went right in, past the tongue, and I did the one at the back. It took me nine days. It hadn't been touched for three thousand years. It came up like a *plate*.\n\n"
      "Then I was sat there, admiring it, and I saw that somebody'd been before me. It's chipped, and it's been mended, very neat, with a pin. There was a dentist! He was up here on a ladder, same as me. I've got to know who he was. They all had their names on their splints, those orderlies, they were proud of their work. They're still going round, bless them. If you can get me a few of those, there might be one that's signed.",
      [fetch("splint", 7), kill("Rust-Coat Hyena", 4, "ossara")],
      "Mind the gums. There aren't any, but it's how I was brought up.",
      "Here he is. 'Upper left, back. He was very brave. I gave him a stone to hold.' There's no name on it. It's only got a little drawing of a ladder.\n\nI've hung it up in the porch. My wife says that it's us. She says that it's always been us.", None, POOL="backtooth"),
    q("agatha_reply", "What the Weather's Like", "dnc_bucket", "vespermere", 59, 1,
      "They write to me now. It isn't asking for anything, they only want to know how we are. I had one last night, and it said, 'Is it windy up there? It sounds as though it might be.' I've been minding that bucket for thirty years, and nobody's ever asked.\n\n"
      "I wrote back and I told them about the slates. We've lost forty this winter. They come off in the night, and they go straight down past somebody's bedroom window, and there's folk who pick them up and sell them. I got a parcel back! It's putty, and they'd put a note in it about how you do it. So I'm going to mend that roof myself. I'd need the slates, though. They're very quick on their feet, for slates.",
      [fetch("good_slate", 8), kill("Gull Off the Weathervane", 5, "vespermere")],
      "Knock on them first. If it goes 'tonk', then it's no use to anybody.",
      "I did it. I was up there with my skirt tucked in, and it was *raining*, and there isn't one drip.\n\nI've told them. I put, 'It's a bit windy, but we're quite snug.' I had one straight back. It only said, 'So are we.'", None, POOL="putty"),
    q("okafor_point", "You Only Wave", "dnc_mayor", "vespermere", 59, 3,
      "You wave, and you don't point. I tell everybody, it's the first rule we've got. My own daughter came home yesterday, and she said, 'Papa, I pointed.' There's a girl down there, she's about the same age, she's got a yellow coat. They've been waving since the spring. And yesterday this girl had held up a drawing, and my daughter couldn't make out what it was, so she pointed at it.\n\n"
      "The girl didn't mind it at all. She turned it round the right way up. It was a picture of *her*. It'd got her plaits. I sat down on the stairs. I've been thinking, and I'd like to change the rule. I want to put in a proper rail along the edge, low enough to lean on. There's climbers coming up on that side, and there's something in the gutter with eight arms that's been pinching the hats.",
      [kill("Climber From Below", 6, "vespermere"), boss("Eight Arms and an Umbrella", "vespermere")],
      "You may point at *those*, if you like.",
      "It's up, and it's holding. There were forty of them on it by teatime, with their elbows on the rail, and there were forty of them down there looking back.\n\nI've had the sign changed. It says, 'You can point if they point first.' I'm rather proud of that. I did think of leaving it to the council.", None, POOL="yellowcoat"),
    q("drift_shake", "Mayor Drift Keeps Calm", "sgl_mayor", "glass_vale", 8, 1,
      "I've got a plan. I'm a great one for a plan. The next time that we get shaken, nobody's going to run about. I've put it in writing. 'One, hold your hat. Two, hold somebody's hand. Three, say *whee*.' I had some trouble getting the third one past the council.\n\n"
      "I want to do a practice on Saturday. But there's a snowman who's got ideas, he's been telling people that it's every man for himself. And there's flakes that have come loose, they won't settle. They're the original ones! They've got the street on them, very small, you can see your own window. I'd like them back on the roofs, where they belong.",
      [fetch("warm_flake", 6), kill("Snowman With Ideas", 5, "glass_vale")],
      "Say it with me, now. Hold your hat, hold somebody's hand, and what's the last one?",
      "We did it! Somebody gave the glass a knock, and four hundred people held hands and said 'whee'. The vicar did it twice.\n\nIt was over in about a minute. Do you know, there was a sort of a pause? And then I heard them all asking if we could go again.", None, POOL="whee"),
    q("yulia_draft", "The Draft", "sgl_gate", "glass_vale", 8, 2,
      "There's a draft coming in through that crack, and I've had a blanket over it since you went. I took it down last night to give it a shake. It smelled of *grass*. I've not smelled grass since I was four. I stood there with the blanket over my arm until my feet went numb.\n\n"
      "I'm supposed to keep this door. I'd always thought that that meant keeping it shut. I'm going to leave it open for an hour, on Sundays, for anybody who'd like a smell. The robins won't have it, they've been on the same card since anybody can remember and they don't hold with fresh air, and that squirrel's worse. If you'd have a word with them for me, I'll put out some chairs.",
      [kill("Robin Off a Card", 6, "glass_vale"), kill("Squirrel With a Grudge", 5, "glass_vale")],
      "Go out by the left side. It's thinner on the right, and I don't want you falling through.",
      "There were eleven of them, all in a row in their coats, with their eyes shut. The Mayor said that it was perfectly normal, and he blew his nose.\n\nSomething blew in. It's a dandelion clock. I've put it under a cup. I'm going to let the children do it, one puff each.", None, POOL="grass"),
    q("halberd_leave", "Leave", "sgl_tin", "giants_hall", 10, 1,
      "I've had a letter. It's from Command. It says that I'm to stand down, and that I've been relieved. It's dated thirty years ago. It'd got stuck behind the clock.\n\n"
      "I don't know what I'm, tick, what I'm to do with it. I've been on this post for thirty years, and I needn't have been! The men are saying that we ought to go home. We've only ever had the box. So I've had a think, and I'm giving everybody leave. We're going to march as far as the rug, and we're going to have a look at it. There's some of the wound-up ones who haven't had the news, and they'll want to stop us. Give them a, tick, a gentle one on the key. And I'm short of a few springs.",
      [fetch("clock_spring", 7), kill("Dust Bunny", 5, "giants_hall")],
      "I've polished my buttons. I don't know if you do that, for a rug.",
      "It's *red*, all of it. It's got a pattern on it, it goes all the way to the edge. We lay down on it. All of us did, in a row.\n\nWe're back on post now. I asked them, and there wasn't one of them who wanted to stop. We've only got to do it because we, tick, because we like it. It's a different thing altogether.", None, POOL="redrug"),
    q("tock_forty_one", "Forty-One Turns", "sgl_clock", "giants_hall", 10, 3,
      "It's forty turns on the big one. My mother told me that, and hers told her. Well, I lost count. I'd been thinking about that ring, with the 'T and E' on it, and I gave it forty-one.\n\n"
      "It *sang* to me. It isn't supposed to do that! It played a whole tune, very slowly, and the little doors came open at the top, and there were two people who came out, and they danced. They're about as big as my thumb. They've been in there all this time, waiting for somebody to go one over. I'm going to do it every night. That cuckoo's furious, she says that she was next. And the moths come for the candle, and they knock the lady's hat off.",
      [kill("Moth at the Candle", 6, "giants_hall"), boss("The Cuckoo Who's Never Been Let Out", "giants_hall")],
      "Be nice about it, with the cuckoo. She's had a very long wait.",
      "I let her have a turn. I opened the door and I said, 'Go on, then, my lad,' and she came out and she did it, just the one 'cuckoo'. She'd got ever such a small voice.\n\nThen she looked at the two of them dancing, and she shuffled up, and she made room. They all come out together now.", None, POOL="fortyone"),
    q("ryosen_nearly", "All of Them Left Ones", "rnd_gate", "wendway", 25, 1,
      "I say, 'Nearly there.' They say, 'Nearly there!' and off they go down the road to the last one, and that's the end of them. I never get to hear how it was. I've sent off eight thousand people since the road was mended, and I've never seen a single one of them arrive.\n\n"
      "So I've asked the ones who come back past to tell me. Do you know what they say? They all tell me about something that happened at number twelve, or in a ditch. They've forgotten the last one altogether! There was a man who lost a sandal, and somebody gave him one of theirs, and they both went on hopping. I'd like to find those sandals. I want them for the altar. The monkeys have got a good many of them, and the rest go about by themselves.",
      [fetch("wet_sandal", 7), kill("Raccoon Dog in a Hat", 5, "wendway")],
      "Take the long way. You're nearly there either way.",
      "They're all left ones. I've stood them in a row, from the smallest to the biggest, and I've put some rice in front of them.\n\nI've changed what I say. I tell them, 'You're nearly there, so go slowly.' Mrs. Kondo hit me with her hat. She said that I might have told her that at number *six*.", None, POOL="sandals"),
    q("shigeru_blank", "The Page With Nothing on It", "rnd_stamps", "wendway", 25, 2,
      "There's eighty-eight stamps, and there's ninety pages in the book. People always think that it's a mistake. They bring it up to the desk and they say, 'You've left some blank.' I've told them for forty years that it's how the paper folds.\n\n"
      "That isn't true. My teacher told me what it's for, and he said that I shouldn't say until somebody came round a second time. You've come round a second time. It's for the walk *home*. Nobody stamps it. You've got to do that one yourself. I should like to see yours, when it's done. Go down the gorge and back, by yourself, and see to that three-legged crow and the serow with the bad temper on the way, they've been knocking the little statues over.",
      [kill("Three-Legged Crow", 6, "wendway"), kill("Cliff Serow", 5, "wendway")],
      "You don't need any ink for it, and you'll soon see why.",
      "Let me look. That's mud, and that's a thumb, and somebody's put a cup down on it. That's a very good one.\n\nI've got mine here. I've never shown anybody. It's blank, look. I've been sitting in this chair for forty years. I think I'll go for a walk.", None, POOL="ninetieth"),
    q("rudd_word", "A Word for the Miners", "rq_agnes_rudd", "north_shardcut", 11, 1,
      "I say a word for every stone that I cut. I've done it for thirty years. The crew used to laugh, and now they do it as well, only they do it when they think that I can't hear. Well, the young one asked me yesterday what the word *is*. I had to stop and think. I'd said it so often that I'd worn the edges off it.\n\n"
      "It's 'thank you'. It was only ever that. It used to be longer. The old crew chalked it up over the face, the whole of it, in blue, and then the robbers came and they rubbed it out, and they pinched the chalk. I'd like to put it back up. I can remember about half of it, and I reckon that the rest'll come once I've got the chalk in my hand.",
      [fetch("toni_chalk", 6), kill("Woken Cutting", 6, "north_shardcut")],
      "It's a blue one. It isn't sky blue, it's more like a bruise.",
      "'Thank you for the stone, and for the light to cut it by, and for whoever's holding the other end of the rope.' That's how it goes!\n\nI did it as high up as I could reach. The young one got on somebody's shoulders, and he's put in a bit of his own. It says, 'And for lunch.' I've left it.", None, POOL="bluechalk"),
    q("varley_faces", "The Faces She Knew", "sn_post_foreman", "north_shardcut", 12, 2,
      "There was a man at the winch this morning, and he'd got his hat in his hands. It was Corrie. I trained him. He went off with the Splitstone two winters back, when the pay stopped, and he's been throwing rocks at my carts ever since. He asked me if there was any work.\n\n"
      "I'd got a whole speech for it. I've been practicing it for two years. I said, 'You'll want gloves.' He says that there's a dozen more who'd come in tomorrow, if it wasn't for Marrow. He's told them that I'd have them hanged. I'd never do that! I'd make them do the inventory. Get rid of him for me, and any of the bruisers who're holding the door shut, and I'll put the big kettle on.",
      [kill("Splitstone Bruiser", 6, "north_shardcut"), boss("Haulbreaker Sefton Marrow", "north_shardcut")],
      "If anybody drops his club and asks for Hilde, that's me.",
      "There were fourteen of them! They came up the haul road in a line, looking at their boots. There were some who'd brought back a shovel.\n\nI did say it, in the end. I'd got to the first word and I couldn't remember what the second one was, so I counted out the gloves.", None, POOL="gloves14"),
    q("odda_lamps", "Four Hundred and Seven", "ugu_lamp_keeper", "understory", 54, 1,
      "I've counted four hundred and six lamps. I've counted them that many times that I could tell you which one flickers. This morning I went round with my chalk, and there were four hundred and *seven*. I went round again. There's a new one. It's about so big, and it's growing out of the end of the row, like a mushroom.\n\n"
      "Pilar's lying on the floor beside it with her chin on her hands. She says that she told me so. I'm not going to argue about whether it's a lamp or an egg, I only know that it hasn't got a chimney on it, and there's a draft. The drones have been putting all the glass away in a neat pile somewhere. Bring me some that'll fit. And keep the wasps' lot off it, they've started looking through the hole in the wall.",
      [fetch("lamp_glass", 7), kill("Gorishi Wallbreaker", 5, "understory")],
      "Walk softly past it. I don't know why. It's only that everybody is.",
      "It's a good fit. That steadied it straight away, did you see?\n\nI've put the chalk mark on. I had to get down on my knees to do it. It leaned over. I'm a lampwright, and I've been one for ninety years, and I've never had one lean over before.", None, POOL="lamp407"),
    q("pilar_students", "To My Students", "ugu_cradle_reader", "understory", 55, 2,
      "I'm writing it up. I've got nobody to send it to. The journal's gone, and the university's gone, and I had eleven doctoral students, and I don't know where a single one of them is. I'm going to write it as though they were all going to read it by Friday, and be *insufferable* about the footnotes.\n\n"
      "I've got one last thing to measure, and it's in the attendant's rooms. There's a machine who's been looking after that nursery since before there were people, and it won't let me near the big one. I've asked it, and I've said please in four languages. It isn't wicked. It thinks that I've come to break something. I need it to stop for long enough for me to get my tape round the thing.",
      [kill("Nursery Attendant", 6, "understory"), boss("Attendant Zero", "understory")],
      "Put its arm back after, if it comes off. It'll be up again by morning, and I'd like it to know that we're friends.",
      "It's nineteen feet round. It's as *warm* as toast. I had my ear on it when the attendant sat up, and we looked at each other, and then it tucked my scarf in.\n\nI've put its name on the paper. It's down as second author. Ricardo would've had a fit.", None, POOL="secondauthor"),
    q("merrin_basket", "Another Basket", "ugf_ash_scout", "fire_plume_ridge", 54, 1,
      "It's running in the old bed, and it's stayed there. I've been sitting here looking at a river of fire that's doing just what it's told, and I've started to feel sorry for it. I don't get out much.\n\n"
      "I was up at the edge last night, and there's pebbles rolling down off the plume, and they *stop*. They stop when you look at them. I picked one up and it was as warm as a bun, and I could swear that it turned over. I'm not saying that they're eggs. I'm saying that I've put four of them in the basket, now that I've eaten what was in it, and I've put my scarf over them. Get me the rest, would you, before that big devilsaur treads on them?",
      [fetch("rhyme_egg", 8), kill("Ridge Devilsaur", 4, "fire_plume_ridge")],
      "Don't put them in your pack with anything that you're fond of.",
      "One of them's hatched. It's a sort of a spark, with feet. It fell over, and it set fire to my sleeve, and it looked so *sorry*.\n\nIt's gone off up the hill to its mother, I should think. I'm going to need another scarf. I've not had such a nice week since I came here.", None, POOL="sparkfeet"),
    q("akli_hurry", "In No Hurry", "sis_salt_trader", "drowned_dunes", 58, 1,
      "The secret's that you're never in a hurry. I told you that. I've been telling people for sixty years, and yesterday my grandson asked me when I was going to retire, and I said, 'What's the hurry?' and he laughed so much that he fell off his camel.\n\n"
      "I've had an order. It's from home. It isn't from *there*, that's gone, but there's a village of our people, up past the crater, forty families, and they've heard that old Akli's still trading. They want forty cones of the good white salt, for the bread. I've got none. It's under the sand, where the town was, and the borrowed ones have been licking it, they think that it's what people do. I'll sit here. You go and get it, and take as long as you like.",
      [fetch("salt_block", 9), kill("Borrowed Watchman", 4, "drowned_dunes")],
      "If it takes you two days, it'll be better salt.",
      "This is it. Put a bit on your tongue, go on. Do you see? You don't taste that it's salty, you taste that the *bread's* bread.\n\nI'm going to take it up there myself. It'll be six weeks, on the old camel. My grandson says that there's a wind rider. I've told him to get down off the wall and hold the bridle.", None, POOL="whitesalt"),
    q("zeinabou_count", "Ninety, and One", "sis_caravan_leader", "drowned_dunes", 59, 2,
      "I left Agadez with ninety people, and I haven't lost one. I count them every night. I've done it for so long that I do it with my lips shut. Last night I got to ninety, and I heard somebody crying, and it was a very *small* somebody.\n\n"
      "It's a boy. Tinhinan had him at about four in the morning, behind the water skins, and she never said a word because she didn't want to stop the march. That makes ninety-one! I've had to sit down. We'll have to give him a proper naming, it's a week from today, with a goat, and everybody dancing, and I want it to be loud. I won't have anything coming up out of the sand and *borrowing* it.",
      [kill("Borrowed Neighbour", 6, "drowned_dunes"), kill("Haboob", 5, "drowned_dunes"), boss("The Lodger", "drowned_dunes")],
      "They come to the sound of people being happy. So we'll be happy, and you'll be behind the dune.",
      "He slept through the drums. He woke up when they stopped.\n\nWe've called him Amastan, that's 'the one who protects', and he's as big as a loaf. Tonight I'll count them, and I'll do it out loud, and I'm going to start with him.", None, POOL="ninetyone"),
    q("broken_left_words", "Words Somebody Left Lying About", "siw_unjoined_guard", "hivelands", 60, 1,
      "I have 'no'. It is a good word. I have had it a long time, and I have been thinking that I would like another one to go with it. I have asked the camp. The scholar gave me 'crystal'. It is not very useful.\n\n"
      "The hive picks up words. It hears them, and it puts them into shells, and it does not know what they are for. I heard one yesterday. Two of the street ones went by each other, and one of them said, 'Hello.' They say it because people did. But the other one *stopped*. I would like that word. I would like to say it to somebody, and mean it, and see what happens.",
      [fetch("word_shell", 8), kill("Hive Shieldhead", 5, "hivelands")],
      "Bring it wrapped up. I do not want to hear it until I am ready.",
      "Give it to me. I will turn round first, so that you are somebody who has just come.\n\nHello, whoever you are.\n\nOh, that is very good. That is as good as the other one. I am going to stand here, and I am going to say it to everybody who comes, and then I will find out if I need the other one at all.", None, POOL="hello"),
    q("jorunn_deliveries", "The Same Round, With Different Tins", "ery_runner", "erythra", 30, 1,
      "I did the company's deliveries. I've got the sledge still, and I've got nine dogs who don't understand why we've stopped. They stand there in the harness every morning, all lined up, looking at me.\n\n"
      "So I went to see Leocadia, and she's given me soup. There's forty tins of it. We've soldered the company's name off them. I'm going to do the same round, down through the hill and out at Postmark, and I'm going to knock at every door that I ever knocked at, and I'll say, 'This one's only soup.' I don't know that they'll open it. I wouldn't if I were them. The wolves have come down on to the road since the works went quiet, and the dogs are brave, but they aren't *clever*.",
      [kill("Madder Wolf", 6, "erythra"), kill("White-Edge Wolf", 5, "erythra")],
      "If you meet anybody on the road, tell them that it's leek.",
      "The first door shut in my face, and so did the second. I left it on the step. At the third one there was an old boy, and he looked at the tin, and he looked at me, and he went and got two spoons.\n\nThere were thirty-one empties out on the steps this morning. They'd all been washed up.", None, POOL="soup"),
    q("stroud_book", "The Page at the Back", "ery_mayor", "erythra", 30, 2,
      "You'll remember that tally book. The lad who kept it left it on my desk, and there was a page at the back with nothing on it. I've been looking at that page for a good while now. Every other one's got a weight on it.\n\n"
      "I've asked him in, and I gave him a pen. I said, 'You write down whatever you like, and I'll read it out at the meeting.' He sat there all afternoon. He's put, 'I'd like to learn to bake.' That's all there is. Well, there's a bakehouse, it's up past the sunk wood, and it's not had a fire in it since my mother's day. There's a stag that's taken it over, and there's drifts that get up when you go near. I'd like that boy to have his bakehouse.",
      [kill("Sunk Wood Stag", 5, "erythra"), kill("Drift That Got Up", 6, "erythra")],
      "There's a cat in there as well, I'm told. She can stay.",
      "I've had one of his rolls. It broke a tooth. I told him that it was the best thing I'd eaten all year, and I'd have said so under oath.\n\nI read out the page. Nobody said a word, and then old Mrs. Frayne put her hand up, and she asked whether he'd be wanting any eggs.", None, POOL="bakehouse"),
    # ------------------------------------------------------------------------------------------------ the sea
    q("mosese_song", "The Work Song", "pw_tide_captain", "pearlwatch", 60, 1,
      "When I was a boy in Vava'u, we never pulled a net without singing. My uncle would start it, and you'd come in on the pull. I've been handing out work here for a good few years, and I noticed this week that nobody sings. They work *hard*. They only don't make a sound.\n\n"
      "So I started one. I felt like a fool. Then Nokko came in on the pull, and he's never sung a note in his life, and he's got a voice like a bucket. Now I've got the whole Ring at it! It carries, though, under water. You wouldn't believe how far. The naga scouts have been coming in to listen, and there's a serpent that turns up for the chorus. I'd like to get through it once without anybody being bitten.",
      [kill("Brine Court Scout", 6, "outer_reef"), kill("Spur Serpent", 5, "outer_reef")],
      "You come in on 'pull'. You'll know it when you hear it.",
      "We did it all the way to the end, all nine verses. My uncle only ever knew the six. I made up the rest, there's one in there about you.\n\nThe net came up as light as a hat. It was full. I can't explain that to you. He used to say that the song does half of it, and I'd thought it was only a thing that he said.", None, POOL="worksong"),
    q("ottilie_yellow", "The Leeward Star's Dinghy", "pw_castaway_captain", "pearlwatch", 60, 2,
      "The Leeward Star had a dinghy. She was a rotten little thing, she was painted yellow so you could find her, and she was called *Trevor*, because the second mate lost a bet. I'd counted her with the lost. Well, one of the divers has been wearing a bit of yellow wood round his neck, and he let me have a look at it, and it's got an 'R' on it.\n\n"
      "I know what you're thinking. I've got a hull holding up an inn. What do I want with a dinghy? It's that the big ship was the company's. I signed for her. But I rowed that dinghy myself on a Sunday, round and round the harbor in Cairns with my niece in the front, eating chips. I'd like as much of it as there is.",
      [fetch("driftwood", 9), kill("Wreck Lurker", 5, "outer_reef")],
      "If it's yellow, it's him.",
      "That's the 'T', and that's most of the 'V'. That's all of him that matters. Give me a week, some pitch, and a bit of quiet.\n\nI've promised the first ride to one of the little Oaren. She wants to sit in the front. She asked me what chips are, and I've been thinking about how to put it ever since.", None, POOL="trevor"),
    q("pocket_quiet", "A Rivet for the Next One", "bm_tf_goblin_riveter", "bellmoor", 60, 1,
      "I'm building another bell. It's not because we need one! It's because I had some brass left over, and I lay there looking at it, and I thought, Pocket, you've only ever built things in a hurry with water coming in. What would you do if you had all the time in the world?\n\n"
      "It's going to have a *window seat*. It's going to have a shelf. The Oaren keep swimming by, and they glow at it. I'm doing every rivet twice. I've lost a couple of dozen, though, they go off down the holdfast in the night, there's crawlers that chew on them. I don't know why. I had a go at chewing one myself, and I couldn't see it.",
      [fetch("bell_rivet", 9), kill("Brine Court Myrmidon", 5, "holdfasts")],
      "Take your time! I've never said that to anybody before. Isn't it nice?",
      "That's the last of them in. Come and sit in it. You go there, and I'll go here, and there's a cushion.\n\nYou see that? That's the whole of the kelp, with the light coming down through it. I've been here for all these years, and I'd only ever seen the inside of a leak.", None, POOL="windowseat"),
    q("mourner_first", "Somebody Who Came Back", "lg_mourner", "lastglow", 60, 3,
      "We come to the Steps to grieve the ones that the deep took. I've dimmed my light for four hundred. Last night I was dimming it for a boy called Ossu, who went down the ledges in the spring, and somebody sat down next to me and dimmed theirs as well. I didn't look round, because you don't. After a while they said, 'Who's it for?' and I told them.\n\n"
      "He said, 'That's me.' He'd been in a hole for nine months, eating snails. We haven't got any rite for that. In all the time that there's been a Chief Mourner, nobody's ever come back. I looked it up. He says that there's others, farther along, and that they're keeping their lights down because of what's out there. I'd like to go and tell them that they can put them up.",
      [kill("Trench Horror", 6, "lantern_trench"), fetch("sea_glass", 6)],
      "You may talk, on this one. I think that you're allowed to talk.",
      "There were three. We sat on the Steps, and I'd no idea what to do, so I turned my light all the way up. You've never seen it like that. Neither had I. Everybody on the Steps turned round.\n\nThen they all did it. You'll have seen it from the surface, I should think. I'm going to write it down as a rite. I don't know what I'm going to call it.", None, POOL="ossu"),
    q("bakar_fish", "The Fish That He Owes Money", "pw_net_mender", "pearlwatch", 60, 2,
      "It came back. It was that fish, the one with a light on a stalk, that looked at me like I owed it money. I had it up in the net again on Monday, and it was the same one, it'd got the same nick in its lip. We looked at each other. I'm eighty-one years old. I've met a great many people who I liked less.\n\n"
      "I put it back. On Tuesday, it was there again. So I've been thinking, and I believe that it *wants* to come up. It likes the look of us. I've made it a little basket, with a stone in it, and it sits there in the shallow end and it watches me do the nets. It'll only stay for an hour, because the murlocs go for the light. They think that it's a pearl.",
      [kill("Pearlthief Murloc", 7, "pearl_lagoon"), kill("Lagoon Jelly", 5, "pearl_lagoon")],
      "Her name's Imelda. I don't know that she's a she.",
      "She stayed all afternoon. I told her about my wife, and about the typhoon, and about the time that I met the bishop. She'd put her light down low, like you do when you're listening.\n\nWhen I'd finished, she turned it up, once, like that, and she went home. I think that we're square.", None, POOL="imelda"),
    q("rangi_star", "Swell From the North", "kb_diver_rangi", "bellmoor", 60, 3,
      "You steer by the swell. You lie down in the bottom of the waka, and you feel it come through the hull, and there's one from the south and there's one from the east, and where they cross tells you where you are. My koro taught me that when I was six. I've lain down in this kelp every night for years, and I've felt nothing I knew.\n\n"
      "Last night there was one. It's long, and it's slow, and it comes in under everything. I know that swell, bro. That's the one from home. I don't mean that it's *there*, I'm not daft. I mean that there's somewhere out past all of this where the water's got the same shape. I want to lie still for one whole night, and get a line on it. I'd need the jellies out of the way, and that Queen's been drifting right over my spot.",
      [kill("Bladder Jelly", 6, "sunlit_canopy"), boss("The Drifting Queen", "sunlit_canopy")],
      "I'll be lying on my back with my eyes shut. I'll be working. Tell anybody who asks.",
      "I've got it. It's a bit north of where the sun comes up, and it's *far*. It's months away. I carved it into the paddle, so that I can't lose it.\n\nI'm not off yet. There's this lot to look after. But you ought to know which way it is, eh? You sleep different, once you know which way it is.", None, POOL="swell"),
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
    "tilt": _three(53, ("Bowl of Soup, Level", "off_hand", P, None, H), ("Instrument That Got an Apology", "main_hand", V, _w("wand"), I), ("Two and Three Quarters", "ring", T, None, A)),
    "ending": _three(54, ("'And Then What?'", "neck", V, None, I), ("Tall in the Story", "chest", C, _a("plate"), S), ("Horse You Haven't Got", "feet", T, _a("leather"), A)),
    "otherknee": _three(45, ("Knee for Everything Else", "legs", P, _a("cloth"), H), ("Gale's Footstool", "off_hand", C, _w("shield"), S), ("More of a Tickle", "ring", T, None, A)),
    "launch": _three(45, ("Bottle of Elderflower", "main_hand", C, _w("mace_1h"), S), ("A Boat, Not a Shed", "neck", P, None, H), ("Duck Feather Cape", "back", V, _a("cloth"), I)),
    "bollard": _three(57, ("Hat With Yellow On It", "head", V, _a("cloth"), I), ("Hands in Your Pockets", "hands", T, _a("leather"), A), ("Tenth Bollard", "two_hand", C, _w("mace_2h"), S)),
    "goodluck": _three(57, ("Form for Good Luck", "off_hand", P, None, H), ("The Other Drawer", "neck", V, None, I), ("I Went Down There, and I Came Back", "ring", C, None, S)),
    "loaf": _three(34, ("Loaf the Weight of a Boot", "off_hand", C, _w("shield"), S), ("Scythe That Rang", "two_hand", V, _w("staff"), I), ("Slice of Summer", "neck", P, None, H)),
    "skates": _three(34, ("Skates, Nearly Sharp", "feet", T, _a("leather"), A), ("Bruise the Shape of Norway", "legs", C, _a("mail"), S), ("Lump Left on the Step", "ring", P, None, H)),
    "halfwaytree": _three(33, ("Count to Four", "ring", P, None, H), ("Pocket With a Flap", "waist", T, _a("leather"), A), ("Hand Over Hand", "hands", C, _a("mail"), S)),
    "flatfield": _three(34, ("Three Hours of Nothing", "neck", V, None, I), ("Chair in a Flat Field", "off_hand", C, _w("shield"), S), ("No Speeches", "head", P, _a("cloth"), H)),
    "slowtune": _three(37, ("Big Round Note", "off_hand", P, None, H), ("The Other Elbow", "wrist", T, _a("leather"), A), ("Got Hold of Your Sleeve", "chest", V, _a("cloth"), I)),
    "wrongnote": _three(37, ("Goat in a Well", "neck", V, None, I), ("The Thumb That Slipped", "hands", T, _a("leather"), A), ("Glonk", "main_hand", C, _w("mace_1h"), S)),
    "drawer": _three(23, ("Wish That Had Already Come True", "ring", V, None, I), ("Six Foot Three", "legs", C, _a("mail"), S), ("Kitten Scratch", "wrist", P, _a("cloth"), H)),
    "rung": _three(23, ("Four Hundredth Rung", "two_hand", V, _w("staff"), I), ("Nothing but Buttons", "chest", T, _a("leather"), A), ("The Dark at the Bottom", "neck", P, None, H)),
    "khanfire": _three(39, ("A Light From Everybody's", "off_hand", P, None, H), ("Boy's Old Greaves", "legs", C, _a("mail"), S), ("What You'd Cook an Egg On", "main_hand", V, _w("wand"), I)),
    "blue_doors": _three(40, ("Notebook of Doors", "off_hand", V, None, I), ("Boots for Going Slowly", "feet", T, _a("leather"), A), ("The Green One", "neck", P, None, H)),
    "squeeze": _three(50, ("Behind a Wall, Sort Of", "off_hand", C, _w("shield"), S), ("Nibs's Lamp", "main_hand", V, _w("wand"), I), ("Thumb to Lean On", "back", P, _a("cloth"), H)),
    "backtooth": _three(50, ("The Smith's Ladder", "two_hand", C, _w("mace_2h"), S), ("A Stone to Hold", "neck", P, None, H), ("Neat Pin", "main_hand", T, _w("dagger"), A)),
    "putty": _three(59, ("Slate That Rings", "off_hand", C, _w("shield"), S), ("Agatha's Tucked-In Skirt", "legs", P, _a("cloth"), H), ("Parcel From Downstairs", "ring", T, None, A)),
    "yellowcoat": _three(59, ("Yellow Coat", "chest", V, _a("cloth"), I), ("Elbows on the Rail", "wrist", T, _a("leather"), A), ("Eighth Arm", "main_hand", C, _w("mace_1h"), S)),
    "whee": _three(8, ("Hold Your Hat", "head", V, _a("cloth"), I), ("Somebody's Hand", "hands", P, _a("cloth"), H), ("Your Own Window, Very Small", "neck", T, None, A)),
    "grass": _three(8, ("Blanket Off the Door", "back", P, _a("cloth"), H), ("Smell of Grass", "ring", V, None, I), ("Yulia's Folding Chair", "off_hand", C, _w("shield"), S)),
    "redrug": _three(10, ("Polished Button", "ring", C, None, S), ("Thread Off a Red Rug", "waist", T, _a("leather"), A), ("Thirty Years Late", "neck", P, None, H)),
    "fortyone": _three(10, ("One Turn Over", "ring", V, None, I), ("Lady's Very Small Hat", "head", P, _a("cloth"), H), ("Cuckoo's Perch", "main_hand", T, _w("dagger"), A)),
    "sandals": _three(25, ("Somebody Else's Sandal", "feet", P, _a("cloth"), H), ("Mrs. Kondo's Hat", "head", T, _a("leather"), A), ("What Happened at Twelve", "neck", V, None, I)),
    "ninetieth": _three(25, ("Mud, a Thumb and a Cup", "off_hand", V, None, I), ("Shigeru's Walking Stick", "two_hand", C, _w("mace_2h"), S), ("Ninetieth Page", "back", P, _a("cloth"), H)),
    "bluechalk": _three(11, ("Blue Fingers", "hands", V, _a("cloth"), I), ("The Other End of the Rope", "waist", C, _a("mail"), S), ("And for Lunch", "neck", P, None, H)),
    "gloves14": _three(12, ("Fourteenth Pair of Gloves", "hands", C, _a("mail"), S), ("Corrie's Hat", "head", T, _a("leather"), A), ("Speech She Didn't Give", "off_hand", V, None, I)),
    "lamp407": _three(54, ("Lamp That Leaned Over", "off_hand", V, None, I), ("Kettlestone's Knee Pads", "legs", C, _a("mail"), S), ("Four Hundred and Seventh Mark", "ring", P, None, H)),
    "secondauthor": _three(55, ("Second Author", "ring", C, None, S), ("Tape, Nineteen Feet", "waist", T, _a("leather"), A), ("Insufferable Footnote", "off_hand", V, None, I)),
    "sparkfeet": _three(54, ("Scorched Sleeve", "wrist", V, _a("cloth"), I), ("Spark With Feet", "neck", T, None, A), ("Basket With a Scarf Over It", "off_hand", P, None, H)),
    "whitesalt": _three(58, ("Better Salt", "neck", P, None, H), ("Old Camel's Bridle", "waist", T, _a("leather"), A), ("What's the Hurry", "feet", C, _a("plate"), S)),
    "ninetyone": _three(59, ("Drum That He Slept Through", "off_hand", C, _w("shield"), S), ("Count Out Loud", "ring", P, None, H), ("Behind the Water Skins", "back", T, _a("cloth"), A)),
    "hello": _three(60, ("The Second Word", "neck", P, None, H), ("Somebody Who Has Just Come", "chest", C, _a("plate"), S), ("A Word, Wrapped Up", "off_hand", V, None, I)),
    "soup": _three(30, ("Only Leek", "neck", P, None, H), ("Ninth Dog's Harness", "waist", T, _a("leather"), A), ("Washed-Up Tin", "head", C, _a("mail"), S)),
    "bakehouse": _three(30, ("Roll That Broke a Tooth", "main_hand", C, _w("mace_1h"), S), ("Baker's First Apron", "chest", P, _a("cloth"), H), ("The Cat Can Stay", "ring", T, None, A)),
    "worksong": _three(60, ("Come In on the Pull", "hands", C, _a("plate"), S), ("Ninth Verse", "off_hand", P, None, H), ("Net as Light as a Hat", "back", T, _a("cloth"), A)),
    "trevor": _three(60, ("Most of the 'V'", "off_hand", C, _w("shield"), S), ("Second Mate's Lost Bet", "ring", T, None, A), ("Pitch, and a Bit of Quiet", "hands", V, _a("cloth"), I)),
    "windowseat": _three(60, ("Riveted Twice", "chest", C, _a("plate"), S), ("Cushion With a View", "back", P, _a("cloth"), H), ("All the Time in the World", "neck", V, None, I)),
    "ossu": _three(60, ("All the Way Up", "off_hand", P, None, H), ("Nine Months of Snails", "waist", T, _a("leather"), A), ("Rite With No Name", "neck", V, None, I)),
    "imelda": _three(60, ("The Nick in Her Lip", "ring", T, None, A), ("Light, Turned Down Low", "off_hand", V, None, I), ("Bakar's Patched Net", "legs", C, _a("mail"), S)),
    "swell": _three(60, ("Paddle With a Line on It", "two_hand", V, _w("staff"), I), ("Which Way It Is", "neck", P, None, H), ("Where They Cross", "waist", T, _a("leather"), A)),
}
