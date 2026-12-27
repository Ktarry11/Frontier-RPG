"""The Petrified Sea's quests, talks and scripted fights (docs/petrified_sea_brief.md). Read by tools/petrified_data.py. About half of them have something to kill or gather in them.

HOW IT GOES. Everybody in the town ran onto the sea by accident, and they've stayed, and they live off the fish. There aren't any young fish this year. You find out where they come from, and what's got a pipe in it. In between, people tell you
what they were going to do when they landed.
"""
from tools import handbuilt_home_petrified as TW
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss

R, V, A, T = "petrified_sea", "full_fathom_five", "air_pocket", "swim-through"
(FERGAL, XOCHITL, BRUNNA, PERPETUA, TOMASZ, ROKWEZI, TAHOMA, PHILIPPA, GHARZUL, TRIXI, INES) = ("pts_innkeeper", "pts_shop", "pts_smith", "pts_mayor", "pts_fisher", "pts_troll", "pts_tauren", "pts_undead", "pts_orc", "pts_goblin", "pts_ines")
NED, VOGT, BOLO, SESI, AURELIO = "pts_wrecks", "pts_reef", "pts_kelp", "pts_pod", "pts_calm"
AT = TW.SPOTS

STARTER_DROPS = {"Crewman, Set to the Waist": [("ptsq_letter", "Letter in an Oilskin", "The seal's not broken. It's addressed to 'Whoever Has the Watch.'", 0.12)]}
STARTER_IDS = {"ptsq_letter": "pts_whoever_has_the_watch"}
FETCH_DROPS = {
    "Hermit in a Cannon": [("ptsq_brass", "Brass Ship's Fitting", "It's green with salt, and it still turns.")],
    "Spined Gurnard": [("ptsq_core", "Sliver of Living Reef", "It's stone all the way through, and it's warm.")],
    "Kelp-Stand Snapper": [("ptsq_shell", "Plate of Snapper Shell", "It's curved, and it rings like a bowl.")],
    "Slab-Cutter": [("ptsq_wedge", "Company Wedge", "It's got a number on it, and a stamp that says 'PROPERTY OF.'")],
}
CALLED = {"Fin in the Road": "fins", "Malachite Ray": "rays", "White Gull, Very Heavy": "gulls", "Hermit in a Cannon": "hermits", "Crewman, Set to the Waist": "crew", "Hammerhead, Living Up to It": "hammerheads", "Serpentine Eel": "eels", "Kelp-Stand Snapper": "snappers", "Carnelian Octopus": "octopus", "Rose-Quartz Polyp": "polyps",
          "Spined Gurnard": "gurnards", "Quartz Jelly": "jellies", "Slab-Cutter": "cutters", "Company Ganger": "gangers", "Breaker, Mid-Fall": "breakers", "Old Topaz": "Topaz", "The Amethyst Widow": "Widow", "The One They Don't Fish For": "don't fish for", "Shaft Hand": "hands",
          "The Grouper in the Shaft": "grouper", "Ganger Holt Slade": "Slade", "Ninety-One Needles": "needles", "The Anchor Nobody Weighed": "anchor", "The Last Wet Fathom": "fathom", "What's Been Breathing In Here": "breathing", "Bumphead, Dripping": "bumpheads", "The Moon That Swam In": "moon", "Tunnel Gurnard": "gurnards"}

FIGHTS = {
    "pts_new_arrival": dict(zone="The Petrified Sea", at=AT["nets"], radius=5, level=53, waves=[["Fin in the Road", "Fin in the Road"], ["Hammerhead, Living Up to It", "Fin in the Road", "Fin in the Road"], ["White Gull, Very Heavy", "Hammerhead, Living Up to It", "White Gull, Very Heavy", "Fin in the Road"]], where="the west side of Dead Reckoning",
                            intro="You hear it before you see it. It's a ship, and it's got everything set, and it's coming down the back of the wave with a noise like a saw. Then it stops, and nobody on it does. Perpetua's shouting for the blankets. There are nineteen people lying on the green, groaning, and there's a fin coming up the road, and there's another one behind it.",
                            between=["A cabin boy's sitting up. He's looking at the sea, and he's looking at his hand, flat on the top of it. \"You're all right, love,\" says Xochitl. \"It does that.\"", "They've got fourteen of them onto the deck. There's one old man who won't be carried. He's walking, by himself, very slowly, with his arms held out as if it might start moving."],
                            won="That's all nineteen. Fergal's got soup on, and it's gone to the end of the table. The captain's the last. He stands at the rail with a blanket on and he looks out at it.\n\n\"But it's on the *chart*,\" he says.\n\n\"There we are,\" says Xochitl."),
    "pts_all_through_the_square": dict(zone="The Petrified Sea", at=AT["square"], radius=6, level=54, waves=[["Slab-Cutter", "Slab-Cutter"], ["Company Ganger", "Slab-Cutter", "Slab-Cutter"], ["Company Ganger", "Slab-Cutter", "Company Ganger", "Breaker, Mid-Fall"]], where="the square in Dead Reckoning, at night",
                                       intro="It's past midnight, and nobody's gone to bed. They're all along the rails with their lamps shut. Then Tomasz puts his finger up. There's a small sound, like somebody running a thumb down a comb, and there it is. It's a fin, and it's as long as your thumb. It's got another one behind it. \"Don't anybody *move*,\" says Perpetua. And there are boots on the planks.",
                                       between=["\"That's Company property!\" There's a man with a sack. He gets as far as the bell, and Gharzul's standing next to it. He doesn't do anything. He only looks down, and he says, \"Do you take salt?\"", "There are hundreds of them. They're coming up through the square in lines, and they go round people's feet. Philippa's got her skirt held up in both hands, and she's crying, and she doesn't seem to have noticed."],
                                       won="They've gone through. You can hear them going away down the trough, like rain on a long roof. The planks have got a thousand tiny scratches in them, all going the same way.\n\nNobody wants to be the first to talk. Then Fergal says that he'll put the kettle on, and somebody ought to fetch it back from the end of the table."),
}

TOPICS = {
    "pts_nine_stories": {
        "salt": ("Ask for the one about the salt.", "That's Fergal's. There was a cook, and he'd put too much in. He put in a bit of water to thin it, and then it wanted a bit more salt. He went on like that all night, he was a proud man, and in the morning you could stand a spoon up in it.\n\nIt's not a good story. He does the cook's voice, though."),
        "quarrel": ("Ask for the one about the quarrel.", "It's mine, that one. The sea and the shore had a quarrel about who'd come to who. The sea said, 'I've come up to you every day since the world was made, and you've never taken a step.' So it stopped, to see how long it'd be until it was asked.\n\nI told that to my husband. He put his boots on, and he walked down to the edge, and he asked it."),
        "true": ("\"Which one's true?\"", "I've got the oldest log. It's from a ship that was in it. There's a page for that afternoon. It says, 'Wind south-west, whole gale. Sea very high.' Then he's written, 'Sea,' and then he's stopped, and there's a blot. And then he's written, in a very neat hand, 'It has gone quiet.'\n\nThat's all there is. That's the ninth story."),
    },
    "pts_speech": {
        "say_it": ("\"Go on, let's hear it.\"", "'Good morning. My name's Mrs. Philippa Crane, and I've come to take up a position as a governess. I'm quite well. I'm only pale from the crossing.'\n\nThat's as far as I got. I was going to do the rest of it when I'd seen their faces."),
        "governess": ("\"Can you teach?\"", "I had twenty-two years in the schoolroom at Brill. Fractions, mostly. I was very good at fractions.\n\nThere are eleven children on these three ships, did you know that? They run about all day long. There's a boy of nine who thinks that a half's the big one."),
        "pale": ("\"They'd have known.\"", "Yes.\n\nI think that I did know that. I'd got the gloves, and I'd got a very big hat. I thought, if I can only get as far as the end of the dock before somebody looks at me properly, then I'll have had that. I'll have been a lady walking down a dock."),
    },
}

QUESTS = [
    Q("pts_sea_rough", "Sea, Rough", PERPETUA, "Harbormistress's", 51, 53,
      "Welcome to Dead Reckoning. You're the thirty-second, and you're the first who's ever walked in on purpose. I'll put you in the log, like this. 'One arrival, on foot, dry.' "
      "Now I'll have to give you the talk. You can walk on it. It'll hold up a cathedral. What you can't do is to stop looking at it. They go through it the way that they'd go through water, and you'll see the fins come along the road with the gravel shutting up behind them. They've got bold this year. They come right up under the decks. We've always had an understanding with them, we take one in twenty and we leave the road alone, but they're hungry, and I've had two people bitten. The gulls are after the same dinner, and a gull here weighs what I do. I'd like it to be safe to get to the pump.",
      [kill("Fin in the Road", 8, zone=R), kill("White Gull, Very Heavy", 3, zone=R)],
      "If the gravel stops moving, then you'd better stop too.",
      "That's a good bit quieter. I'll put it down. 'The sea's rough, and there are fewer fins.'\n\nI don't like it, I'll be honest with you. A fin that size ought to have small ones with it. I've been looking back through the log. My grandmother used to write them in every spring, she'd put, 'Little ones came through last night.' I can't find when I last wrote that.",
      R, nxt="pts_one_in_twenty"),
    Q("pts_one_in_twenty", "One in Twenty", TOMASZ, "Stone-Fisherman's", 51, 53,
      "She's right, there's no small ones. I've cut nine holes since the winter, and I've sat a week by each of them. I've had old fish. They come up slow, and they look at the hook, and they look at me. You start to think about what you're doing. "
      "My father showed me how to tell. You go to where the line's been, and you put your hand in as far as it'll go, and you feel for the wake. A big fish leaves a big one. A little fish, it's like a thread. I've got three holes out there, and I've lost my nerve for it. You've got younger hands. Would you put them in, and tell me if there's a thread?",
      [steps([(*AT["hole"], "It's as wide as a bucket, and the sides are smooth. You put your arm in up to the shoulder. There's a groove down there as thick as your leg, and it's old, and the edges have gone soft."), (*AT["calm"], "This one's in the black. You put your hand down, and it's very cold. Something goes by underneath, a long way off. It takes nearly a minute. There isn't anything with it."),
              (*AT["whale_small"], "There's a groove, and there's a groove, and you spread your fingers out and go round the sides, twice. There isn't a thread. You can feel a sort of a thump, though, in the stone. It's far down. It goes thump, and it stops, and it goes thump.")], "Put your hand down Tomasz's three fishing holes", R)],
      "Take your watch off first. I lost my father's.",
      "There wasn't one? You went right round the sides?\n\nI'd hoped that it might only be me.\n\nWhat do you mean, it *thumps*?",
      R, nxt="pts_property_of"),
    Q("pts_nineteen", "It Does That", XOCHITL, "Blanket-Carrier's", 52, 53,
      "There's one due. I can feel it in my teeth. There's a wind out of Azshara and there isn't any moon, and somebody over there's saying, 'We'll make good time tonight.' "
      "We've got it down to an art. Perpetua does the shouting, and Fergal does soup, and I do the blankets. What I've never had is somebody to stand at the edge. They come off the front of the ship like peas, and they lie there, and it's the noise that does it, everything with teeth comes up to see. I lost one last time. He was a purser, and he was nearly at the steps. Will you stand there for me? You don't have to be nice to them. I'll be nice to them.",
      [stand("pts_new_arrival", "Stand at the west side of the town when the next ship comes in")],
      "It'll sound like the end of the world. It's only a ship.",
      "Nineteen in, and nineteen on the deck. That's never happened before, I've got to go and count them again.\n\nThe captain's asked me how he gets off. I gave him the piece of paper. It says, 'You walk.' He's been looking at it for ten minutes. They don't mind so much about the ship, you know. It's that they'd all been in such a *hurry*.",
      R),
    Q("pts_soft_knees", "With Your Knees Soft", ROKWEZI, "Ray-Rider's", 51, 53,
      "De rays used to come up when I whistle. I had one, she was called Auntie. She had a big nick in her wing. I get on, an' I say, 'Take me round de reef, Auntie,' an' she take me round de reef. "
      "Now dey come up angry. Dey slap de ground. It ain't dem, mon, it's dat t'ing in de Eye, bangin' away all night long, it get in dey heads. I went by yesterday, an' dere was a whole flock of dem goin' round an' round, slappin' at not'in', an' dey near took a man's leg off. You can't talk to a ray when it's like dat. You got to put it down, quick, before it hurt somebody. I'd do it, but one of dem might be Auntie.",
      [kill("Malachite Ray", 8, zone=R)],
      "If you see one wit' a nick, you whistle. Two notes, up an' den down.",
      "You sure dere wasn't one wit' a nick?\n\nOh, dat's good. I ain't slept. I'm goin' to go out tonight to de quiet side, an' I'm goin' to whistle, an' I ain't goin' to be cross if nobody comes. I jus' want her to know dat I still live here.",
      R),
    Q("pts_property_of", "Property Of", BRUNNA, "Chisel-Wright's", 52, 54,
      "It thumps, does it? Then I'll tell you what it is, because I've been lying awake listening to it. It's a pump. "
      "There's a company set up in the Eye, the Grand Counter and Slab. They cut it up in sheets and they ship it off for kitchens. I didn't mind, there's plenty of sea. But I sold them their first wedges, and they're number sixes, and last week a lad came in and he asked me for a *nine*. Nobody wants a nine. You'd only want a nine for the black. They're cutting the black, they've gone right through all of it, and you don't put a pump in a hole unless it's wet. There's nowhere wet. There hasn't been for a thousand years. Get me some of the wedges off those cutters. I'd like to see how far down they've worn.",
      [fetch("ptsq_wedge", 7), kill("Company Ganger", 3, zone=R)],
      "Mind the gangers. They've got blasting powder, and they aren't careful with it.",
      "Look at that. That's a nine, and it's worn to nothing, and that's *salt* in the crack. That's wet salt!\n\nI made these. I made them good, too. Give me the whole lot, I'm going to melt them down, and then I'm going to go and sit somewhere by myself for a bit.",
      R, nxt="pts_where_they_come_from"),
    Q("pts_where_they_come_from", "Where They Come From", AURELIO, "Calm-Gazer's", 52, 54,
      "I've got something to show you, and I've not told anybody. I thought that they'd say I'd been on my own too long. You'll have to lie down on your front, and put your hands round your eyes, like that. "
      "They go down. I've been here for four years, and that's what I've seen. When they're old, when they're so old that they've gone nearly white, they turn over, and they go straight down. They don't come up. And in the spring, a long way under, there'd be a light. It was a sort of a sparkle, like breath on a cold day, and it'd come *up*. I used to stay awake for it. I thought that it was the most wonderful thing I'd ever been shown. There hasn't been one since the thumping started. Go to the edge of the Eye, and look down past the works, and tell me if you can see it.",
      [steps([(*AT["calm"], "You lie down on your front, and you put your hands round your eyes. It's black, and then it isn't. There's something white, very big and very slow, turning over. It goes down, and it goes on going down, until it's about as big as a star."), (*AT["eye_edge"], "You can see right down the hole from here, past the lamps and the ladders. It's green, and it's blue, and it's black. At the very bottom of it there's a glint, and it moves. There's a pipe going into it.")], "Look down into the sea at the Flat Calm, and at the edge of the Eye", R)],
      "Don't hurry your eyes. I gave mine a month.",
      "It *moved*, did it? Then it's water. There's still some of it that's wet, right at the bottom, and that's where they've all been going.\n\nThey go down there to be born from. I don't know how else to say it. Every one of these great stone creatures started off soft, in the dark, in the last of the sea. And they came up through all of that, and they set on the way.\n\nThey've put a *pump* in it.",
      R, nxt="pts_free_fish"),
    Q("pts_free_fish", "No Extra Charge for the Fish", TRIXI, "Saleswoman's", 53, 54,
      "Okay, so, hi. I'm off the clock. Can I ask you a thing? You know how there's sometimes a fish in the slab? We don't charge for it. It's a feature. I had a customer send one back. She said that it'd *moved*. "
      "I laughed at her. I put it out by the back stairs. I went out for a sandwich, and I had a look at it, and its eye was over here. And when I'd finished my sandwich its eye was over *here*. I've sold four hundred of those. They're in *kitchens*. I went and told Slade, and he said, 'Then it's fresh, charge extra.' I've got a quota, I've got a mother, I can't be seen doing anything. But the breakers in the Eye come down on the works every time the powder goes off, and if a few cutters were to stop turning up as well, then nobody'd be cutting any slabs for a while. That'd just be weather.",
      [kill("Slab-Cutter", 7, zone=R), kill("Breaker, Mid-Fall", 4, zone=R)],
      "I never said anything. I said, 'It wipes clean.'",
      "They've stopped the saws! It's all quiet out there.\n\nI took mine back. I carried it, it weighs as much as I do. I put it down in the road, and I sat on the step, and I ate my lunch. It took about an hour. Then there was just a fish-shaped hole in it, and a little line going off down the street.\n\nI'm writing to all four hundred of them. I've got the addresses. I'm really good at letters.",
      R, nxt="pts_down_the_shaft"),
    Q("pts_down_the_shaft", "Five Good Fathoms", PERPETUA, "Pump-Breaker's", 53, 54,
      "I've read it all out, at supper. I read them Tomasz's holes, and Brunna's wedges, and what the Brother saw. Nobody said anything. Then Gharzul stood up, and he went and got his drum. "
      "I've told him to sit down. There's sixty yards of ladder, and there's a man called Slade at the bottom of it with a cellar full of powder. A lot of people shouting isn't going to help. It wants somebody quiet. They dug straight through a grouper's house on the way, and he's wedged himself in the shaft, and he won't let anybody by, and I can't say that I blame him. But you'll have to get past him. Then there's Slade. I don't want him hurt more than he needs to be. I'd like him to stop.",
      [boss("The Grouper in the Shaft", V), boss("Ganger Holt Slade", V)],
      "Hold on to the rail. The green's slippery when it's been cut.",
      "He gave you the keys? He just gave you them?\n\nI've got him in the cabin. He's been telling Fergal about the unit price. Fergal gave him a bowl of soup, and it slid off, and it went in his lap.\n\nI've put it in the log that there isn't any Company. But I can still hear it. It's still going, isn't it? He's told us that he can't turn it off from up here.",
      V, nxt="pts_the_last_of_it"),
    Q("pts_the_last_of_it", "One Fathom, Wet", TAHOMA, "Deep Listener's", 54, 54,
      "Sit with me before you go. It won't take long. Put your hand flat. You can feel the pump, everybody can feel that. Now wait until it stops, in between. "
      "There's something frightened under it. I've been listening to that for two years, and I'd thought it was only the stone settling. There's an anchor on its way down through the black, it's been falling since the day of the storm, and it's got their chain caught round it now. There's something with needles that walks round and round in the blue. They're all of them in your road. And at the bottom there's one fathom that never turned. It's got every egg in the sea behind its back. It doesn't know that you're not one of them. You'll have to break the pump, and it'll have to be let wear itself out, like a child that won't be held. I'm sorry, but I don't know another way to do it.",
      [boss("Ninety-One Needles", V), boss("The Anchor Nobody Weighed", V), boss("The Last Wet Fathom", V)],
      "When it's finished, don't come straight up. Sit down there with it a while. It'd be rude to just go.",
      "I felt it stop. I'd got my hand flat on the green, and it went thump, and I waited, and there wasn't another one.\n\nThen there was something else. It was very slow, I had to hold my breath to be sure. In, and out. In, and out.\n\nIt's the tide, friend. It's about as big as a room. It's going in and out all by itself, down there in the dark, just as if somebody was watching.",
      V, nxt="pts_little_ones"),
    Q("pts_little_ones", "Little Ones Came Through", PERPETUA, "Night-Log's", 54, 54,
      "The Brother came running. He'd come the whole way across from the Calm, in his bare feet, and he couldn't get a word out. He just pointed down. "
      "It's coming up, and it's tonight. My grandmother says in the log that they always came through the town, right through the middle, it's the quickest way to the reef. She'd have everybody put their lamps out, and stand still. I've told them all. But some of Slade's men haven't been paid, and there's a fellow in Azshara who'll give you a gold piece for a live one in a jar. They'll be coming with sacks. I want one spring, just the one, where I can write it down. Will you stand in the square?",
      [stand("pts_all_through_the_square", "Stand in the square at Dead Reckoning while the little ones come through")],
      "Lamps out at midnight. And no boots, if you don't mind. It's for the noise.",
      "I've done the log. I'll read it to you. 'There's no wind, and the sea's rough.'\n\n'Little ones came through last night.'\n\nI've had to do that page twice. I dripped on the first one.",
      R),
    Q("pts_said_something_else", "Breakers Ahead", NED, "Lookout's", 51, 53,
      "They're still at their posts, that's what gets me. That's my ship, the red one. She went in up to the gunwales, and there were some of the crew down in the bilge, and it came in and it set round them. "
      "It didn't kill them. I don't know what you'd call it. It's got into them. They've come up out of there with a stone leg, or they're stone up to here, and they don't know what year it is. They grab hold of your coat, and they say, 'Is it land?' I tell them that it is. They've started going for people who don't answer. I sang out, you know. I did sing out. It'd be a kindness if somebody could tell them that they're relieved.",
      [kill("Crewman, Set to the Waist", 8, zone=R)],
      "You say, 'You are relieved.' They'll say, 'I stand relieved.' They've got to be let say it.",
      "Did they say it? All of them? Did a big fellow say it, with a ring in his ear?\n\nThat's Hollis, and he had the wheel.\n\nI've thought what I ought to have said. It came to me when you'd gone. I ought to have said, 'Hold on to somebody.'",
      R),
    Q("pts_whoever_has_the_watch", "Whoever Has the Watch", NED, "Relieved", 52, 53,
      "Where'd you get this? It's the captain's hand. It says, 'Whoever Has the Watch.' That was me. "
      "'If you are reading this, then we have struck, and I expect that you think it's your doing. I set the course. I was told at Azshara that there was something wrong with the water, by a fisherman, and I didn't write it down, because I didn't want to look foolish. You've got the best eyes that I ever sailed with. Look after the brass.' He's gone and left me the *brass*. The hermits have got it, they've got a whole ship's worth, they've moved into the cannons and they won't come out. I'd like to get it back. I'm going to polish it. I'm going to do the whole lot.",
      [fetch("ptsq_brass", 7), kill("Hermit in a Cannon", 3, zone=R)],
      "Stand to the side. One of them's still got a ball in.",
      "It comes up lovely, look. You can see your face in it.\n\nI've screwed it all back on. She's got her bell, and she's got her lamp, and the rail round the stern. She isn't going anywhere. I went up to the masthead, when I'd done, and I had a look round. It was a very clear night.\n\nI said, 'All's well.' It carries, out here.",
      R),
    Q("pts_three_hairs", "Three Hairs", VOGT, "Reef Surveyor's", 52, 53,
      "There, do you see it? No, you won't see it, it takes a year. Put your cheek on it, it's *warm*. I've been on this reef since the spring that I got here, and I'm telling you that it's alive, and it's stone, and it's both. "
      "I can prove it. I need seven slivers off the growing edge, fresh, and I can't cut them, because if I put a chisel to it I'd be as bad as that Company. But the gurnards scrape it. They back up against it, and it comes off on their spines. Of course, they won't hold still. And the polyps have all come out, they think it's spring, they've been fooled by the noise. Be careful of those. It feels like being slapped by a chandelier.",
      [fetch("ptsq_core", 7), kill("Rose-Quartz Polyp", 4, zone=R)],
      "Don't put them in the same pocket. They'll join up.",
      "They joined up. I put all seven in a dish and I went to find my glasses, and when I came back there was one.\n\nI've written to the Academy again. I haven't argued. I've just sent them the dish, and I put a note in that says, 'Please leave this on a windowsill, and measure it on Tuesdays.' They're the kind of people who won't be able to stop themselves.",
      R, nxt="pts_the_widow"),
    Q("pts_the_widow", "She Won't Be Set in a Ring", VOGT, "Gem-Cutter's Regret,", 53, 53,
      "I've had a jeweler here. He was a very charming man. He wanted to know if there was any amethyst. I said that there was one, and she's about nine feet across, and she's got claws. I did tell him. "
      "They call her the Widow. It's because of the husband. Somebody cut him up in the first year, he's in a crown somewhere, and she's been looking for him ever since, and she takes it out on anything that glitters. She had the jeweler's case, and she had his watch. She'd have had his buttons if he hadn't been quick. I wouldn't ask, but she's started to crush the reef to see if he's under it. She's had a whole year of my hairs in one night. There's an octopus or two gone the same way, they pick up on it.",
      [boss("The Amethyst Widow", R), kill("Carnelian Octopus", 4, zone=R)],
      "Take your rings off. I'd take everything off that you wouldn't want to lose.",
      "It's done, then. I'd got to be quite fond of her, from a distance.\n\nI found something where she used to sit. It's a claw, a small one, a male's. It's been polished. It hasn't been cut, it's just been held, over and over, until it was smooth. She'd had a bit of him all the time.\n\nI've put it back, and I've put her next to it. The reef'll grow over the both of them. I give it about nine hundred years.",
      R),
    Q("pts_it_rings", "Roof Beams", BOLO, "Kelp-Cutter's", 52, 53,
      "Can you hear that? That's a B flat. The big ones go lower. When I first came I couldn't sleep for it, and now I can't sleep without. "
      "I've had to stop cutting. It's the eels. They used to stay down in the roots, but they've come up into the stems, and they lie along them, and they're the same green. You put your hand round what you think's a bit of kelp. I've got nine fingers, look. I had ten in the spring. And the snappers have sat down on all my stacks. I want some of their shell while you're at it. Fergal's asked me for bowls, deep ones, with a lip on the one side.",
      [kill("Serpentine Eel", 7, zone=R), fetch("ptsq_shell", 5)],
      "If it's got a bend in it, and it's warm, then leave it be. If it blinks, then don't.",
      "Those'll do very well! I've cut the lip eleven degrees.\n\nI gave the first one to Fergal, and he filled it up, and he put it down on the table. It stayed where it was. He looked at it for the longest time. He called his wife out of the kitchen. He said, 'Moira, come and look at this, it's *level*.'",
      R),
    Q("pts_facing_in", "They All Turned Round", SESI, "Whale-Counter's", 53, 54,
      "I'll show you how they are. That's the old bull, he's on the outside. That's his sister. Those two are hers, and there's one that I think's only a friend. They could've run. A whale can outrun a storm. They made a ring, and they put their backs to it, and they put her in the middle. "
      "I come every day and I brush the grit off her. She's twelve feet long. I know it's silly. There's hammerheads that've been butting at the ring. It's that pump, it's got into their skulls, and they go for the nearest thing. They'd never have dared before. There's a bit out of the bull's side. He's stood there for a thousand years, and I'm not having it. And there's the jellies, they drift in over the top, and they sting her, and she can't so much as flinch.",
      [kill("Hammerhead, Living Up to It", 7, zone=R), kill("Quartz Jelly", 5, zone=R)],
      "Walk round the outside. We don't go in the ring unless we're asked.",
      "I sat with her last night. It was very still, the thumping had stopped for a minute. I'd got my hand on her.\n\nYou'll have to take my word for this. She's got a crease, just at the corner of her eye. I've brushed that crease every day for six years, and I know it as well as my own hand.\n\nIt was on the *other side* this morning. She'd looked round to see who it was.",
      R),
    Q("pts_golden", "He Goes By Like a Cloud", ROKWEZI, "Topaz-Chaser's", 52, 52,
      "You ain't seen Topaz? Oh, mon, you're walkin' along, an' everyt'ing go yellow, like somebody open a door. An' you look up, an' he's goin' by over de top of you, right t'rough de wave, an' de sun's comin' t'rough him. "
      "I used to t'ink, 'One day I'm goin' to ride dat one.' Everybody t'inks it. He's got a hook in him. I seen it. It's one of de Company's, a big iron one, wit' a chain, dey was tryin' to pull him out whole to put in a bank. He got away wit' it. It's gone bad, an' he's gone mad wit' it, an' he come down on a camp last week an' dere ain't no camp now. I don' want to ride him no more. I jus' want somebody to make it stop hurtin'.",
      [boss("Old Topaz", R)],
      "You whistle first, mon. Maybe he ain't forgot dat somebody used to.",
      "You got it out? You got de hook out, an' he *stopped*?\n\nI saw him. He come over de town, very slow, very low. It went yellow all down de deck, an' everybody look up. He went round twice.\n\nAn' dere's anot'er one behind him, wit' a big nick in her wing. Dat's my Auntie, de old *devil*! No wonder she don' answer!",
      R),
    Q("pts_nine_stories", "Nine Stories", PERPETUA, "Storyteller's", 52, 53,
      "We've a thing that we do after supper. There are nine of them, and it's one a night, and we go round. They're all about how it happened. Children always ask, and I think that it's better for them to have nine answers than one. "
      "People get very fond of their own. Fergal's is about a cook. Gharzul's has got a great deal of fighting in it, and the sea loses. I'll tell you any one of them that you like. I ought to say, before you ask, that nobody here knows. I've got the oldest log there is, and I've read it until the ink's come off on my thumb, and I don't either. I used to mind.",
      [ask("salt", "quarrel", "true")],
      "Pull that chair up. It's the other one that you want, that one rolls.",
      "That makes ten people who've read that page.\n\nI think about him sometimes, the one with the neat hand. He'd have put his pen down, and he'd have gone up on the deck, and there'd have been a wave as high as the topmast hanging over him, and not a sound. I'd give anything to know what he did next.\n\nI think that he'd have knocked on it. I think that anybody would.",
      R),
    Q("pts_speech", "A Position as a Governess", PHILIPPA, "Governess's", 52, 53,
      "Would you do something for me? It's a very small thing. I'd like you to stand there, and be somebody on a dock. "
      "I've had this speech for two years, and I've only ever said it to a barrel. I was going to be so good at it. I'd got a hat. I bought a ticket and I was too frightened to use it, so I got in the barrel instead, with the ticket in my hand, isn't that stupid? I wanted to land somewhere where nobody'd been to my funeral. And the ship stopped. Everybody else came off it screaming. I just sat there with my hat on. I thought, 'Well, I'm not there *yet*.' I've been not there yet ever since.",
      [ask("say_it", "governess", "pale")],
      "You needn't say anything. You could look as if you were waiting for somebody.",
      "Thank you. You did that very well. You looked quite pleased to see me.\n\nI spoke to Perpetua. She said that there's the sail locker, if I'd like it, it's dry. I said, 'Good morning, my name's Mrs. Philippa Crane, and I'm dead, and I teach fractions.' She said, 'Can you start on Monday?'\n\nI'd left out the hat. I'd forgotten I hadn't got it on.",
      R, nxt="pts_end_of_the_dock"),
    Q("pts_end_of_the_dock", "The End of the Dock", PHILIPPA, "Late Passenger's", 52, 53,
      "Since you've been so kind. The ticket was for Booty Bay. It's still good, it hasn't got a date on it. I'm not going. I've got the big ones at nine o'clock and the small ones at eleven. "
      "But I did promise somebody that I'd walk down that dock. It was only me that I promised. I've thought about it so often that I could draw it for you: there's the long pier, and there's a man selling fish, and it's morning. Would you go and do it? Walk all the way to the end. You could wear the hat, if you wanted. And then have a look at the sea, and tell me what it's doing.",
      [steps([(95, 36, "It's the end of the long pier. There's a man selling fish. It's morning, or it's near enough. The water's coming in under the boards, and it's going out again, and it's making a noise like somebody turning over in bed. It does that the whole time, and you'd forgotten that it did.")], "Walk to the end of the long pier in Booty Bay", "booty_bay")],
      "Hold on to the hat. I'm told that there's a breeze.",
      "And it was *moving*? All of it, all of the time? How on earth does anybody get anything done?\n\nI told the little ones. I said, 'There's a place where the sea goes up and down all day long.' They didn't believe a word of it. The boy of nine put his hand up, and he said, 'What does it do that *for*?'\n\nI said that it was a very good question. I've written it up on the board.",
      R),
    Q("pts_a_boat_with_my_name", "The Hat on the E", INES, "Net-Mender's", 52, 54,
      "There's a place in the Kelp where the stone's got a bubble in it. It's off by the far corner, and you can hear it, if you put your ear there. My husband's in it. "
      "He'd gone out to the boat for a net. He was on the bottom when it turned, he'd been diving for the anchor. No, I'm not a thousand years old. It still turns, a bit, here and there. It was a Tuesday. There was a soft place, and he'd gone down in it, and it shut. They cut in after him, and there was a bubble, and there was another one behind it, and they heard something breathing. They were so *pleased*. They came and got me. And it wasn't him. It's got his air. I've been mending nets for eight years. I'd like you to go in there and stop it, and I'd like you to bring me something of his, and I don't mind what it is.",
      [boss("What's Been Breathing In Here", A), kill("Bumphead, Dripping", 4, zone=A)],
      "The bumpheads won't hurt you if you go slowly. He used to say that they were like cows.",
      "It was in the rowboat? That's his cap. That's his *pencil*.\n\nHe'd been doing the name on the little boat, for a surprise. He's got as far as 'I, N,' and he's done the hat. He's got it the right way round.\n\nHe'd been practicing.",
      R),
    Q("pts_dare", "Right Through and Out the Other Side", GHARZUL, "Reef-Runner's", 52, 53,
      "The children here have got a dare. You go in one end of the reef, and you come out of the other, and you've got to touch the window. I'm a warrior of forty years. I've broken the gate of Theramore. A girl of seven asked me if I was scared. "
      "I said that I was busy. I've been busy for a week. I'm too *wide*. I got as far as the red part and I stuck, and I had to be pulled out by the boots, and they were all very nice about it. That's what I can't bear, everybody here's always so nice. But I saw something. There's a light in there that goes up and down. It's big, and it's pale. The gurnards were all running from it. If those children go in there now, then it'll have them. You're thinner than I am. Go and clear it out. And touch the window for me.",
      [boss("The Moon That Swam In", T), kill("Tunnel Gurnard", 4, zone=T)],
      "You'll want to breathe in at the red part. I didn't think of it.",
      "It was the *moon*? You're telling me that you fought the moon, in a tunnel, for some children's game?\n\nI told the girl. I said that you'd touched the window. She said, 'That's them. What about you?'\n\nI've had an idea. I've been to see the chisel-woman. I'm not going to make it any wider, that'd be cheating. I'm going to stop having seconds.",
      R),
    Q("pts_dont_fish", "The One They Don't Fish For", TOMASZ, "Line-Cutter's", 54, 54,
      "There's one hole that I didn't tell you about. It's out in the Calm, and it's my father's. I said that he sat for nineteen days, and he let a grouper go. That's what he told my mother. "
      "It wasn't a grouper. It's white, and it's as long as this ship. He'd got the line in his hand, and it came up under him, and it looked at him out of the one eye, and he said that it was like being read. He cut the line. He told me, 'There's one that we don't fish for, Tomek, and you leave it alone, and it'll leave us.' And it always has. But it's come in. It's followed the thumping, and it's gone wrong with it, it took a boat off the ice last night with two of the Company in it. I liked it better when I was scared of it and it was *out there*. I'm too old for this one. I've still got his knife.",
      [boss("The One They Don't Fish For", R)],
      "If it looks at you, then look back. He said that he'd wished he had.",
      "It's gone down? It turned over, and it went straight down?\n\nThen it was only old. It was on its way, and the noise had got it lost. They all go down there at the end, that Brother told me. He says that they're the ones who come up again in the spring, about as long as your thumb.\n\nI've filled in the hole. I put the knife in it first. I don't think he let it go because he was frightened. I think that it *asked* him.",
      R),
]
