"""The Wandering Wood's quests, talks and scripted fights (docs/wandering_wood_brief.md). Read by tools/wandering_wood_data.py; half of them have something to kill or gather in them."""
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss, carry, deliver, gather

T, U, O, L, N = "wandering_wood", "winter_ground", "house_that_stayed", "hollow_log", "nest"
(HOB, TIBBY, DUNSTAN, ANSEL, PEARL, JONTY, MARIGOLD, EUSTACE, CORIN, BRAM, ROSALIND) = ("wwd_innkeeper", "wwd_shop", "wwd_smith", "wwd_walker", "wwd_crockery", "wwd_cook", "wwd_leaf", "wwd_post", "wwd_old", "wwd_teacher", "wwd_wheel")
SISSY, JORY, TUPPENCE, HESTER, GILES = "wwd_gate", "wwd_tip", "wwd_nutter", "wwd_sap", "wwd_painted"
MEG, PIET, PERCIVAL, NAN, SILAS = "wwd_scout", "wwd_ice", "wwd_clerk", "wwd_nan", "wwd_heronry"

STARTER_DROPS = {"Hallow Axeman": [("wwdq_list", "List of Trees", "It's got every tree in the wood on it, with a price. One of them's been crossed out, and somebody's written 'Sorry'.", 0.25)]}
STARTER_IDS = {"wwdq_list": "wwd_the_list"}
FETCH_DROPS = {
    "Hallow Tree-Marker": [("wwdq_paint", "Pot of Whitewash", "There's a brush stuck in it. It's gone hard.")],
    "Acorn-Fed Boar": [("wwdq_acorn", "Unchewed Acorn", "He'd been saving it.")],
    "Leaf-Pile Spider": [("wwdq_hat", "Somebody's Good Hat", "It's got a web in it, and a name-tag.")],
    "Hallow Sawyer": [("wwdq_blade", "Saw Blade", "You could cut a church in half with it.")],
}
CALLED = {"Acorn-Fed Boar": "boars", "Leaf-Pile Spider": "spiders", "Twig That Got Left Behind": "twigs", "Owl, Up Too Early": "owls", "Hallow Tree-Marker": "markers", "The Stag With a Town on His Mind": "stag", "Whitewash Pete": "Pete", "Thin Winter Lynx": "lynx", "Snowdrift With Eyes": "drifts", "Hallow Axeman": "axemen",
          "Hallow Sawyer": "sawyers", "Heron on One Leg": "herons", "Foreman Crosscut Bill": "Crosscut Bill", "The Big Drift": "Big Drift", "Mouse of the House": "mice", "Ivy Indoors": "ivy", "Bit of a Draft": "drafts", "Root in the Floorboards": "roots", "Spider Behind the Dresser": "spiders",
          "The Draft Under the Door": "draft", "Ivy, Making Itself at Home": "ivy", "The Front Tree, Holding On": "tree", "Weevil, Eating": "weevils", "Fat Beetle Grub": "grubs", "Old Weevil, Who's Nearly Through": "Old Weevil", "Egg-Thief Owl": "owls", "Jackdaw With a Blanket": "jackdaws", "The Heron Who Lost Them": "heron"}

FIGHTS = {
    "wwd_dig_her_in": dict(zone="The Winter Ground", at=[104, 46], radius=5, level=15, waves=[["Snowdrift With Eyes", "Snowdrift With Eyes"], ["Thin Winter Lynx", "Thin Winter Lynx", "Thin Winter Lynx"], ["Snowdrift With Eyes", "Snowdrift With Eyes", "Thin Winter Lynx"]], where="the front garden of the House That Stayed",
                           intro="Nan gets down on her knees in the snow, and it takes her a while. She's got an acorn in one hand and a spoon in the other. The snow at the end of the garden sits up.", between=["\"It wants to go down deep,\" she says. \"I'm not to be hurried.\" There's something thin coming over the wall.", "She's talking to it. She's telling it about the bluebells. The wind's got up, and it's got eyes in it."],
                           won="She pats the snow flat. It isn't much to look at. Then one very long branch comes down over your head, and it's slow, and it's as careful as anything, and it puts one red leaf on the top."),
}

TOPICS = {
    "wwd_ahead_of_us": {
        "lost": ("\"He got lost.\"", "Him? He's never been lost in his life. He's only ever been early."),
        "angry": ("\"He was angry with you.\"", "Trees don't get angry. They get damp. He'd have dropped a branch on me, if he'd had something to say."),
        "nan": ("\"He's taken Nan somewhere. When did you last see her?\"", "It was that night. It was the last night.\n\nShe goes up the ladder, and she says, 'Mind the step, Corin.' She's said it for seventy years, and there isn't a step. Only she didn't say it. She said, 'You've been a good boy.' I thought that she was being funny.\n\nShe was saying goodbye to me, and I went to bed."),
        "timber": ("\"The timber men got him.\"", "They'd need a bigger saw. He's as big around as the inn. You'd have heard it in Lordaeron."),
    },
    "wwd_nothing_under_it": {
        "glue": ("\"Glue it down again. You'll feel better.\"", "I did. I got the pot out. I sat there with it on my knee until it went cold."),
        "break": ("\"Break it.\"", "I've never broken a plate in my life! My hand wouldn't know how to do it."),
        "eat": ("\"Eat your dinner off it. It's what it's for.\"", "Off the good one?\n\nMy mother had it from her mother. It's got a blue bird on it. It's been stuck to that dresser for ninety years, and we'd have our tea off the tin ones, and we'd look at it.\n\nI don't think that anybody's ever had their dinner off it at all. Isn't that daft? We kept it so safe."),
        "sell": ("\"Sell it, and buy some more straps.\"", "You've been talking to that goblin."),
    },
    "wwd_what_she_wants": {
        "home": ("\"You want to go home.\"", "I am home, dear. I've got my chair, and I've got my kettle. He's my home, and he's right there with his arms round it."),
        "die": ("\"You came here to die.\"", "You're very direct, aren't you? I'm ninety-one. I'll do it when I've finished the crossword.\n\nNo, that's not it. I've got a good while yet. My mother went at a hundred and four, and she was up a ladder."),
        "still": ("\"You want to stay somewhere. You've never seen the spring in the same place as the winter.\"", "How did you know that?\n\nWe put bulbs in, you see. We put them in every year before we go, and by the time we've come home, they're over. I've planted nine thousand daffodils, and I've never seen one. Not in my whole life.\n\nI only wanted to sit in one place until something came up. I didn't mean for everybody to have to stop."),
        "sleep": ("\"You want a rest.\"", "I've had six weeks of it, and it's driving me up the wall. He won't even let me do the step."),
    },
}

QUESTS = [
    # ================================================================ it's stopped
    Q("wwd_nobody_left", "Nobody Gets Left", SISSY, "Tail-Watcher's", 10, 12,
      "It's a wood that walks. I like to get that over with. We go south in October, and we come back in April, and I'm the last one in the line, so that nobody gets left. Only we've stopped. It's been six weeks. Everybody up at the front thinks that there's something wrong at the back, and I've been stood here at the back the whole time, thinking that there's something wrong at the front. "
      "I found this on the road. It's the Walkmaster's own whistle, and he'd never put that down. Would you run it up to him, and tell him that the back's all right?",
      [deliver("wwdq_whistle", "Take the whistle to Walkmaster Ansel Thorne, in Tanglefoot")],
      "It's straight on up the middle. If the ground moves, then sit down.",
      "The back's all right? I've been sick with worry about the back!\n\nI didn't drop that. I threw it. I'd blown it every morning for a month, and I'd got up on the box, and I'd got everybody holding on to the rails with their eyes shut. And nothing happened, and they'd all look at me.\n\nI'm glad to have it, though. It might only want asking again.",
      T, turn_in_npc_id=ANSEL, nxt="wwd_under_the_wheels", grant_items=carry("wwdq_whistle", "Walkmaster's Whistle", "It's got teeth-marks in it. There are a good many of them.")),
    Q("wwd_under_the_wheels", "Under the Wheels", ANSEL, "Walkmaster's", 10, 12,
      "We've got to be ready. If he gives the nod then we've got about as long as it takes to say it, and then the floor's going up. So the wheels have got to be clear. There's boars asleep under the whole of the east side. They follow us about for the acorns. They've never had a chance to get this fat before, because they've always had to jog. And there are twigs all over the South Road. "
      "Those are the little ones. They think that they've been left behind, poor things, and they'll scratch the eyes out of anybody who comes past. I need the lot of them shifted.",
      [kill("Acorn-Fed Boar", 6, zone=T), kill("Twig That Got Left Behind", 4, zone=T)],
      "If you hear me shout 'Hold on!', then you grab something that's nailed down.",
      "That's the wheels clear, and I've had the rails polished.\n\nI got them all up on their carts, and I put my hand up, and I blew it. It was a good loud one. There was a bit of a rustle.\n\nIt was a pigeon. I don't think that it's us that he's not listening to. I think he can't hear me. I think he's not there.",
      T, nxt="wwd_toes_in"),
    Q("wwd_toes_in", "Toes in the Water", JORY, "Bridge-Finder's", 10, 13,
      "Did Ansel send you? He's got there, then. I worked it out a month ago, and I've not known how to say it. There's always one at the front. He's the old one, and he's red when the rest of them are yellow. He puts his foot down, and if it holds, then they all come after. I came down here with my lamp, the night that we got to the lake, and I looked up, and there was only sky. "
      "I've been trying to be him. I'll show you the places. I want you to stand where I tell you, and look at the ones on either side of you, and tell me what they're doing.",
      [steps([(108, 44, "These are still in step. They've got one root up, all of them, like horses. They've had it up for six weeks."), (108, 34, "They're leaning here. They're leaning so far that you want to put a hand out."), (109, 24, "This is the last of them. They've got their toes in the water. One's put a root out, and it's felt about, and it's pulled it back in again."), (105, 20, "There's a gap in the front row. It's as wide as a house. There's a hole in the ground, and there's a ladder lying next to it, and the hole's full of leaves, and they're red.")],
             "Walk up to the very front of the wood, and look at how the trees are standing", T, wrong="You've come at it from the wrong side. Start from further back, and walk up through them.")],
      "They won't mind you. They're only looking for somebody who knows the way.",
      "That's him, and that's where he was. He's gone over without us?\n\nHe wouldn't do that. He was carrying the first cart when my gran was a girl. He'd put a branch down for the little ones to get up by.\n\nAnd there was a ladder? There's only one ladder, and it's Nan Marrow's. She's lived up him since before there was anybody.",
      T, nxt="wwd_ahead_of_us"),
    Q("wwd_ahead_of_us", "Ahead of Us", CORIN, "Little Brother's", 10, 13,
      "You've found her ladder. I thought that somebody would. I went over there the morning after. I saw it lying there, and I put some leaves on it, and I came home, and I haven't said a word. They'd have asked me why. She's my big sister. She built that house up there with her own hands, and he's carried her south in it for seventy-one years. "
      "I've been sat here for six weeks, trying to think why he'd go off on his own in the night, and not wait. I can only think of silly things. You have a go.",
      [ask("nan")],
      "You say the first thing that comes to you. I won't be cross.",
      "She told him that she couldn't do it again. That'd be it. She'd have only said it to him. She wouldn't have wanted a fuss.\n\nSo he's picked her up, and he's run on ahead with her, like you'd run with a child who's got a fever. He's got her to the winter ground, and he won't put her down.\n\nAnd nobody can go anywhere, because he's the only one who knows the way. Oh, Nan, you'd be so embarrassed.",
      T, nxt="wwd_her_good_shawl"),
    Q("wwd_her_good_shawl", "Her Good Shawl", CORIN, "Shawl-Carrier's", 11, 14,
      "She's gone without her shawl. It was on the back of my chair. I'd borrowed it. It's going to be bitter over there without a wood round her. I'd go myself. I've been to the edge of the water, and I've stood there, and I can't see the bottom of it, and I'm eighty-four. "
      "There were nine of the young ones who set off to walk it. They'll have made a camp, about halfway up. Would you take this to Meg Farthing, and she'll tell you how the land lies? And if you see Nan, then you can say that I was only minding it.",
      [deliver("wwdq_shawl", "Take Nan's shawl over the water to Meg Farthing, at Halfway in the Winter Ground")],
      "It isn't deep, if you go where the red leaves are. He dropped them on the way.",
      "So that's Nan's, and she is up there? We've seen a light. We've been arguing about whether it was a star.\n\nWe walked it, you know. It's only four miles. We'd got blisters by the first one. I'd never had a blister, and I had to ask what it was.\n\nWe can't get any further than this. You'll have seen why. You'd better sit down, and get your back against something.",
      T, turn_in_npc_id=MEG, nxt="wwd_nobody_to_keep_it_off", grant_items=carry("wwdq_shawl", "Nan's Good Shawl", "It's blue, and it smells of woodsmoke. Somebody's mended it in the wrong color, very carefully.")),
    Q("wwd_nobody_to_keep_it_off", "Nothing to Keep It Off", MEG, "Halfway", 13, 15,
      "There's meant to be a wood here. It's not a hard place, when there's four thousand trees standing round the edge of it with their arms linked. The snow stops up there on the tops, and we'd be in our shirtsleeves. Well, there's only the nine of us. It all comes straight in. There are drifts that get up at night, and they come and lean on the tent. "
      "And there's lynx, and they're thin, and I've seen them counting us. There's a path to that light. If you cleared it, then I think that I could run it. I've got quite good at walking.",
      [kill("Thin Winter Lynx", 6, zone=U), kill("Snowdrift With Eyes", 4, zone=U)],
      "If a drift looks at you, then hit it. It won't be friendly. We tried being friendly.",
      "It's quieter now. I took the lamp up to the top of the rise, and I could see it quite plainly. It isn't a star. It's a kitchen window.\n\nAnd there's a tree, and he's all red. He's sat down in the snow with his back to us, and he's got the whole house in his lap.\n\nHe heard me. He pulled it in a bit closer.",
      U, nxt="wwd_hallow_and_sons"),
    Q("wwd_hallow_and_sons", "Hallow and Sons", MEG, "Saw-Stopper's", 13, 16,
      "There's something else. I didn't want to say it until you'd had something hot. Can you hear it, over there on the Side Valley? It goes 'back', and it goes 'forth'. That's a sawpit. They're called Hallow and Sons, and they've been after our wood for as long as anybody can remember, and they never could, because it wouldn't stand still. "
      "They know that it's stopped. They've got axemen, and they've got sawyers, and they've built a road to take it away on. If he won't get up, then there won't be anything for him to go back to. I want their blades.",
      [kill("Hallow Axeman", 6, zone=U), fetch("wwdq_blade", 4)],
      "You mind your fingers. They're not nice men, but they do keep a good edge.",
      "I've dropped them down a hole in the ice. They went 'ting' all the way to the bottom.\n\nThey'll have more by the end of the week. There's a young man in a very clean coat, and he came out to look at me, and he had a list. He said, 'I say, do you *live* in it?' Then he went a funny color, and he went back in his tent.\n\nI think that it's got to be you who goes up there. He shuts the door on us. He might not know you.",
      U, nxt="wwd_round_the_front"),
    Q("wwd_round_the_front", "Let the Cold In", NAN, "Marrow's", 14, 16,
      "Is that my shawl? He had it all along, didn't he, the little toad? Well, come round here out of the wind. I can't ask you in. I can't get in myself! I came out for the washing, and he's shut the door, and there's all sorts in there now. It's his roots that have let it in. I've got a draft that's as big as a horse in my front room. I've got ivy in the kitchen, and I only offered it a chair. "
      "I'd like my kettle back. Go in by the cellar, and see to those two, and if there's any mice, then you can see to them as well. Wipe your feet.",
      [boss("The Draft Under the Door", O), boss("Ivy, Making Itself at Home", O), kill("Mouse of the House", 5, zone=O)],
      "The third stair squeaks. I like it to, so don't you go and mend it.",
      "You've let some warm back in! I can see it on the windows.\n\nHe knows that you're in there. Did you feel it, the whole house give a bit of a squeeze? He's not cross, he's frightened. He's five hundred years old, and he's never been frightened before, and he's not got the knack of it.\n\nSomebody's going to have to make him let go. I can't do it. I've tried being sharp with him, and he only cries, and it's leaves everywhere.",
      U, nxt="wwd_let_go"),
    Q("wwd_let_go", "Let Go", NAN, "Front Tree's", 15, 16,
      "He's up in the loft, the most of him. That's where he comes in. I used to lie in bed up there, when I was a girl, and there was a branch that he'd put through the window, and he'd rock me with it. He'll be holding on up there with everything he's got. You can't talk to him, he's not listening, and he's got it into his head that if he lets go then something's going to happen to me. "
      "Something is going to happen to me. It happens to everybody. I don't mind it nearly as much as he does. You go up there and get that tree's arms off my roof, and don't let him hurt you.",
      [boss("The Front Tree, Holding On", O)],
      "Tell him that I'm only outside. Tell him that I've got my shawl on.",
      "I heard that from here! That was him sitting down, that was. That was all of the plates.\n\nHe's put his arms down. You can see the sky over the chimney. I'd forgotten that there was one.\n\nThere, now, you silly old thing. You carried me all of this way. I'm all right. I'm right here.\n\nHe wants to know what to do. So do I, if I'm honest. Would you give me your arm? I'd like to sit on that wall.",
      U, nxt="wwd_what_she_wants"),
    Q("wwd_what_she_wants", "What She Wants", NAN, "Wall-Sitter's", 15, 16,
      "I told him that I couldn't go south again. I've been thinking about why I said it. It's my hips, and it's the noise. Every October I've got to take the clock down, and tie up the cups, and I've done it for ninety-one years, and I lay there on that last night and I thought, 'I can't.' But it isn't only that. It's something else, and it's been at the back of my mind for so long that I've gone past it. "
      "You're young, and you've not been told what I'm like. What do you think that an old woman wants?",
      [ask("still")],
      "Have a biscuit while you think about it. They're a bit frozen.",
      "It's all because of the daffodils! There's four thousand trees stood in a lake with one foot up, and it's because I never saw a daffodil!\n\nWell, now we know. So that's what wants sorting out.\n\nThere's Corin, he's come over. He's walked it, on his own, at his age, and he's soaked. He's got an idea, and I've got an idea, and I've not lost an argument to him since he was four. You'd better hear the both of us.",
      U),
    # ================================================================ the choice
    Q("wwd_her_own_wheels", "Her Own Wheels", CORIN, "Cart-Builder's", 15, 16,
      "I walked it! It came up to my chin at one bit. I thought to myself, 'If she can do it for seventy years with a house on her back, then I can do it the once.' I want her home with us. I don't want to wave to her every April. She can't manage the ladder, and she can't manage the swinging about. So we'll put it on wheels. We'll have the whole house down out of him, and it'll have springs on. "
      "She'd have her own front door at the bottom, and she'd be warm, and he can walk next to her and look in at the window. And I'll come back with her in March, just the two of us, for the daffodils. Dunstan says that he can do it. He'll want good ash for the axles, and there are sawyers sat on the best of it.",
      [gather("wood_ashwood", 5), kill("Hallow Sawyer", 5, zone=U)],
      "She'll say no. She always says no first. But if you bring the wood then I'll know that you mean it, and there's no going back on it.",
      "Look at her go! She's got it rolling, and she's shouting at the lad on the brake.\n\nIt's got springs, and it's got a rail all the way round, and she's had them paint the door blue. He's walking right beside it. He's got one twig on the windowsill. He's not letting on, but it's there.\n\nShe said, 'You've been a good boy, Corin.' I said, 'Don't you ever say that to me again.'",
      U, requires_quests=["wwd_what_she_wants"], excludes_quests=["wwd_dig_her_in_quest"], nxt="wwd_hold_on"),
    Q("wwd_dig_her_in_quest", "Something Coming Up", NAN, "Daffodil", 15, 16,
      "I'm stopping here. There, I've said it, and nobody's died. It's a good house. It'll stand up perfectly well on the ground, they mostly do. He'll go and get the others, and they'll come in all round me, as they always have, and I'll have the best winter I ever had. And then in April they'll be off home, and I'm going to stand at that gate and I'm going to wave. "
      "And then it'll be quiet, and I'll get to see what comes up. But he won't go unless there's somebody to leave me with. So I've got an acorn. It's one of his. If I get that in by my front step, then he'll know that I'm not by myself. There's a good deal out there tonight that'd like to stop me. Would you stand by me while I dig?",
      [stand("wwd_dig_her_in", "Stand in Nan's front garden while she plants the acorn")],
      "I shan't be talked round. My brother's been trying since he was four. You'll want to be sure, too.",
      "That's in, and that'll be as high as my knee when I'm a hundred.\n\nHe put his leaf on it, did you see? That's his last one. He's been hanging on to that since October.\n\nI'll write to you about the daffodils. I'll be the first person in three hundred years who's been able to. I'm going to count them. I'm going to sit on that wall with a cup of tea, and I'm going to count every single one.",
      U, requires_quests=["wwd_what_she_wants"], excludes_quests=["wwd_her_own_wheels"], nxt="wwd_hold_on"),
    Q("wwd_hold_on", "Hold On", ANSEL, "Wood-Walker's", 15, 16,
      "He came back for us. It was just as it got light. He came up out of the lake, all red, with the water running off him, and he went along the front row, and he touched every one of them on the shoulder. And I'd lost my whistle! I'd lost it again! I didn't need it. I got up on the box, and I shouted. I shouted 'Hold on!' and the whole floor went up, and there wasn't a dry eye or a whole plate in the place. "
      "I found this in the last of the leaves. It's a flower. It's still growing. It must've come with us all the way from home. There's a lady in the Undercity who had a flower shop, once, somewhere called Bristol, and she's only got dried ones now. I think that somebody ought to give it to her while it's up.",
      [deliver("wwdq_flower", "Take the flower, in its pot, to Charlotte Webb in the Undercity")],
      "Keep it out of the wind, and talk to it if you can. It's come a long way, so hold on to it.",
      "Is that real? Oh, give it here. Oh, it's got a bee in it!\n\nI've not seen one with its feet in some dirt since I came here. I do them dry. They're very nice, they last, and they're what's wanted. I'd forgotten that they've got a smell.\n\nIt won't live down here. I'm not going to pretend that it will. It's got about a week. So I'm going to shut the shop, and I'm going to put it on the counter, and I'm going to have it for a week.",
      T, turn_in_npc_id="ucf_tf_earth_florist", grant_items=carry("wwdq_flower", "One Late Flower", "It's yellow. It's in a teacup, and the teacup's got a strap on it.")),
    # ================================================================ Tanglefoot
    Q("wwd_nothing_under_it", "Nothing Under It", PEARL, "Ambry", 10, 13,
      "I've got a pot of glue on the stove, and I've had it there for forty years. Everything in this house has got a dab on it. You'd not believe what a wood does when it gets up in the morning. I've seen a piano go past that window. And it's all just been sitting there for six weeks, and I don't need to. I took the good plate down last night. I put it on the table, with nothing under it. I keep on going in to look at it. "
      "It doesn't move. I don't know why that should make me want to cry. What would you do with it?",
      [ask("eat")],
      "Don't touch it. No, I'm sorry, you can touch it. That's what I mean, you see. You could just pick it up.",
      "I had an egg off it, and a bit of toast. There's a blue bird under there, when you've finished. It was looking at me the whole time.\n\nI'll glue it down again when we go. I'll have to. But I'm going to get it off every Sunday.\n\nMr. Ambry had his off a tin one, and he sulked. So he's having it next week.",
      T),
    Q("wwd_catch_his_round", "Catching His Round", EUSTACE, "Runner's", 10, 13,
      "I'll tell you how it works. I get here, and it's gone. I follow the holes. I get to about here, and I'm out of breath, and I haven't got any, I haven't had any in years, and I throw the sack at the last cart and I shout 'Post!' I've never had to go up to a door before. I went up to all of them, and I knocked, and people gave me tea. "
      "I've got one left, and it's been in the bottom of the bag for two years. It's for a Mr. P. Hallow, Junior, and it only says 'Near the Wood'. Well, he'll be near it now. I've got a bad leg from all the tea. Would you do me this one?",
      [deliver("wwdq_letter", "Take the old letter to Mr. Percival Hallow, Junior, at the Side Valley in the Winter Ground")],
      "You've got to shout 'Post!' It isn't delivered if you don't.",
      "It's for me? It's my own handwriting.\n\nI wrote to a tree. I was nineteen. I'd seen it go by, from the window of Father's office, the whole wood of it, with the lamps lit, and people waving. I wrote and I asked if there was any room. I never heard, and I thought, 'Well, that's what comes of being silly.'\n\nIt never got there. It wasn't that they'd said no. You'll have to excuse me. I think that I need to go and stand outside.",
      T, turn_in_npc_id=PERCIVAL, nxt="wwd_very_neat_writing", grant_items=carry("wwdq_letter", "Letter, Two Years Late", "It says 'Not Known at This Address' on it. It says it eleven times, in eleven different places.")),
    Q("wwd_very_neat_writing", "Very Neat Writing", PERCIVAL, "Second Son's", 13, 16,
      "I did the papers for this. There's a contract, and it's got a seal on it, and it's all quite in order. It says that a wood which has stood in one place for forty days is timber, and it's been forty-three. I found that law myself. Father shook my hand. He'd never done that before. I've been looking at it all night, and there's a mistake in it. I put it in, just now, with my own pen. I've made the 'forty' into a 'four hundred'. "
      "He won't take my word for it. But he'll listen to the Walkmaster of the place, if he had it in his hand. Would you give it to him? You'd better go quickly, before I turn into myself again.",
      [deliver("wwdq_contract", "Take the contract to Walkmaster Ansel Thorne, in Tanglefoot")],
      "I've blotted it. It's the first blot I've ever made. I'm rather proud of it.",
      "Four hundred days? We've never stood still for four hundred days in our lives!\n\nSo they can't touch it. It says so here, and it's got a seal on, and it's in the most beautiful writing. Who did this?\n\nIs he the one in the clean coat? You tell that lad that there's a bunk over the bakery. It's a bit warm, and it swings. You tell him that we'd have said yes.",
      U, turn_in_npc_id=ANSEL, grant_items=carry("wwdq_contract", "Contract With a Blot on It", "The 'four hundred' is very slightly darker than the rest of it.")),
    Q("wwd_heap", "All in One Heap", MARIGOLD, "Leaf-Counter's", 10, 12,
      "I count them, and I write it down, and then I tell people that it's fine. It's what trees do. They go to sleep, and they drop them, and they grow some more. But they do it walking. They've never had to do it standing up. I think that some of them have forgotten that they've got to stop somewhere in the end. There are three who've let go of everything. "
      "I've got a bell for each of them. You tie it on low down, and if they so much as twitch in the night then I'll hear it. I can't reach, and I can't look at them for very long. Would you go round with these?",
      [steps([(142, 60, "This one's bare. You tie on the bell, and you put your hand on the bark, and it's cold. You leave your hand there for a bit."), (176, 102, "There's one leaf left on it, right at the top. You tie the bell on. It rings once, and there isn't any wind."), (68, 134, "You can't find anywhere to tie it. Then there's a twig, about as high as your knee, and it's got a bud on it. It's as tight as a fist, and it's green.")],
             "Tie Marigold's bells onto the three bare trees, going round from the north-east", T, wrong="She said that you've got to go round in the right order, or she'll not know which is which. Start again in the north-east.")],
      "Tie it in a bow. They'll want to be able to get it off.",
      "There was a bud, and in November?\n\nI've got to write that down. I haven't got a column for it. I'll put it at the top.\n\nThey aren't dying. They've only stopped waiting. They thought, 'Well, if this is where we are, then this is where we are,' and they've had a go at it. That's braver than any of the rest of us have been.",
      T),
    Q("wwd_lunch", "He's Looking at My Lunch", TUPPENCE, "Swineherd's", 10, 12,
      "They're good pigs, when they're walking. You don't have to do anything, you only whistle. But they've had six weeks of lying down, and they've finished all of the acorns, and the boars have started to look at things. They've had a fence. They had the vicar's boots. There's a few that have got a hoard. They're sitting on it, and they've gone nasty. "
      "I need those acorns back. There's got to be some that go in the ground, or there won't be a wood in a hundred years. I don't suppose that they've thought about that.",
      [kill("Acorn-Fed Boar", 5, zone=T), fetch("wwdq_acorn", 5)],
      "If he takes your lunch, then you let him have it. I didn't, and look at my sleeve.",
      "There's five good ones! I'll do these myself. You put them in with your thumb, about as deep as your nail, and you say sorry for the wait.\n\nWe always do it as we go. There's oaks from here to the sea, all in a line, and folk wonder who planted them.\n\nHe's still looking at my lunch. I've cut it in half. I think that we're friends now.",
      T),
    Q("wwd_left_right", "Left, Right, Left, Right", BRAM, "Oakley's", 10, 12,
      "I've lost the class. I haven't mislaid them, they're all here, but they've lost the thread, and they're asleep. It's the owls. They nest in the tops, and when we're on the move they sleep right through it, they like the rocking. Well, there isn't any. They're up all day, and they're in a filthy temper, and they've been in through my window and had the chalk. "
      "I've got a small girl in there who hasn't slept for three nights, because one's been sitting on the end of her bed and staring at her. I'm a peaceful man. I've brought you a stick.",
      [kill("Owl, Up Too Early", 7, zone=T)],
      "Look bigger than you are. That's what it says in the book. I did it, and I fell off the desk.",
      "There's not a peep. They've all got their heads down on their arms. I've not got the heart to wake them up.\n\nI've been thinking about what I'll do for geography. I'm going to do 'here'. I'm going to ask them to draw me what's out of the window, and when they've all drawn it, I'll say, 'Now what's behind it?'\n\nWe've never been anywhere for long enough to find out.",
      T),
    Q("wwd_what_was_dropped", "What Was Dropped", ROSALIND, "Picker-Up's", 10, 12,
      "It's hats, mostly. You lean out, and you wave, and off it goes. I've got a cart for them. It's all labelled. When we stopped, I put the cart down over by the West Grove, and I went to have a sit. I went back for it on the Thursday, and there was a heap of leaves on it, and the heap had legs. There are spiders in there now, and they've got into the hats. They're wearing them, for all I know. "
      "It's thirty years of people's best hats, and I've promised them back. I'm not afraid of a horse, and I'm not afraid of a fire. I don't do spiders.",
      [kill("Leaf-Pile Spider", 7, zone=T), fetch("wwdq_hat", 4)],
      "If it's a leaf then it'll crunch. If it doesn't crunch, then run.",
      "That's Mr. Fennel's, and that's the vicar's. This one's a baby's. He'll be forty now. I'm still going to give it to him.\n\nI've had an idea, while I've been sat here. If we don't go this year, then I'm going to put them all out on the grass, in a row, and people can come and find their own.\n\nI've never seen anybody's face when they got it back. I'm always behind.",
      T),
    Q("wwd_lean", "You've Got to Lean", JONTY, "Soup-Stirrer's", 10, 13,
      "I've been cooking on a slope for twenty years, and I never knew that I was. I've got one arm that's longer than the other. It's all gone flat, the soup's as flat as that lake, and people are leaving it. It wants something with a bit of a kick in it, to make up for the floor. "
      "There's briarthorn, and it grows along the bottoms of the trees, wherever we've been standing about. It'll have your fingers, but you put a bit of it in, and you'd swear that the room had moved. I'd need about four good bunches.",
      [gather("herb_briarthorn", 4)],
      "Don't lick your thumb afterwards. I did, and I walked into the lake.",
      "Give it a stir. No, the other way. Now stand on one leg, and have a spoonful.\n\nThere, you went over to the left! You felt it, didn't you? That's a proper soup, that is. That's a soup with somewhere to go.\n\nThey've all come back in. They're all leaning. Old Corin's got his eyes shut, and he's smiling, and he's got hold of the rail.",
      T),
    Q("wwd_straps", "Straps for the Cat", TIBBY, "Loosestrap's", 10, 13,
      "I'm not a sentimental goblin. I've got stock. I've got nine hundred straps out the back, and I've got a cat who's never been so relaxed, it's disgusting. But I had an order come in, and it was before we stopped, and it's paid for. It's for one big strap, and it's to go right round a clock. It's for Nan Marrow. She always gets a new one in October. "
      "I'm not having it said that Tibby Loosestrap took money for a strap and didn't deliver. Those nine who walked it went and left me a note, and they'll be up there without a thing tied down. You give it to Meg, and tell her it's for the clock, and tell her that she'll know when.",
      [deliver("wwdq_strap", "Take the clock strap to Meg Farthing, at Halfway in the Winter Ground")],
      "There's no refund on it. You can tell her that as well.",
      "It's for Nan's clock? She'd be the only person in the world who'd remember that at a time like this. Or Tibby would.\n\nWe've got no need for it here. The ground doesn't go anywhere. I put my cup down on it, and I still look back at it, to see if it's stopped where I left it.\n\nI'll keep it for her. She'll need it for the trip home. There, I've said 'the trip home'. I hadn't said it before.",
      T, turn_in_npc_id=MEG, grant_items=carry("wwdq_strap", "Strap for a Clock", "It's got a brass buckle on it, and it's lined with felt, so that it won't scratch the wood. It must've taken her a week.")),
    Q("wwd_something_wonderful", "Something Wonderful", HESTER, "Sapwife's", 10, 12,
      "There's an old one who fell over. It'd be four hundred years ago. He's lying out at the end of the West Grove, and they walk round him, every time, and they go a bit slowly when they do. I go and sit with him. I've had my ear against him for years, and there was never anything to hear. There's something now, and it's munching. It's got a hundred weevils in there with it. "
      "I don't like to grudge anything its dinner. But if he goes, then they'll have nothing to slow down for. There's an Old Weevil who's been at it for longer than any of them. If you stopped him then the rest would lose interest.",
      [boss("Old Weevil, Who's Nearly Through", L), kill("Weevil, Eating", 5, zone=L)],
      "It's a good big door. You'll not need to duck. He was a big tree.",
      "I can't hear a thing, and that's the best sound in the world.\n\nHe'd got to within a yard of the end? All of that way, in the dark? What did he think there was?\n\nI went round there, to the end that he was going for. I moved the ivy. It's just the sky, and the lake, and all of our lights coming on. I'd say that he'd have been quite pleased.",
      T),
    Q("wwd_white_crosses", "White Crosses", GILES, "Woodward's", 11, 13,
      "I'm the woodward. It's an old job. You walk round, and you look at each one, and you say good morning. Last week they started to have crosses on, in whitewash. They come over the lake at night, in little boats, and they go along the High Groves and they put a cross on every tree that's straight. I washed them all off. I was up until four. They were back on by breakfast. "
      "They're called markers. They work for a timber firm. They aren't very big, but there's a good few of them, and they've got hatchets. I want them off my trees, and I'd like the paint.",
      [kill("Hallow Tree-Marker", 7, zone=T), fetch("wwdq_paint", 4)],
      "They'll try and put one on you. Don't stand up too straight.",
      "That's a lot of paint. I know just what to do with that.\n\nI was up all night again, but I didn't mind it. I've put a cross on everything. I've done the inn, and I've done the pig. I've done forty rocks, and a duck, and I've done the end of the lake. If they come back for what's got a cross on it, then they'll have to take the lot.\n\nI did one on my own front door. It looks quite smart.",
      T, nxt="wwd_second_coat"),
    Q("wwd_second_coat", "Second Coat", GILES, "Whitewasher's", 12, 13,
      "They've sent the big fellow. He's called Whitewash Pete, and he's got a brush that you'd paint a barn with. He's not fooled. He came by at dawn, and he looked at the pig, and he laughed. He's going along the High Groves with a few of the markers to carry for him, and he's doing them all over again, and he's doing it properly. It's two coats, and it's got glue in it. "
      "If that dries then I'll never get it off. I went and I stood in front of the big maple with my arms out. He painted round me.",
      [kill("Whitewash Pete", 1, zone=T), kill("Hallow Tree-Marker", 3, zone=T)],
      "He's quick for his size. You watch the bucket. He throws it.",
      "It's still wet! I got it off with my sleeves.\n\nThat's the outline of me, on that maple. I couldn't bring myself to do that bit. You can see where my arms go, and my hat.\n\nI came by this morning to say hello to it, and it'd moved. It wasn't much. One of the branches had come down, about so far, and it's round the shoulders.",
      T),
    Q("wwd_late", "We're Late", SISSY, "Antler-Follower's", 12, 13,
      "There's a stag who comes with us. He's got leaves on his antlers, and he's older than the inn. He goes up and down the line at night, to see that we're all keeping up. I've always felt better for knowing that there were two of us. It's sent him wrong, the stopping. He thinks that it's our fault. He's got all of the lost twigs going along behind him. He's up at the Front of the Wood, and he puts his head down, and he drives people into the water. "
      "He put the whole of the choir in the lake. He's only trying to get us going. But he's as big as a cart, and he'll drown somebody.",
      [kill("The Stag With a Town on His Mind", 1, zone=T), kill("Twig That Got Left Behind", 4, zone=T)],
      "I've always said good night to him. I'd like you to say it for me.",
      "Did he lie down, or did he fall down?\n\nI heard him last night. I was sat here with my lamp, and I heard those feet go past, very slow, all the way up the one side and down the other. There wasn't anybody there. There were just some leaves.\n\nI said, 'It's all right, they're all in.' I felt him stop, and I felt him think about it. Then he went off to bed.",
      T),
    # ================================================================ the Winter Ground
    Q("wwd_four_hundred_laps", "Four Hundred Laps", PIET, "Elfstedentocht", 13, 15,
      "In Friesland there's a race. You go round eleven towns, on the ice, in one day, and it's two hundred kilometers. It has to be cold enough. I've waited for it since I was a boy. It was going to be that winter. They'd measured it. I'd got my skates on my back, and I got off a bus, and I was here. So I've made my own. It's star-shaped, and it's got thirteen ponds, and I've given them all names. "
      "But a race isn't a race if there's just the one. I've been winning for six weeks, and I've been losing as well. Would you do a lap? You only have to touch the four corners, and come back to me.",
      [steps([(104, 81, "You're off, and you go across the first of them on your behind. There's a flag stuck in the snow, and it says 'Sneek' on it."), (128, 95, "You've got the hang of it, and then you haven't. This one's called 'Stavoren'. Somebody's cheering, and it's him, and he's right behind you."), (128, 121, "Your legs have gone. This one's 'Dokkum', and there's a cup of something hot standing on a stone, and you drink it without stopping."), (104, 134, "It's the last one. He's on your shoulder, and he's laughing, and you both put your heads down, and you go over the line on your faces. It says 'Leeuwarden' on the flag.")],
             "Race Piet round the star, by the north, the east and the south", U, wrong="You've cut a corner. He says that they'd have your name off the list for that. Go back to the north one.")],
      "Bend your knees, and lean into it, and don't think about anything but soup.",
      "By a nose! It was your nose!\n\nDo you know what they give you? It's a little cross. It's about as big as a coin. It doesn't matter if you won it, everybody who gets round before midnight has one. I made one out of a button, in case that anybody ever came.\n\nHere, it's yours. I've been round four hundred times on my own, and I think that was the first one that counted.",
      U),
    Q("wwd_on_my_ice", "One Leg", PIET, "Ice-Sweeper's", 13, 15,
      "They stand on it! I sweep it in the morning, and I come back with my skates on, and there they are, in the middle of my ice, with one leg up. They're herons, and they're waiting for fish. I've tried to explain that it's frozen. They look at me as if it's something that I've done. I came round the bend on Monday, and there was one stood right in the fast line, and I've got a beak-mark in a place that I won't tell you about. "
      "They're half starved, and they're spiteful with it. There's a few that won't be moved. I'd like to have my corner back.",
      [kill("Heron on One Leg", 6, zone=U)],
      "Go for the leg that's down. The other one's only for show.",
      "It's as clean as a plate. Listen to that, that's the sound of nobody on it!\n\nThere's a thing I've noticed, though. They all stand the same way. They're all looking down at that end, to where the wood comes in. I thought that they were looking for fish.\n\nI cut them a hole, down in the corner that I don't use. It's only a small one. I've called it 'Hindeloopen'.",
      U, nxt="wwd_the_right_place"),
    Q("wwd_the_right_place", "The Right Place", SILAS, "Tick in the Box", 13, 15,
      "My great-grandfather started this book. Every year there's the day that the herons came, and there's the day that the wood came, and it's never more than a week. It's been six weeks. There's an old hen heron who's got a nest up here, in that great big hollow stump. She lays three, every winter, with four thousand trees standing round her. She's laid them. She's sat there, and she's got her neck in a knot. "
      "She's stopped knowing who's a friend. There are owls after the eggs, and she's going for the owls, and she's going for me. If you can calm that heron down, then I might be able to get a blanket over them.",
      [boss("The Heron Who Lost Them", N), kill("Egg-Thief Owl", 5, zone=N)],
      "Don't look at the eggs. She'd never forgive you.",
      "They're still warm! There's three of them. I put my own coat round them, and she let me. She put her beak down on my shoulder. It weighs a good deal, does a beak.\n\nI told her that it's the right place. I've got it written down. I read it out to her, all the years, back to the beginning. She seemed to like it.\n\nThere's one that's got a crack in it. You can hear tapping.",
      U),
    Q("wwd_crosscut", "Measure Twice", PERCIVAL, "Hallow's", 15, 16,
      "Father isn't here. He doesn't care for the cold. He's sent Crosscut Bill. He's our foreman, and he's cut down more trees than there are, if you see what I mean. He doesn't believe in paper. I showed him the contract, and he ate it. He says that he's got forty men and a deadline, and he's going over that lake on Friday with a two-man saw, and he does both ends himself. "
      "I can't sack him. I've had a go at it. I went in there, and I said, 'You're dismissed,' and he patted me on the head. He'll be down on the Side Valley with his axemen. I'd be very much obliged if you could dismiss him.",
      [kill("Foreman Crosscut Bill", 1, zone=U), kill("Hallow Axeman", 4, zone=U)],
      "You ought to know that he's paid by the foot. He'll look at you, and he'll do the sum.",
      "They've all gone home! They looked at Bill, and they looked at me, and I said, 'You're all paid until Christmas.' I haven't the faintest idea if that's true. They gave me three cheers.\n\nFather'll be furious. I found that I'd thought of that, and I was still standing up.\n\nI've kept one saw. I'm going to make a bed. It'll need to be quite a narrow one. I'm told that it swings.",
      U),
    Q("wwd_big_drift", "Over the Top of the Door", MEG, "Snow-Clearer's", 15, 16,
      "You know how the drifts get up and wander about? There's one that they all stand back for. I saw it on the first night. I took it for a hill. It comes down off the Upper Vale when the wind's in the north, and it lies down on something, and in the morning there's only a smooth place. We had ten tents. We've got nine. It's all right, he was out looking at the stars. "
      "It's working its way along to Nan's. He's got his back to it, and he won't see it coming. I'm not having the Big Drift lie down on that house.",
      [kill("The Big Drift", 1, zone=U), kill("Snowdrift With Eyes", 4, zone=U)],
      "Tie a rope to yourself. Tie it to something that isn't also snow.",
      "It went down like a roof coming off! We felt it here. Everybody's cup jumped, and all of them put a hand out for it without looking, all nine, at the same time. We laughed until we couldn't stand up.\n\nWe've got the tenth tent back. It'd been keeping it. It's as good as new, and it's a bit stiff.\n\nThe wind's gone round. It smells of leaves. Does it smell of leaves to you?",
      U),
    Q("wwd_the_list", "The List of Trees", "item:wwdq_list", "Price-Taker's", 13, 16,
      "It's a list of trees. It goes on for pages and pages, and it's in beautiful writing. There's an ash, and there's a maple, and there's a price next to each of them. It gets to the end, and there's a big one there, and it says 'Red, and very old, and there's a house in it'. There was a price next to that. It's been crossed out, hard enough to go through the paper, and it says 'Sorry' over the top. "
      "There's a man in Tanglefoot whose job is to say good morning to every one of them. He'd want to see their names, even if it's only this.",
      [deliver("wwdq_list", "Take the list of trees to Woodward Giles Coppice, on the High Groves of the Wandering Wood")],
      "You fold it up small. It's quite heavy, for a piece of paper.",
      "They've got them all down. He's got a price on that ash? She's the best tree to climb in the wood. My dad proposed to my mum up her.\n\nI've been meaning to do one of these for years. I've got them all in my head, and I'm not going to be here for as long as they are. I'm going to use the back of it.\n\nI'll leave the prices off. What does that say at the bottom, 'Sorry'? I'd like to know who's sorry. You'd better tell him that he's down as well. I'll put him between the birches.",
      U, turn_in_npc_id=GILES),
]
