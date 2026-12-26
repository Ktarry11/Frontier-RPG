"""The Long Shadow's quests, talks and scripted fights (docs/long_shadow_brief.md). Read by tools/long_shadow_data.py; half of them have something to kill or gather in them."""
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss, carry, deliver, gather

T, U, O, C, B = "long_shadow", "old_herd", "drovers_rest", "lambing_cave", "bell_cave"
(MAHALA, PAX, OSKA, INES, ZIZZLE, TOHANU, BERTIL, RUKHA, ODILE, EMEKA, AYASHA) = ("lsh_innkeeper", "lsh_shop", "lsh_smith", "lsh_hatter", "lsh_shadeseller", "lsh_keeper", "lsh_cook", "lsh_tanner", "lsh_painter", "lsh_doctor", "lsh_noon")
WENONA, PRIYA, SARN, LEW, LIDO, BOKKA = "lsh_gate", "lsh_surveyor", "lsh_lookout", "lsh_pocket", "lsh_button", "lsh_heel"
NODIN, CHENOA, VESH, KURUK, FITCH = "lsh_nodin", "lsh_chenoa", "lsh_vesh", "lsh_kuruk", "lsh_fitch"

STARTER_DROPS = {"Herd-Thief Outrider": [("lshq_iron", "Branding Iron With a Hat on It", "It's a very old one, and it's as long as you are. The mark on the end's a hat.", 0.25)]}
STARTER_IDS = {"lshq_iron": "lsh_the_brand"}
FETCH_DROPS = {
    "Glare Lizard": [("lshq_egg", "Glare Lizard Egg", "It's warm. It's rocking a bit.")],
    "Sunstruck Hyena": [("lshq_hide", "Sun-Cured Hide", "It's been out in it for so long that it's done itself.")],
    "Shade-Cutter": [("lshq_yard", "Yard of Shade", "It's rolled up and tied with string. It's cold, and it doesn't weigh anything, and it doesn't want to be rolled up.")],
    "Noon Vulture": [("lshq_lens", "Brass Eyepiece", "It's off something expensive, and it's got a beak-mark on it.")],
    "Horn-Ridge Harpy": [("lshq_plume", "Horn-Ridge Plume", "It's long, and it's grey, and there's a bit of somebody's hat stuck to it.")],
    "Blanket Moth": [("lshq_wing", "Blanket Moth's Wing", "It's as big as a tea tray, and it comes off on your fingers.")],
    "Harness-Black Kobold": [("lshq_polish", "Tin of Brown Polish", "It says 'Best' on it. There's a thumb-mark in it.")],
}
CALLED = {"Glare Lizard": "lizards", "Noon Vulture": "vultures", "Sunstruck Hyena": "hyenas", "Scorpion on the Line": "scorpions", "Shade-Cutter": "cutters", "One of His Dogs": "dogs", "Big Noon": "Big Noon", "Snip, Who Moves the Line": "Snip", "Cow That Isn't There": "cows", "Bull That Isn't There": "bulls",
          "Horn-Ridge Harpy": "harpies", "Herd-Thief Outrider": "herd-thieves", "Walking Cairn": "cairns", "The Bull With No Brand": "no brand", "Auntie Cutbank": "Auntie", "Harness-Black Kobold": "kobolds", "Kobold With a Tack": "kobolds", "Blanket Moth": "moths", "Rope Adder": "adders", "Bit of Grit": "grit", "Scrap of Shadow": "scraps",
          "Cobb, Who's Mending the Harness": "Cobb", "The Stone From His Boot": "stone", "The Echo, Which Won't Stop": "echo", "The Long Shadow, Getting Up": "shadow", "Runt of the Pack": "pack", "Grey Follower": "pack", "The Wolf He Never Caught": "wolf", "Bit of an Echo": "echoes", "Straggler": "sheep", "The Bellwether": "bellwether"}

FIGHTS = {
    "lsh_round_them_up": dict(zone="The Old Herd", at=[184, 98], radius=5, level=29, waves=[["Herd-Thief Outrider", "Herd-Thief Outrider"], ["Herd-Thief Outrider", "Herd-Thief Outrider", "Herd-Thief Outrider"], ["Herd-Thief Outrider", "Herd-Thief Outrider", "Herd-Thief Outrider"]], where="the thieves' pens in the East Box",
                              intro="Vesh puts her shoulder under the bar of the gate, and she heaves. A lot of shadows go past your feet, very fast. Somebody's shouting that those are his.", between=["\"I used to be one of you!\" Vesh shouts at them. \"I used to be better than any of you!\" She's kicked over the second gate.", "The last of them have got their ropes out. One of the ropes goes tight, all by itself, and it takes the man on the end of it over the hill."],
                              won="It's quiet, and there's only the sound of something big having a good scratch on a post. Vesh is standing in the middle of the pen with her hand held out flat. You can see the shadow of a nose in it."),
    "lsh_stitch_in_time": dict(zone="The Long Shadow", at=[26, 72], radius=5, level=31, waves=[["One of His Dogs", "One of His Dogs", "Scorpion on the Line"], ["Shade-Cutter", "Shade-Cutter", "Shade-Cutter"], ["One of His Dogs", "One of His Dogs", "One of His Dogs"]], where="the Heel, where his boots are",
                               intro="Ayasha sits down on the ground, and she takes off her shoes, and she threads the needle on the first go. \"Keep them off me,\" she says. \"I've not done a hem in years.\"", between=["\"That's one foot,\" she says. Somebody with a pair of scissors has come to see what she's worth.", "The dogs have come back. They aren't sure about her. They go round and round, and they're whining."],
                               won="She bites off the thread, and she stands up. She's four feet and a bit. She takes a step to the left. All the way across the basin, for as far as you can see, the shade takes a step to the left as well."),
}

TOPICS = {
    "lsh_wait_here": {
        "angry": ("\"He's angry. He wants somebody to pay for it.\"", "Him? I've sat in that hat for sixty years. He's never so much as let the sun in on a baby.\n\nNo. You've seen angry. Angry doesn't look down a road."),
        "hungry": ("\"He's hungry.\"", "He's a shadow, dear. He'd only want the shadow of a sandwich. I've put one out, and he's not touched it."),
        "told": ("\"He's doing what he was told. Somebody said to wait.\"", "And whoever it was hasn't come back.\n\nOh, that's it. That's just what it is. My husband went out to see to a gate. He said, 'Put the kettle on, I won't be a minute.' I had that kettle on until the bottom went out of it.\n\nIt'll wait forever, a thing like that, because nobody's told it that it can stop. And then one day it'll think, 'Perhaps he's hurt.' And it'll get up, and it'll go and look."),
        "lost": ("\"He's lost.\"", "He's the only one here who isn't. He's exactly where he was left."),
    },
    "lsh_what_color": {
        "black": ("\"It's black.\"", "You didn't look! You looked at what you thought was there. Go away, and have a glass of water, and come back again."),
        "grey": ("\"It's grey.\"", "Grey's what you say when you've got a bus to catch. Have another look. Look at the edge of it, where your boot is."),
        "blue": ("\"It's blue. It's the color that it gets when somebody's just gone out of the room.\"", "Yes.\n\nYes, it's that. It's that one exactly. I had it in my kitchen, in Marseille, on a Sunday, every time that my son went back to the ship.\n\nI've been putting in too much violet. I've been painting how it looks. You wait there, don't you move."),
        "green": ("\"It's green.\"", "That's the grass, my darling. That's only what he's lying on."),
    },
}

QUESTS = [
    # ================================================================ he's moved
    Q("lsh_over_the_line", "Over the Line", WENONA, "Edge-Walker's", 25, 28,
      "You've done the step. Everybody does it. Out there it's hot enough to split a rock, and in here there's grass. That's him, that's the Drover. He's lying on his back with his hat on, and he's two hundred paces from his hat to his heels, and there's nobody up there making him. We don't ask. You don't, when somebody's been good to you. "
      "I've got something for the Line-Keeper, and I'm not allowed to leave the gate. It's the string off my post. I tied it tight last night, right along the edge. Would you take it to him, and tell him that it was slack this morning?",
      [deliver("lshq_string", "Take the string to Line-Keeper Tohanu, in Brim")],
      "He's the one with the shovel. He'll tell you that it isn't as bad as it looks.",
      "It isn't as bad as it... it was slack? On the east side?\n\nI've got a hundred and twelve years of posts, and there's never been the width of a finger in it. I had it down to the ground settling. Then I had it down to my eyes. I'd run out of things to have it down to.",
      T, turn_in_npc_id=TOHANU, nxt="lsh_four_posts", grant_items=carry("lshq_string", "Slack String", "It's got a knot in each end, and there's a good two feet too much in the middle.")),
    Q("lsh_four_posts", "Four Posts", TOHANU, "Line-Keeper's", 25, 28,
      "There are four posts that matter. My father showed me. There's one at his chin, and one at his elbow, and one at his hip, and one down by the knee, and they're as old as the town. If it's only the ground that's moved, then they'll all be out by the same bit. I'd go and see for myself, but I'll be honest with you, I've been finding reasons not to. "
      "Would you walk down him for me, from the top to the bottom? Have a look at where the edge is, and have a look at where the post is, and just tell me the truth.",
      [steps([(147, 53, "The post's a good stride out in the sun. The edge of the shade's gone in behind it. His chin's come up off his chest."), (134, 40, "There's a gap here that you could lie down in. His elbow's bent. It didn't use to be."),
              (79, 53, "This one's just where it should be. He's still got his weight on that hip."), (58, 56, "You can't find the post. You find the hole for it. It's right in the middle of the shade, and the knee's come up over the top of it.")],
             "Walk down the Drover from his chin to his knee, and look at each of the old posts", T, wrong="You've lost your place. Go back up to his chin, and start again from there.")],
      "Don't make it nicer than it is. I've been doing that for a month.",
      "His head's up, and his elbow's under him, and his knee's bent.\n\nI've got a grandson who's not one yet. He did that on Sunday. He did it just like that. He got his elbow under him, and he got his knee up, and we all stopped talking.\n\nHe's getting up.",
      T, nxt="lsh_what_gets_in"),
    Q("lsh_what_gets_in", "What Gets In", TOHANU, "Sun-Watcher's", 25, 28,
      "Every time that he shifts, there's a strip along the edge that's never had the sun on it, and it gets the lot. The grass is dead in an hour. And there are things that live out in the Glare that have been looking at our grass for a very long time. The lizards are over the line already. They lie down on the new hot bit, and they wait for him to move again, and then they come in another yard. "
      "And there are scorpions under my posts. If you push those back out, then I've got a bit of time to think.",
      [kill("Glare Lizard", 6, zone=T), kill("Scorpion on the Line", 5, zone=T)],
      "Give your boots a shake before you put them on. I'm not joking about the scorpions.",
      "That's bought us a week. It might be two.\n\nThere's a woman out in the Glare with a lot of brass on legs. She's one of those who came from the other place. She told me in the spring that he'd get up by the autumn, and she had sums, and I told her to have a sit-down. I think that I'd better say sorry. Would you go first?",
      T, nxt="lsh_very_well_built"),
    Q("lsh_very_well_built", "Very Well Built", PRIYA, "Surveyor's", 26, 28,
      "He told me to have a sit-down! I'd got the sun at sixty-one degrees, and I'd got two hundred and four paces, and it isn't hard. He'd be as high as a church on top of another church. So then I worked out where his feet had to be, and I went over there, and it's a canyon with nothing in it. I don't get upset about that. It's only a number that I haven't met yet. "
      "But I can't tell you when unless I can see him move, and I can't see him move without my eyepieces. The vultures had them. They like anything that shines. They're up there now, and they're looking down at me with my own equipment.",
      [kill("Noon Vulture", 6, zone=T), fetch("lshq_lens", 4)],
      "I was going to say that they won't come down to you, but they will. You look like lunch.",
      "Oh, that's better. Keep still a minute, and don't breathe on it.\n\nIt's not just once a day. It's all the time. He's holding himself up on that arm, and it's shaking. If he was a person then I'd say that he'd been trying to do it for weeks, and he keeps on getting halfway, and something's got hold of him by the foot.\n\nI don't know who you'd ask about that. It isn't sums.",
      T, nxt="lsh_good_dogs"),
    Q("lsh_good_dogs", "Good Dogs", AYASHA, "Dog-Whistler's", 26, 28,
      "You'd ask me. Nobody ever does, but that's who you'd ask. I was a drover for fifty years, and I know what I'm looking at. It isn't only him, you see. He's got dogs. They've been asleep down by his pockets since before my mother was born, and they're awake now, because he is. They think that they're going to work. They're trying to round us all up. They had the baker in a corner last night. "
      "They aren't bad dogs. But they're made of the dark, and they're as big as calves, and they'll have somebody's leg off. They won't lie down for me. They might for you, if you're firm with them.",
      [kill("One of His Dogs", 7, zone=T)],
      "Say 'that'll do'. It's what you say at the end of the day. It doesn't stop them, but it's good manners.",
      "Did they lie down? Did they do the big sigh?\n\nThey'll be up again tomorrow. You can't kill a shadow, you can only settle it. That's all right. That's what I wanted to know.\n\nCome and sit here, out of the way of the door. I've been thinking about what he wants, and I'd like to hear if you get the same as I do.",
      T, nxt="lsh_wait_here"),
    Q("lsh_wait_here", "Wait Here", AYASHA, "Kettle-Minder's", 26, 28,
      "I'll tell you what we've got. He lay down, a very long time ago, and nobody knows why. He's never let the sun in on us, and he's never hurt anybody. There's something holding on to his foot. Mine went to be with him in the spring, and it didn't even wake me up to say so. Shadows don't do that. They're the most obedient things there are. "
      "And now he's sitting up, and he's got his hand over his eyes, and he's looking down the road. So what does he want?",
      [ask("told")],
      "There's tea, so take your time. You're allowed to be wrong, I've been wrong twice.",
      "There's a canyon past his heels, and all of his cattle are in it. There's a cave down there as well, and it's where he slept. I saw it once. I thought that it was a quarry.\n\nI want you to go to a man called Nodin Greathoof. He counts them. My family gave his family the job. Give him this from me, and tell him that I said it's time.",
      T, nxt="lsh_its_time"),
    Q("lsh_its_time", "It's Time", AYASHA, "Longhorn", 27, 30,
      "It's a counting-stick. There's a notch on it for each of them, and there are two hundred and eleven. When my grandmother gave the herd over, she broke it down the middle, and she kept this half, and she said that we'd send it if he ever got up. I don't think that she thought we'd have to. "
      "You go out past his heels, and it's down through the gate and along the canyon. You'll hear them before you see them. You won't see them. You'll be all right if you keep your hand out flat.",
      [deliver("lshq_stick", "Take the counting-stick to Herder Nodin Greathoof, at Spur in the Old Herd")],
      "Don't run, because you never run near cattle.",
      "Where did you get that?\n\nI've got the other half. I thought that it was for stirring paint. My father hung it up over the door, and he said, 'If somebody comes with the rest of that, then you give them whatever they ask for, and you don't argue.'\n\nHold it up. Look, it fits. There's even a bit of the bark.",
      T, turn_in_npc_id=NODIN, nxt="lsh_head_count", grant_items=carry("lshq_stick", "Half a Counting-Stick", "It's been snapped down the middle, and it's worn very smooth. You count a hundred and five notches, and a half.")),
    Q("lsh_head_count", "Head Count", NODIN, "Head-Counter's", 28, 30,
      "I do it with a lamp. You hold it low, and they come out long, and you go along and you touch each one of them on the nose. Two hundred and eleven, every night, and it's the same two hundred and eleven. They've stopped standing still for it. They can feel him moving. I had the bulls come through camp last night, and there wasn't anything there, and there isn't any camp left on that side. "
      "If they all go at once then they'll go down the canyon and straight over Brim. I need the wild ones turned back. The cows'll follow each other. You'll have to be a good deal ruder to the bulls.",
      [kill("Cow That Isn't There", 6, zone=U), kill("Bull That Isn't There", 4, zone=U)],
      "You go for the shadow, not for where you think that the bull is. I've seen a big man make that mistake.",
      "That's turned them. They've gone back to chewing.\n\nTwo hundred and ten. I've done it twice. I've always been one out, and so was my father, and we'd put it down to the light. It says two hundred and eleven on the stick.\n\nChenoa hears a bell. I've told her that it's the wind. I think I'd like you to go and ask her where.",
      U, nxt="lsh_over_the_next_hill"),
    Q("lsh_over_the_next_hill", "Over the Next Hill", CHENOA, "Bell-Hearer's", 28, 30,
      "You believe me? You're not only being kind? It's in the West Box. That's what we call it, that canyon, because there's only the one way out. There's a cave at the end with a hum coming out of it. I've stood there. I've never gone in. I was afraid that I'd find out it was the wind. "
      "It'll be the bellwether. There's one in every herd, he goes in front with a bell on, and all the rest of them walk behind him and they don't have to think. If he's been stuck in there for all this time, with nothing but echoes for company, then he'll be half mad. Fetch him out for me.",
      [boss("The Bellwether", B), kill("Bit of an Echo", 5, zone=B)],
      "Take some cotton for your ears. It's very loud when you're close. I've always wanted to know what it's like when you're close.",
      "He walked right past me. He's real, and he's got a cold nose! He went to the front, and he had a look round, and he shook himself. And all of them got up.\n\nCan you hear that? It's just here. It isn't over the next hill at all.\n\nNodin's crying, and he'll say that it's dust.",
      U, nxt="lsh_left_boot"),
    Q("lsh_left_boot", "Where He Slept", NODIN, "Camp-Finder's", 29, 31,
      "Two hundred and eleven! I'm going to have it put on my gravestone. So that's the herd seen to, and that leaves him. His shadow comes out of a cave, up at the top of the canyon. It's where he camped, and it's the last place that he stood, and a shadow's got to be fastened to something. I'd want to know what state it's in, and there are kobolds in there. They've got a boss called Cobb. "
      "My grandfather always said that he'd stopped there to get something out of his boot. If he did, then it's still going to be in there. You look for a stone. It's always a stone.",
      [boss("Cobb, Who's Mending the Harness", O), boss("The Stone From His Boot", O)],
      "Mind the ropes. They aren't all ropes.",
      "It was as big as a house, and he'd walked on that for nine hundred miles?\n\nHe sat down to get it out. That's all that it was. He'd got his boot off, and he had his foot in his hand, and he'd have been swearing. And something made him get up again, and he went off with one boot on.\n\nThere's something that'd know. It'd have heard every word.",
      U, nxt="lsh_the_whole_story"),
    Q("lsh_the_whole_story", "The Whole Story", NODIN, "Long-Listener's", 29, 31,
      "There's an echo in that cave, at the back of it, and it's a very old one. My grandfather went in there with a lamp when he was a young man, and he shouted, and what came back wasn't what he'd shouted. It was a man's voice, and it was talking to somebody. He stayed for two days. He never got to hear the end of it. He used to lie awake. "
      "It's kept all of it. It'll tell you, but you're going to have to be quite sharp with it. It gets louder, and it brings the roof down, and it's got adders all round it that've been sleeping in his ropes.",
      [boss("The Echo, Which Won't Stop", O), kill("Rope Adder", 5, zone=O)],
      "Don't shout back. It only starts it off again.",
      "He'd got it off, and he was shaking it out. And there was a calf that had gone down to the river, and it was in trouble. He could hear it. So he said to his shadow, 'Wait here, I won't be a minute,' and he went.\n\nSo that's all that it was?\n\nIt'd be a big river, for him to not come back from. I suppose that the calf would have been the size of a town.\n\nI hope that he got it out.",
      U, nxt="lsh_getting_up"),
    Q("lsh_getting_up", "Getting Up", AYASHA, "One-Stitch", 30, 31,
      "Nodin sent word. So he'd only gone back for a calf. Well, you would. I'd have gone. I'm glad that somebody's told me. Now here's the trouble. It's fastened on by one stitch, up at the mouth of that cave, and it's been picking at it. It wants to go and look for him. I don't blame it. But that's two hundred paces of dark with nothing to hold on to, and it's coming off in scraps already, and it'd go over Brim, and the Crossroads, and it'd go right on into the sea. "
      "It can't see us. It can't hear anybody who isn't him. You'll have to make the shadow sit down, and be as gentle as you can, and I know that it won't be very gentle.",
      [boss("The Long Shadow, Getting Up", O), kill("Scrap of Shadow", 4, zone=O)],
      "Stand on your own shadow if you can. It'll try to take it with it.",
      "It sat down, did it? Did it put its hand over its face?\n\nI told it. While you were in there I went and I knelt down on the edge of it, and I told it about the calf. I think that it knew. I think it's known for a good long time.\n\nIt's asking what it does now. I didn't think of that. Go and see Tohanu. He's got one idea, and I've got another, and we're too old to shout at each other.",
      T),
    # ================================================================ the choice
    Q("lsh_thatll_do", "That'll Do", TOHANU, "Post-Puller's", 30, 31,
      "I've put in a post every morning for forty-four years. You think that it's to mark where he is. It isn't, I've worked it out. They've been pinning him down. He's stayed because we've wanted him to, and we've got a town in his hat, and it's cool, and it's very nice for us. He's done his job. When a dog's done its job, then you say 'that'll do', and you let it go home. "
      "It'd be hot. We'd have to plant trees like everybody else. Ayasha thinks different, and she might be right. But if you're with me then I want the last four posts out. I'd do it, but I know the name of every one of them, and I'd stop to talk.",
      [steps([(159, 47, "You get your arms round it, and you pull. It comes up with a noise like a cork. The edge of him's gone soft."), (159, 103, "This one's got a date carved into it. It's somebody's birthday. It comes out easily."), (79, 53, "The last one on the hip. There's a sort of a sigh, and the grass all lies down, and it stands up again."), (24, 74, "There's nothing holding him now. You take off your hat, because it seems like the thing to do. \"That'll do,\" you say.")],
             "Pull up the last four of the old posts, from the hat down to the heel", T, wrong="It has to be from the top down. Start at the hat.")],
      "Once they're out then they're out. I'd want you to be sure.",
      "I was watching. It stood up, and it was the whole sky, and it put its hat straight. And then it went. It went off down the road, the same way that he'd gone, and it was hurrying.\n\nIt's stopped at the hill. It's only a bit of dark on the grass now. It'll go in the evenings, and it'll be back in the mornings, the same as any hill's.\n\nIt's going to be a scorcher. I've bought forty parasols. I'll want the shovel. Ines has got a peach stone.",
      T, requires_quests=["lsh_getting_up"], excludes_quests=["lsh_somebody_to_follow"], nxt="lsh_the_good_crook"),
    Q("lsh_somebody_to_follow", "Somebody to Follow", AYASHA, "Two-Shadowed", 30, 31,
      "It doesn't want to be let go, and nor would you. It's the shadow of a man who looks after things. It doesn't know how to be anything else. It's only got nobody to do it with. I've got no shadow, and it's got no drover. I was fifty years at it. I know the words, and I know the whistles. It's only a bit of sewing. "
      "Tohanu says that we ought to say goodbye. He's got a good heart. If you're with me then I want you down at the Heel. I'll do the stitching, and there'll be some who don't care for it, and you'll keep them off me.",
      [stand("lsh_stitch_in_time", "Hold the Heel while Grandmother Ayasha sews the shadow to her shoes")],
      "I've a good strong thread. It's what I used for the tents. But it isn't the sort that you unpick.",
      "Oh, it's heavy! It's like having somebody's coat put round you.\n\nLook, there's my hand. And there's its hand, and we're waving.\n\nI'm four feet and a bit, and I've got the biggest shadow in the world! I'm going to have to be very careful how I sit down. I'll do the mornings out by the Buttons, and I'll have it over the town by noon. Would you whistle for those dogs? I've got teeth missing.",
      T, requires_quests=["lsh_getting_up"], excludes_quests=["lsh_thatll_do"], nxt="lsh_the_good_crook"),
    Q("lsh_the_good_crook", "The Good Crook", NODIN, "Drover's Friend's", 30, 31,
      "This was by the ring of his fire, all wrapped up. It's the little one. He'd have used it for a toothpick, but it's about right for one of us. I've got two hundred and eleven head, and they've got a bellwether, and they've got a mind to travel, now that they've been told. They don't need me with a lamp. They need somebody who'll walk next to them and not hurry. "
      "There's a man at the Crossroads who's called Kele Plainstrider. He says that you don't drive them, you only walk beside them. I heard him say it once, and I've thought about it for years. I'd like him to have this. Tell him that they'll be along on Thursday. Tell him to listen for the bell.",
      [deliver("lshq_crook", "Take the good crook to Drover Kele Plainstrider, at the Crossroads")],
      "He might not believe you. Just give it to him to hold, and he'll know.",
      "It's a lovely thing. It's got a good weight. Who did you say had it before me?\n\nTwo hundred and eleven, and I won't be able to see them. And they'll be here on Thursday.\n\nI'll tell you something. I've walked that road at night, and I've had a cold nose put in my hand, and I looked down and there wasn't a thing there. I gave it a scratch anyway. I'd better put some water out.",
      U, turn_in_npc_id="xr_tf_tauren_drover", grant_items=carry("lshq_crook", "The Good Crook", "It's as tall as you are, and it's black with being held. Your shadow's holding it properly. You aren't.")),
    # ================================================================ Brim
    Q("lsh_by_the_yard", "By the Yard", ZIZZLE, "Shade-Seller's", 26, 28,
      "I've not been completely open with you. I said I'd never asked him. I asked him yesterday. I said, 'Where's it come from, all this lovely shade?' And he showed me the scissors. They cut it off the edge of him! They come in at night, and they take a strip off the arm, and they roll it up. I've got nineteen yards of that poor man in my back room. I've made a tablecloth. "
      "There's a whole gang of those cutters up along the arm, and I've paid for their boots. I want them stopped, and I want back whatever they've got on them. I'll sew it on again myself.",
      [kill("Shade-Cutter", 7, zone=T), fetch("lshq_yard", 5)],
      "I've got a goblin's conscience. It's very small, but it's got a terrible loud voice.",
      "You feel that? It's cold, and it's sort of shivering. I've been selling this to people for picnics!\n\nI took it up there last night with a needle, and I'd hardly got it down before it went back by itself. It just lay down, and it sort of tucked itself in.\n\nI'm going into awnings. I'll do nice canvas ones. I can sleep on canvas.",
      T),
    Q("lsh_along_the_dotted_line", "Along the Dotted Line", TOHANU, "Hem-Mender's", 27, 28,
      "I came out one morning, and I found a row of little chalk marks. They went right along his arm, and they were as neat as you like. It said, 'Cut here'. There's a man called Snip who runs it. He was a tailor, and he was a good one. He isn't after a strip off the edge. He's got a buyer who wants the whole hand. "
      "He'll be up on the Long Arm with his tape, and with half a dozen cutters round him. I don't like asking anybody to do this sort of thing. But he's got scissors as long as I am, and I've only got a shovel.",
      [kill("Snip, Who Moves the Line", 1, zone=T), kill("Shade-Cutter", 4, zone=T)],
      "He'll try to measure you. Don't let him do the inside leg.",
      "So that's done. Did he say who the buyer was?\n\nHe'd written it on his cuff. It's only a name, and it's got a house in Ratchet. He's an old man. He's got a garden, and it's all stone, and it's got no trees. He only wanted somewhere to sit.\n\nI'm going to write to him. There's plenty of room here.",
      T),
    Q("lsh_not_in_the_shade", "But I Was in the Shade", EMEKA, "Hammock", 25, 28,
      "Look at this one. He sat down under the brim at noon, and he had a nap, and he woke up at two o'clock, and he's the color of a brick. The shade had gone off without him. I've got forty like this. I need something to put on it, and I was always taught that you use what's growing next to the problem. "
      "There's kingsblood out along the line. It's good for the blood, and I can make a paste. And those hyenas are lying about in all of the best shade that's left, laughing at people. I can't send anybody out to rest while they're doing that.",
      [gather("herb_kingsblood", 4), kill("Sunstruck Hyena", 6, zone=T)],
      "And put a hat on. I'm a doctor. I'm allowed to say it.",
      "That's quite cold, isn't it? He's stopped making that noise.\n\nI came out here from Enugu, by way of a bus that never got where it was going. I thought to myself, 'It's a quiet town, and it's got shade, and nobody's sick. Emeka, you've been given a holiday.'\n\nThere's a great deal of sunburn in the world. I should've known. I've put the flute away. I can always get it out again.",
      T),
    Q("lsh_fried_on_a_rock", "Fried on a Rock", BERTIL, "Egg-Runner's", 25, 28,
      "I'm from Kiruna. It's a long way up. It's dark for a month. And now I cook my eggs on the ground! I've written to my mother about it, and I can't post it, but I've written it. The trouble's that I've run out of eggs. The hens won't lay, they say that it's too hot on the one side and it's too spooky on the other. "
      "But lizards will lay anywhere. They're out there on the Glare, and there's a clutch under every one of them. They don't want to give them up. I put my hand out for one, and I've got nine fingers now. It's all right, I had a spare.",
      [kill("Glare Lizard", 5, zone=T), fetch("lshq_egg", 5)],
      "Take a bag with some straw in it. They'll hatch if you put them in your pocket. Ask me how I know.",
      "You stand there, and you count to ninety, and don't start until I'm over the line!\n\nIs that ninety? Here, it's done. It's got a bit of a crust on the bottom, and the top's still soft. You've got to eat it quickly, and you've got to say something nice.\n\nI've called it a Glare Omelette. I'm not telling them what's in it.",
      T),
    Q("lsh_a_hat_that_fits", "A Hat That Fits", INES, "Milliner's", 25, 28,
      "I've lived in that man's hat for three years, and I've never paid him a cent of rent. I've been thinking about what I could do. When he sits up it's going to come off. I know hats. It's all in how it sits, and he's had it on lying down for so long that there's a flat bit at the back. So I'm going to make him a band. It'll be a good wide one, and it'll keep it on in a wind. "
      "I need leather for it, and Rukha's hasn't been out for long enough. The best stuff's still on the hyenas. They've been lying about in the sun until it's cured, with them still in it.",
      [fetch("lshq_hide", 6)],
      "The bigger they are the better. He'd take about a size four hundred, I'd say, and it's a job to find.",
      "That's lovely, and you couldn't tear it with a horse.\n\nI've pegged it out round the crown with everybody standing on the ends of it. It's only the band for a shadow, so I don't know if it's on. But I went and I looked this morning, and there's a stripe. It's right the way round. It's a bit darker than the rest.\n\nI've never had a customer who I liked so much.",
      T),
    Q("lsh_big_noon", "Big Noon", RUKHA, "Tan-Line", 27, 28,
      "I sit with half of me in the sun and half of me out of it, and I've done it for nine years, and I've got a system. There's a lion out in the Glare who's got a system too. He's called Big Noon. He lies down in the very middle of it, where there's no shade for a mile, and he shuts his eyes. Things come up to see if he's dead, and he isn't. "
      "He took two of my drying racks last week, and he was asleep the whole time. I'd like you to wake him up, and I'd like you to do it properly.",
      [kill("Big Noon", 1, zone=T), kill("Noon Vulture", 4, zone=T)],
      "The vultures follow him about. They'd know a good thing when they saw it.",
      "He was dreaming, you know. I've watched him do it. His paws go.\n\nThat's a hide and a half. I'm going to do it on the line, with one side in and one side out, so that you'd have one half gold and the other half silver.\n\nI'm going to miss looking up and seeing him there. Isn't that stupid? I hated that lion.",
      T),
    Q("lsh_size_twelve_hundred", "At Cost", OSKA, "Shoe-Measurer's", 26, 29,
      "I said that I'd do him a pair at cost. I was being funny. Then I lay awake, and I did the sum, and I think that I could do it. It'd need about four mountains. So I've started small. I've drawn it up, and I'm going to make him one nail. It's only the one. It'll be a proper one, and it'll be as long as my arm, and I'll have done it. "
      "I need iron for that, and it wants to be good. You'll find a bit of it along the edges, where he's been keeping the ground cool. It comes up cleaner there.",
      [gather("ore_iron", 6)],
      "I'll do the hammering at night. It annoys people less, and it annoys them more, depending on who you ask.",
      "Look at the length of that! I've never been so happy with anything so useless.\n\nI've taken it down to the Heel, and I've put it on the ground there, next to his foot. I didn't say anything. I felt a bit of a fool.\n\nIt was gone in the morning. There was a mark where it had been. It'd been pressed in, very carefully, with a thumb.",
      T),
    Q("lsh_what_color", "What Color Is It?", ODILE, "Edge-Painter's", 25, 28,
      "I've done him sixty-one times. They're all wrong. That one looks like a hole. That one looks like a spill. Mahala's hung that one in the inn, and people put their coats on it. It's the color that I can't get. I mix it, and it's right, and I put it next to him, and it's only paint. "
      "You've been out there, and you've walked about on him. You've got fresh eyes, and I've worn mine out. Look down, there, where it goes over your boot. Don't tell me what it is. Tell me what color it is.",
      [ask("blue")],
      "You can take as long as you want. I've been here for a year.",
      "You see it now? I took out all of the violet, and I put in a bit of my kitchen.\n\nThat's him to the life. I'm going to put it out on the line, with the edge of it just on the edge of him, and I bet you a week's wages that nobody'll be able to find it.\n\nI might not be able to find it myself. Do you know, I don't think that I'd mind.",
      T),
    Q("lsh_bottom_of_the_pocket", "The Bottom of the Pocket", LEW, "Pickpocket's", 26, 28,
      "It's a good pocket. It's deep, and it's dry, and I've never had any trouble with the neighbors. You know how there's always something in the bottom of a pocket? There's fluff, and there's a bit of string, and there's one thing that you've been looking for. I was having a dig, and I found this. It's as big as a table. "
      "It's a button. It's off his coat. Now I've had a long and very bad career, and I've never given a single thing back to anybody. I thought that I'd like to see what it's like. There's a lady in his hat who sews. Would you take it to her? If I go then she'll count her spoons.",
      [deliver("lshq_button", "Take the button to Ines Calloway, in Brim")],
      "Don't tell her who it's from. Or do, I don't mind. Tell her that he's a good-looking man, and he's not staying.",
      "It's the fifth one! There are four ponds, and there's a gap at the bottom where there ought to be another, and it's been driving me mad for three years!\n\nWho found it? Lew Tansy did? He's got my best scissors, and a spoon.\n\nI'll sew it on tonight. I'm going to need a very long needle. And you can tell him that he can keep the spoon.",
      T, turn_in_npc_id=INES, grant_items=carry("lshq_button", "Button as Big as a Table", "It's got four holes in it. You could put your leg through any one of them.")),
    Q("lsh_a_thread", "There's a Thread", LIDO, "Button-Diver's", 25, 28,
      "I dive for coins. Folk throw them in, for luck, and I fetch them out, and that's lucky for me. They go down a long way, these ponds. There's a thread at the bottom that goes from one to the next, and it's as thick as a ship's rope. I gave it a tug on Tuesday, and the whole of the ground went up, and then it went down again. I came out of there like a cork. "
      "I've not been back in. But I think that he's breathing. I'm the only one who's noticed, and I don't trust my own legs. Would you go along them for me, from the top one to the bottom one, and stand at the side for a bit, and tell me if the water moves?",
      [steps([(132, 82, "You stand at the edge of the top one. It's as flat as glass. You can see your own face in it, and then, very slowly, your face goes up."), (118, 82, "The second one's got a ring going out from the middle. Nobody's thrown anything."), (104, 82, "You sit down by the third. The grass goes up under you, and it stops for a moment, and it goes down again. It takes about as long as it takes to say your own name."), (90, 82, "The last one's lapping at the side, in and out. There's a pair of trousers here, folded up, with a sandwich in the pocket.")],
             "Go along the four round ponds, from his collar to his belt, and watch the water", T, wrong="You've got them out of order. Start again, from the one that's nearest to his hat.")],
      "And if you see a pair of trousers, they're brown, and there's a patch.",
      "He is, isn't he? In and out. I knew it. Thank you, and thank you for those, I've been behind this bush since Tuesday.\n\nI've been lying on my back in the grass at night, and I go up and down with it. I've not slept so well since I was a kid.\n\nI don't think that I'll pull on that again. I think that I'll just check that it's tight.",
      T),
    Q("lsh_throws_like_that", "Throws Like That", SARN, "Crook-Finder's", 25, 27,
      "You've seen what he's got in his hand? It's a crook. It's a good one, and it's got a nice bit of a curl to it. My gran told me that he had two, and he threw the old one at a wolf, and he missed. I said, 'How do you know that he missed?' And she took me up to that hill in the north, and she showed me the cave where he used to bring the ewes in. There's a place in the wall where he'd hung it. "
      "She's still in there. She's got a pack of her own now, and they've been coming down at night, and they sit on his arm, and they howl at him. I think that she wants him to throw something. You'd better go and be thrown at. I mean, you'd better go and see to her.",
      [boss("The Wolf He Never Caught", C), kill("Grey Follower", 4, zone=C), kill("Runt of the Pack", 4, zone=C)],
      "She'll be a good age. Don't you go feeling sorry for her until after.",
      "She went down like that? With her tongue out, and her tail going?\n\nI saw it from here. It was just as it got dark. His arm came up, and it went right back, and it threw something. It wasn't anything, it was only the shadow of a stick. And there was the shadow of a wolf, and she went over that hill as if she was a pup.\n\nI haven't told anybody else. They'd only want to come up here and sit in my hand.",
      T),
    Q("lsh_first_parasol", "The First Parasol", PAX, "Parasol-Carrier's", 25, 28,
      "For six years I had one parasol out of the box. It was for display. It's got a scalloped edge, and it's got a duck on the handle. In all of that time there's been one person who ever stopped to look at it. She's a tall lady with a lot of brass on legs, and she said that it was the only sensible thing in the whole town. She didn't have any money. She said that she'd be back. "
      "She's out there now, in the worst of it, with a hanky on her head, because she's trying to save us. I've sold two hundred this month. I'd like her to have the first one.",
      [deliver("lshq_parasol", "Take the first parasol to Priya Nandakumar, out in the Glare")],
      "Tell her that there's no charge. Tell her quickly, before I hear myself.",
      "It's the duck! I thought about that duck all through my second set of readings.\n\nHe's giving it to me? Are you sure that it was the same goblin?\n\nIt's the oddest thing. I've measured that man out there to the nearest inch, and I've been so busy wondering how he keeps the sun off all of us that I never thought to put anything up for myself.",
      T, turn_in_npc_id=PRIYA, grant_items=carry("lshq_parasol", "Parasol With a Duck on It", "It's never been opened. It's got a price on it, and it's been crossed out, and so has the next one.")),
    Q("lsh_the_east_side", "The East Side", MAHALA, "Coldwater's", 25, 28,
      "I've got nine rooms on the east side, and I've had to shut six of them. It comes in at about four in the morning now, right across the pillow. I had a fellow run down the stairs and tell me that the bed was on fire. I've put blankets up at the windows, and they've faded. They were red. "
      "There's only one thing that keeps the sun out, and I'm told that Zizzle's got it by the yard. I don't like to be seen in there. My father always said that you shouldn't buy a thing if the seller won't tell you where it came from. Would you take her this purse, and tell her that I want six windows' worth, and tell her that I'd like to know?",
      [deliver("lshq_purse", "Take Mahala's purse to Zizzle Quickshade, in Brim, and ask her where it comes from")],
      "And you look her in the eye when you ask. She goes a bit green when she's lying. She goes a different green.",
      "That's my best order this year! She wants six windows, and she wants to know what?\n\nI said that I didn't know. Didn't I say that I'd never asked him?\n\nHe comes at night, and it's always damp on the one edge, and it's always cold. And it shivers. I thought that they all did that.\n\nYou can take her the purse back. I'm going to go and ask him.",
      T, turn_in_npc_id=ZIZZLE, nxt="lsh_by_the_yard", grant_items=carry("lshq_purse", "Mahala's Purse", "It's heavy, and it's got a note in it, and the note says, 'Where does it come from?', and it's been underlined.")),
    # ================================================================ the Old Herd
    Q("lsh_nieces", "All of Her Nieces", KURUK, "Ridge-Sitter's", 28, 30,
      "I sit up here so that I can think, and I haven't had a thought all the way through since the spring. It's those harpies. They've got the whole of the west canyon, and they throw rocks. They don't throw them at the herd, because there's nothing to hit. So they throw them at me. They've had my hat three times, and it's not a very good hat. "
      "I've asked them nicely, and I've got a lump. There are feathers in my soup. If you'd thin them out, then you can keep the hat.",
      [kill("Horn-Ridge Harpy", 7, zone=U), fetch("lshq_plume", 4)],
      "They always go for the hat first. You'd do well to wear a second one.",
      "It's so quiet. I'd forgotten that you could hear the grass.\n\nI've had the thought. I've been trying to have it for a month. It's this: they aren't waiting to be told that they're dead. They know that. They've been waiting to be told that they've done well.\n\nI don't know why nobody ever says it. It only takes a second.",
      U, nxt="lsh_auntie"),
    Q("lsh_auntie", "Auntie", KURUK, "Lump-Bearer's", 30, 31,
      "I spoke too soon. They've got an aunt. She came down off the top ledge this morning, and she picked up a rock as big as I am, and she looked at it, and she put it down again and she got a bigger one. She's called Auntie Cutbank. I've heard them say it. They say it the way that you'd say 'weather'. "
      "She's somewhere along the West Canyon, and there'll be harpies with her. I've not got a lot of hill left to sit on. I'd be grateful.",
      [kill("Auntie Cutbank", 1, zone=U), kill("Horn-Ridge Harpy", 4, zone=U)],
      "Don't answer her back. I did, and she clipped my ear, and I'm seventy-six.",
      "So she's gone. Well, I'm not going to say that I'll miss her.\n\nHalf of them have packed up. The other half came down, and they're sitting on that rock there, and they look a bit lost. One of them's given me my hat back.\n\nI've told them that they can stay if they sit quietly. I've told them that they've done very well. You should've seen their faces.",
      U),
    Q("lsh_the_last_rope", "The Last Rope", VESH, "Two-Rope", 28, 30,
      "There's a gang in the East Box, and they've done what I couldn't. They've worked out that you can't put a rope on a shadow, but you can put a fence round one if you build it at noon, when they're small. They've got about thirty penned up in there. I know a buyer that they'll be going to. He makes ink. "
      "I was a thief for thirty years, and I slept like a baby, and now I lie there and I can hear them walking round and round. I'm going to open those gates. I'd like somebody there who can still see their feet when they look down.",
      [stand("lsh_round_them_up", "Stand with Vesh while she opens the herd-thieves' pens")],
      "I've still got one rope. I'm going to use it to tie the gate open.",
      "Did you see them go? They went over that fence as if it was painted on!\n\nOne of them stopped. It's that big one, the one that I had a rope on, the first night. I'd know him anywhere. He gave me a shove. It was right in the chest, and it was like a cold wind. And then he went and he stood next to me.\n\nI've got no use for this rope now. You have it. No, I'm all right. I'm just going to stand here for a bit.",
      U),
    Q("lsh_got_away", "The One That Got Away", VESH, "Never-Branded", 30, 31,
      "Everybody who's ever done my job has got one of these. Mine's got no brand on him, and no notch on anybody's stick. He's not one of the two hundred and eleven. He was running wild in this canyon before the Drover ever got here, and he's all bones now, and he goes through fences. The other herd-thieves tell stories about him. He's put nine of them in the ground. "
      "I'm not after him for money. He's been going for the calves. He'll be down the Draw, about where the grass is worst. I had one go at him in my life, and I've got a bad knee, and I'm proud of it.",
      [kill("The Bull With No Brand", 1, zone=U), kill("Herd-Thief Outrider", 5, zone=U)],
      "He'll let you get up close. That's how you know that you're in trouble.",
      "You got him.\n\nI thought I'd be pleased. I've had that bull in my head since I was twenty. I used to go to sleep working out how I'd do it.\n\nWell, I'll tell it that he got away. You don't mind, do you? It's a better story, and he'd like it more. I'll say that somebody very good came close.",
      U),
    Q("lsh_stones_on_stones", "Stones on Stones", KURUK, "Cairn-Stacker's", 28, 30,
      "When you walk past a cairn, then you put a stone on it. That's all it's for. It means, 'Somebody came this way, and they were all right.' There were nineteen of them along here, and people had been putting stones on for a thousand years. I suppose that if you tell a thing often enough that it's here, then it starts to believe you. Most of them have got up and gone for a walk. "
      "There are four that haven't. They're still sitting where they were put, and I think that they're waiting to see if anybody's coming. I can't get up there with my hip. Would you go round and put a stone on each?",
      [steps([(74, 58, "It's a small one, all tucked in under the wall. You find a flat stone, and you put it on the top. You hear it settle, like a hen."), (98, 50, "This one's right next to the cave. Somebody's put a very big stone at the bottom of it, a very long time ago. It'd take forty people to lift. You put a small one on the top."), (126, 62, "There's a nice bit of white quartz by your foot. The cairn leans over a bit, as if it's having a look."), (168, 55, "The last one's nearly fallen down. You build it up again, and it takes you a while. You put your stone on. You feel that you ought to say something, so you say that you're all right.")],
             "Go along from the West Canyon to the East Canyon, and put a stone on each of the four cairns", U, wrong="You've missed one, and it's seen you go by. Start again from the West Canyon.")],
      "It wants to be a stone that you like the look of. They'll be able to tell.",
      "That's four of them, and you put one on every time. I was watching. You went back at the last one, because your first stone was a bit plain.\n\nThat's just right. That's all that anybody's ever wanted to know. Somebody came this way, and they were all right.",
      U),
    Q("lsh_good_class_of_moth", "A Good Class of Moth", FITCH, "Moth-Boxer's", 29, 31,
      "It's wool that does it. That's the secret, it's what he had for blankets. You take moths that've been brought up on nothing but the very finest wool, for about six hundred generations, and you get a wing on them like a church window. I went in there with my net. They took the net. They ate my waistcoat off me while I was wearing it. "
      "I don't need the whole animal. I'm not a monster. I'd just like a few of the wings, for my book. And the kobolds have got a very good brown polish that I could use on the box.",
      [kill("Blanket Moth", 6, zone=O), fetch("lshq_wing", 4), fetch("lshq_polish", 3)],
      "I wouldn't wear anything woolen. I wouldn't wear anything that you're fond of.",
      "Would you look at that? It's got a border on it, and that's herringbone! It's turned into what it's been eating!\n\nI've been doing this for forty years, and I've always had them down as pests. I never thought to wonder if they liked it. That one's been to the best tailor in the world, every day of its life, for lunch.",
      U),
    Q("lsh_the_brand", "A Hat on It", "item:lshq_iron", "Hat-Branded", 28, 31,
      "It's a branding iron, and it's a very old one. The end of it's a hat with a wide brim. The outriders had been using it to poke the fire. You press it against your sleeve, and it doesn't leave a mark, but there's a small round patch of cool there, and it doesn't go away. "
      "There's a man at Spur who counts them every night with a lamp. He'd know if it was theirs. He'd probably know its name.",
      [deliver("lshq_iron", "Take the old branding iron to Herder Nodin Greathoof, at Spur")],
      "You hold it up to the sun, and there's a little hat on the ground.",
      "That's one of ours, and it was his! It's on all of them, on the left side, just at the back. You can only see it by lamplight.\n\nMy grandfather said that it isn't to say who owns you. He said that it's so if you ever get lost, then somebody'll look at you and they'll know that there's a man in a hat who's wondering where you are.\n\nYou've got one on your sleeve. Did you know? I'd leave it there.",
      U, turn_in_npc_id=NODIN),
]
