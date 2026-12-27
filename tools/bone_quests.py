"""The Bone Country's quests, talks and scripted fights (docs/bone_country_brief.md). Read by tools/bone_data.py. About half of them have something to kill or gather in them.

HOW IT GOES. You learn some manners, and you learn that he's moving. The hand's closed by nine feet since the spring. Everybody's got an idea about it: the Order thinks that he'll get up, and the goblin wants to sell him by the bucket. You go into the leg, and you stop it
from healing any further than it should. And his hand's still closing. It isn't the leg at all. He wants something to hold.
"""
from tools import handbuilt_home_bone as TW
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss

R, L, E, K = "bone_country", "long_bone", "ear", "knuckle"
(YOLANDA, CHIDI, SIGRUN, RUTH, COLETTE, ZEKANI, MOKRA, ALDOUS, WENONA, RADEK, NIBS) = ("bnc_innkeeper", "bnc_shop", "bnc_smith", "bnc_mayor", "bnc_setter", "bnc_troll", "bnc_orc", "bnc_undead", "bnc_tauren", "bnc_carver", "bnc_goblin")
IGNACIO, AOIFE, MEENAKSHI, TORVALD, KWAME = "bnc_teeth", "bnc_ribs", "bnc_basin", "bnc_hand", "bnc_break"
AT = TW.SPOTS

STARTER_DROPS = {"Brace That Walks Its Rounds": [("bncq_plate", "Brass Plate Off a Brace", "It says, 'If found, please return to him.'", 0.12)]}
STARTER_IDS = {"bncq_plate": "bnc_if_found"}
FETCH_DROPS = {
    "Grub in the Meal": [("bncq_meal", "Sack of Fine Meal", "It's as soft as flour, and it's a good deal older.")],
    "Hip-Socket Crab": [("bncq_salt", "Cake of Hip Salt", "It's faintly blue, and it's got a claw mark in it.")],
    "Tooth-Puller in a Kerchief": [("bncq_chip", "Chip Off a Tooth", "It's as big as your hand. It'd make a very good doorstop, and that's what it was going to be.")],
    "Red-Leaf Hart": [("bncq_velvet", "Strip of Red Velvet", "He'd rubbed it off on a rib. It's as warm as a glove.")],
}
CALLED = {"Vulture With a Favorite Rib": "vulture", "Rust-Coat Hyena": "hyena", "Grub in the Meal": "grub", "Bone-Boring Beetle": "beetle", "Spinner in the Ribs": "spider", "Red-Leaf Hart": "hart", "Leather-Wing Out of the Eaves": "leather-wing", "Hip-Socket Crab": "crab", "Eel on the Cord": "eel", "Ridge-Back Goat": "goat",
          "Tail Rattler": "rattler", "Tooth-Puller in a Kerchief": "kerchief", "Orderly on the Long Shift": "orderl", "Brace That Walks Its Rounds": "brace", "Old Patience": "Patience", "The One That Got the Kneecap": "kneecap", "Splinter": "splinter", "Splint Number Nine": "Number Nine", "The Red, Coming Back": "red",
          "What Knits at Night": "knit", "Doctor Achterberg, Who Set the Leg": "Doctor", "What's Making Him Better": "making him better", "The Earwig, Fully Grown": "earwig", "What Cracks the Knuckles": "fist", "Wax Mite": "mite", "Grit in the Joint": "grit"}

FIGHTS = {
    "bnc_better_soon": dict(zone=TW.NAME, at=AT["break"], radius=6, level=49, waves=[["Orderly on the Long Shift", "Orderly on the Long Shift"], ["Brace That Walks Its Rounds", "Orderly on the Long Shift", "Orderly on the Long Shift"], ["Brace That Walks Its Rounds", "Orderly on the Long Shift", "Brace That Walks Its Rounds", "Orderly on the Long Shift"]], where="the Break in the Long Thigh",
                            intro="It's six o'clock. They come out in a line, two and two, in clean aprons, and they stand round the Break with their hands folded. There must be sixty of them. \"Better soon,\" they say, all together. Then one of them sees Sister Colette standing next to you. \"She isn't on the rota,\" he says. \"Matron, there's somebody here who isn't on the *rota*.\"",
                            between=["Sister Colette's reading to them out of the book. It's the Order's own book. \"'He was restless when the weather changed,'\" she says. \"That's the first Doctor, he wrote that. The leg was *broken* then. Did none of you ever wonder?\"", "Kwame's got the tar pot out. He's painted a line across the ground. \"This is where the bridge was,\" he says. \"I'd like you all to keep to your own side of it.\""],
                            won="Some of them have sat down. A big man with a mop's got his face in his apron.\n\n\"We only wanted him to be comfortable,\" he says.\n\nSister Colette sits down next to him. She doesn't say anything. After a while she takes the other end of the mop."),
    "bnc_something_to_hold": dict(zone=TW.NAME, at=AT["palm"], radius=6, level=50, waves=[["Bone-Boring Beetle", "Bone-Boring Beetle", "Leather-Wing Out of the Eaves"], ["Bone-Boring Beetle", "Leather-Wing Out of the Eaves", "Bone-Boring Beetle", "Leather-Wing Out of the Eaves"], ["Brace That Walks Its Rounds", "Bone-Boring Beetle", "Brace That Walks Its Rounds", "Leather-Wing Out of the Eaves"]], where="the middle of the Open Hand",
                                  intro="They've carried it all the way from Brow on forty shoulders, and they've set it down in the middle of the palm. It's a stone, a big round gray one, and it's got blankets on it. They'd lit fires round it all day so that it'd be warm.\n\nAnd then the ground tips. All round you, very slowly, five white hills start to lean in. Everything that's ever lived in the cracks of him comes running out.",
                                  between=["You can't see the sunset any more. You can't see the road. There's only a gap at the top, and there's a star in it. \"Stand still,\" says Uncle Torvald. \"Everybody stand very still. He won't hurt us. He knows that we're here.\"", "Somebody's started the song. It's the skipping song, about the bridge. It's a silly tune. There are nine hundred people, and they all know it."],
                                  won="The fingers come down round the stone, one after another. The little one goes last. There's room for a person to stand, in between, and there's a person standing in every gap.\n\nHe holds it. You can feel him holding it. And then there's a sound that goes all the way up the arm, and along the ribs, and out over the Teeth, and it's got sand in it, and it goes on for a very long time.\n\nSomebody whispers, \"What was that?\"\n\n\"He's let his breath out,\" says Zekani."),
}

TOPICS = {
    "bnc_two_hundred_and_eleven": {
        "walk": ("\"How did he walk?\"", "Slowly. He'd had that leg for a long while before it went for good. You can see it in the hip, he'd been favoring the one side. I'd say that he'd come a very great distance on it.\n\nHe lay down here. He didn't fall. You don't fall with your cheek on your arm."),
        "hand": ("\"What about the hand?\"", "It's the left, and it's held out. That's what I could never get to fit. If you lie down to sleep then you'll tuck it in, everybody does.\n\nI've drawn that hand sixty times. The thumb's worn. It's worn on the *inside*, just there, quite smooth, as if there'd been something rubbing on it for years and years.\n\nI used to have a wife who'd do that. With her thumb. When we were walking."),
        "what": ("\"So what is he?\"", "I don't know.\n\nI've been dead for thirty years, and I've spent twenty of them on this. There isn't another one. There's no tooth, there's no track. I've written to everybody. There's one of him.\n\nWell. There's one of him *here*."),
    },
    "bnc_eleven_years": {
        "mean": ("\"What does the Order want?\"", "They want him to be better! That's the whole of it. There isn't a wicked one among them. They'll sit up all night with him, and they'll hold a lamp, and they'll cry if a strap slips.\n\nYou try saying it to them. 'What happens to Brow?' They look at you as if you'd asked what happens to the *bandage*."),
        "doctor": ("\"What's the Doctor like?\"", "He never raises his voice. He'll remember your birthday. He's got a cot in there, by the wall, and he sleeps with his hand on it.\n\nHe'd had a little boy, before, with a leg. I don't know any more than that. He told me once, at about four in the morning, and he never said it again."),
        "left": ("\"Why did you leave?\"", "I was doing the straps, on the ninth. It's a Tuesday, I'm all by myself. And he *twitched*.\n\nIt went right up my arm. And I thought, 'Oh, he can feel this.' All of these years. We'd never asked him. We'd been pulling on him for a hundred years, and we'd none of us ever asked him if it hurt."),
    },
}

QUESTS = [
    Q("bnc_say_sorry", "Say Sorry First", IGNACIO, "Tooth-Sweeper's", 47, 48,
      "Mind your head! That's an eye tooth. You'll have come in off the sands, and I don't suppose that anybody's told you the rules. "
      "There's only the two. You call him 'Himself,' and you say sorry before you cut. It's easy enough, and you'll be doing it without thinking by the end of the week. I've got him looking lovely, for all the good it does. It's what comes in after me. There's a vulture on every molar. They've each got a rib that they like, and they sit on it and they wait, and I don't know what for, they've missed him by three thousand years. And the hyenas come in to chew. You can't blame them. If you were a hyena you'd think that you'd died and gone to Heaven. I don't want them put off their food for good. I only want them to go and do it somewhere else.",
      [kill("Vulture With a Favorite Rib", 7, zone=R), kill("Rust-Coat Hyena", 5, zone=R)],
      "Wipe your feet on the way past. That's not a rule, it's only for me.",
      "Now, that's a *smile*. You can see right to the back.\n\nI'll tell you a thing. I was up on the ladder while you were out, doing the big one. I said, 'Open a bit wider for me.' I always say it, it's a joke, I've said it every day for thirty years.\n\nYou'd better go up and see the Headwoman.",
      R, nxt="bnc_the_chalk_marks"),
    Q("bnc_the_chalk_marks", "Three Chalk Marks", RUTH, "Measurer's", 47, 48,
      "Shut the door. I don't want this all over the town, and it'll be all over the town by supper. I'm told that you've met Ignacio. Did he tell you what he said to it, and what it did? "
      "I don't hold with gossip. I hold with chalk. Last month I went out by myself, on a donkey, and I put a mark on the ground at the end of the thumb, and I put one at the hip, where the salt starts, and one at the Break. I drew a line round him, the way that you would with a pencil. I'd like you to go and look at them for me. I want to be told that I'm a silly old woman. I'd like that better than anything.",
      [steps([(*AT["thumb"], "Here's the chalk. It's a neat white line, and it's got an 'R' next to it. The end of the thumb's on the other side of it. It's nine feet on the other side of it, and there's a groove in the ground where it's been."), (*AT["basin"], "The mark's here, at the edge of the salt. The bone's gone up off the line by about a hand's breadth. While you're looking at it, it comes back down."),
              (*AT["break"], "There's a chalk line, and it says, 'Gap, eleven inches.' There isn't a gap. You run your thumb along it. It's warm, and it's perfectly smooth, and then under your hand something ticks.")], "Look at the Headwoman's chalk marks at the thumb, the hip and the Break", R)],
      "Take the donkey. She knows the way, and she's very discreet.",
      "It's moved by nine feet, then.\n\nWell, I'm not a silly old woman, then. That's a pity.\n\nThere are nine hundred and four of us. There's a baby due on Sunday. We've got the one road, and it goes out between his *teeth*. No, I'm quite all right. Pass me my hat.",
      R, nxt="bnc_two_hundred_and_eleven"),
    Q("bnc_two_hundred_and_eleven", "Two Hundred and Eleven Bones", ALDOUS, "Anatomist's", 47, 48,
      "She's sent you to me. That's what they do when they're frightened. They come up here, and they look at my drawings, and they say, 'But he can't get *up*, Mr. Grange?' And I've always told them that there's nothing to do it with. There's no muscle, there's no sinew. You can't lift your arm with a bone. "
      "I'm not so sure about it now. I've been sitting here since you came in, and I've been looking at number fifty-six. It's all here. I've got it to the nearest inch. You can ask me anything that you like about him, and I'll tell you, and I'd be grateful, as a matter of fact. I find that I notice things when somebody else is asking.",
      [ask("walk", "hand", "what")],
      "Don't lean on number nineteen. It hasn't been glued.",
      "She used to do it with her thumb. I hadn't thought of that in years.\n\nIt's nothing to do with it, I don't expect. I'm going to make a note of it, all the same.\n\n'The left hand's held out. It isn't reaching. He'd *let go*.'",
      R),
    Q("bnc_flour_and_grubs", "It's Softer Than Flour", CHIDI, "Button-Maker's", 47, 48,
      "I'm out of meal. I can't press a button without meal, and I can't do lime, and there's a woman coming in on Friday for four gross of small whites. It's only bone dust. It blows down off him, and it lies about on the flats, and you go out with a shovel. "
      "It's grubs that've done it. They used to be about so big, you'd put one on a hook. They've had something richer to eat this year. There's one out there as long as a sofa, and it came up through the bottom of the cart, and it had the shovel. They line their holes with the very best of it, you'll find a sack's worth in every one. Then there are beetles coming in after the grubs. I'm not a brave man. I'm in *buttons*.",
      [fetch("bncq_meal", 7), kill("Bone-Boring Beetle", 4, zone=R)],
      "They can't see you. They can feel you, though, so I shouldn't jump about.",
      "Look at that! You could powder a baby with it. That's come down off the shoulder, that has.\n\nI pressed one, just to try, while you were washing your hands. It came out perfect. I've put it on the scales three times. It's heavier than it was when I put it down.",
      R),
    Q("bnc_first_three_woods", "They've Got Wider", AOIFE, "Rib-Walker's", 48, 49,
      "I'll show you. That's my stick, it's four feet long, and it's been four feet long since I was ten. From the third rib to the fourth it's always been twenty-two sticks. You count it, go on. It's twenty-three and a bit. "
      "And they're all upset. You would be. There are spiders up in the rafters who'd got a thread from the one side to the other, their grandmothers had put it up, and they've all snapped. They're coming down and going for anybody who walks underneath. And there's a kind of a leather-wing that sleeps in the eaves of him, right up in the curve, and they've been shaken out in broad daylight. I can't get in to do the coppicing. Mind the harts, they're only rutting. I've had a word with the harts.",
      [kill("Spinner in the Ribs", 6, zone=R), kill("Leather-Wing Out of the Eaves", 4, zone=R)],
      "You'll want to look up. Everybody looks where they're putting their feet, and that's how it gets you.",
      "I've done them all again. Twenty-three and a bit, and twenty-three and a bit, and twenty-two. Then I sat down to have my sandwich, and I did it again, since I'd got the stick.\n\nIt was twenty-two and a bit. And it was twenty-three.\n\nIt's going in and out. You don't *think* that he's, no. No, he can't be. There's nothing in there but trees.",
      R, nxt="bnc_a_warm_glove"),
    Q("bnc_a_warm_glove", "As Warm as a Glove", AOIFE, "Coppicer's", 48, 49,
      "I've changed my mind about the harts. I don't want them hurt more than you can help, but I've got to have some of that velvet. They rub it off on the ribs, every year, and it hangs there in strips, and it's as red as a letterbox. "
      "It's for Yolanda's niece. The baby's due, and it's always been the first thing that they're wrapped in, here. It's from *him*, you see. You take your first look at the world, and you're looking at the inside of his head, and you're wrapped in something that he kept warm for you. That's how I came in, and my mother's still got it. They're not giving it up this year. They've got their heads down, all of them, and they've gone wild. And there are goats up on the ridge that've started to come down into the trees after the new bark.",
      [fetch("bncq_velvet", 6), kill("Ridge-Back Goat", 4, zone=R)],
      "If you can get it off the bone, then do. It's usually got a hart on the other end of it.",
      "It's lovely, that, you go on and feel it. You'd never think that it'd been outdoors.\n\nI've thought about what I'd save. If we'd got to run, I mean, and there was only the one cart. Everybody's doing it. You go into a shop and there's somebody standing there looking at a clock.\n\nI'd take the velvet. And then I thought, 'And leave him out here with nobody?'",
      R),
    Q("bnc_a_foot_of_water", "Up and Down by a Foot", MEENAKSHI, "Salt-Raker's", 48, 49,
      "Watch the wall. Watch my mark. The water's up to it now, so you count to thirty, slowly. There, do you see? It's gone down again. That's a *lake*. That's four acres of water, and it's going up and down like somebody's chest. "
      "I'm not sentimental, it's only salt. But the crabs don't like it, they get left high and dry, and then it all comes back in over their heads, and they've taken it out on us. They've had two rakes and a boot. They've got the best of the salt cakes tucked in underneath them, too, out of spite. And there's eels been coming down out of the canal, with the push of it. You touch one of those, and your whole arm goes. Raj had one round his ankle, and he kicked himself in the head.",
      [fetch("bncq_salt", 7), kill("Eel on the Cord", 4, zone=R)],
      "Do it when it's going out. I'd say that you've got about thirty seconds.",
      "That's a good clean cake. I can get forty pence for that.\n\nI did a thing last night. I felt a fool. I couldn't sleep, so I came down and sat here, and I breathed in when it went up, and I breathed out when it went down.\n\nI've not slept like that since I was a girl.",
      R),
    Q("bnc_good_night", "He Kept It", ZEKANI, "Listener's", 48, 48,
      "I been t'inkin' about it. Twenty year I say good night to him, an' it come back up de hole, 'Good night.' It's only an echo, mon, I ain't stupid. But you get used to it. An' den it stop comin' back. "
      "So I go in. I get as far as de drum. An' dere's somebody *talkin'*, very low, very quick, on de other side. It ain't him. I know what he sound like, he don't sound like not'in'. It's an earwig. It got to be twenty foot long. It been in dere since before anybody, an' it been tellin' him t'ings. I heard some of it. It say, 'Dey don't care about you. Dey cut you up for *buttons*.' You go in dere an' you shut it up. An' mind de mites.",
      [boss("The Earwig, Fully Grown", E), kill("Wax Mite", 4, zone=E)],
      "It goin' to talk to you too. So you got to sing. It don't matter what, I do de one about de goat.",
      "It's gone quiet. It's a *good* quiet, now.\n\nI go in after you. I sit down by dat round window, an' I say, 'We say sorry first, mon, every time. You must've heard us.'\n\nAn' I wait. An' I say, 'Good night.'\n\nIt come back. Only it ain't an echo. It's about an hour after.",
      R),
    Q("bnc_all_one_night", "It Used to Be a View", TORVALD, "Palm-Dweller's", 48, 49,
      "Come and stand in my door. You're looking west. My father put the door there on purpose. You'd have the one finger on your left, and the one on your right, and the sun'd go down right in the middle, like an egg into a cup. "
      "That's my whole sky now, that bit there. We've packed twice. Kirsten's unpacked it all again, she says that he's never dropped anybody yet. I'd like to know what it sounds like inside. If I had a stiff finger then I'd know that it was going before you could see it. There's a gap in the joint, over there, and you can get in. You'll hear them, they go off like cannon. There's something in there that does it. It's got a fist. And there's a grit in the joint that's worn itself up into a sort of a man.",
      [boss("What Cracks the Knuckles", K), kill("Grit in the Joint", 4, zone=K)],
      "If it starts to close while you're in there, then come out. Don't stop for your hat.",
      "Not a crack. I've had my ear on the wall all this time.\n\nHe's still closing, though. It's only that he's doing it quietly. I'd thought that it was a fist, you know. I'd thought, well, he's angry, and I'd be angry.\n\nYou don't make a fist like *that*. My granddaughter does that. She'll do it when she's asleep, and you put your finger in.",
      R),
    Q("bnc_beetles_in_the_beams", "I Lost a Bet", MOKRA, "Cutter-Boss's", 48, 49,
      "I'm down fourteen silver on that thumb. You want work? I've got work. I've got forty cutters standing about with their hands in their pockets, since the saws won't bite. "
      "It isn't only the saws. It's the beetles as well, they bore into him. They've always done it, and you'd get the odd hole. But he's gone soft and new just under the skin, and it's like bread to them, and there are thousands. They'll have that finger off him if they're let. I know what you're going to say. If the finger comes off, then it can't close. I thought about it. I'm not proud of it. I stood there with a saw in my hand, and I said sorry, and I couldn't do it. I'd only have been saying it to the *finger*. Go and kill me some beetles.",
      [kill("Bone-Boring Beetle", 9, zone=R)],
      "Turn them over. There's nothing on the bottom of a beetle.",
      "That's a good deal better. Look, that hole's closing already. It's like watching paint dry, if you're a very patient painter.\n\nI'll tell you what gets me. There's my mother's initials on that knuckle, she cut there. They'd worn nearly flat. I went by this morning, and you can read them.",
      R),
    Q("bnc_the_other_end", "Down by the Tail", YOLANDA, "Innkeeper's", 49, 50,
      "It's my brother. He would go and live down at the tail. 'It's quiet,' he says. 'You get the sun.' And I've had no letter in nine days, and he always writes, he can't cook, and he likes me to feel sorry for him. "
      "It's twitching, or that's what the carter says. It's only the last three joints, and it's only at night. But there's rattlers under every one of those bones, and they've never liked being disturbed, and they've got two heads each, so that's twice the temper. The carter won't go past the ninth joint. If you'd clear a way through, then he'll take a pie down with him. I've got it in the oven. You can tell my brother that I'm not worried. You can tell him that it's steak.",
      [kill("Tail Rattler", 8, zone=R), kill("Rust-Coat Hyena", 4, zone=R)],
      "You'll meet a hyena or two, but it's the rattlers that I'd mind. They can only strike with the one end at a time. It's working out which that's the trouble.",
      "He's all right? You're telling me that he's *fine*?\n\nHe says what? 'It's rather nice, it rocks the bed.' It's been nine days! I'll kill him myself.\n\nHe's asked for another pie.",
      R),
    Q("bnc_a_business_matter", "A Business Matter", NIBS, "Prospector's", 48, 49,
      "I'm being *robbed*, that's what's happening! I had it all worked out. There's a gang of fellows in kerchiefs who've been at the teeth, and they've been getting eleven gold apiece for the chips, and it's not even *legal*. And did they come to me? They did not. "
      "Now, I've had my differences with the Headwoman. She's got a very hard hat. But I've lived here for six years. I've got a shelf. You go and take those chips back off them, and I'll see that they get stuck back in where they came from. I'm not charging. I don't want it getting about that I'm not charging. I went by there on Tuesday to have a look at the damage, professionally, and I looked up, and I don't mind telling you that I got something in my eye.",
      [fetch("bncq_chip", 7)],
      "They've got pry bars. I sold them the pry bars.",
      "That's the lot! That's all of them. Ignacio's up there now with a pot of glue.\n\nI had a cable from Steamwheedle. They've gone up to *ninety* on the marrow. Ninety gold a bucket!\n\nI sent one back. It says, 'NOT FOR SALE STOP HE IS USING IT.'",
      R),
    Q("bnc_if_found", "If Found, Please Return", CHIDI, "Returned", 49, 50,
      "Where did you get this? That's a maker's plate. That's off one of the Order's braces. 'If found, please return to him.' There's some more on the back. It's an address, it's Steamwheedle Port. "
      "I'd always thought that they made those things themselves. It says, 'Fittings by Marguerite, the Quay.' They'll be marching about all over the country with her name on them, and I don't suppose that she knows. She might know how to switch them off. It'd be worth your asking. I'd go, but I've got four gross of small whites. You could give her a comb for her trouble, I'll put one in the box. It's out of the shoulder, and it's the nicest one that I've got.",
      [steps([(80, 30, "She's about ninety, and she's got a leather apron on, and she's mending a doll's leg. She looks at the plate for a long time. 'He came in with a drawing,' she says. 'He'd made it so small, on the paper. He said that it was for somebody who couldn't get up. I thought that it was for a *child*.' She writes something on a card. 'It's the third buckle,' she says. 'You just let it out a notch. Nobody could walk with it as tight as that.'")], "Ask at Steamwheedle Port about the maker of the braces", "steamwheedle_port")],
      "It's on the quay. You'll smell the leather.",
      "The third buckle? As simple as that?\n\nI'll take the card round to Sister Colette. She'll want to do it herself, I think.\n\nDid she like the comb? She put it straight in? Well, that's very nice.",
      R),
    Q("bnc_old_patience", "It Always Knew You'd Stop", IGNACIO, "Broom-Bearer's", 48, 48,
      "There's one of those vultures that I didn't tell you about, since I didn't want you to run into it on your first day. It's a blue one, and it lives out on the Meal. We call it Old Patience. "
      "It doesn't chase you. It'll come down about a hundred yards off, and it folds its wings, and it looks at you, and it's got a very kind sort of a face. And you think, 'I'll just sit down for a minute.' There was a carter, and there was a man with a mule. I've felt it myself. I'd had bad news. I looked up, and there it was on the fence, and it moved over to make room for me. I'm sixty-four, and I've got two teeth left to do today. I'm not ready to sit down. You go and tell it.",
      [boss("Old Patience", R)],
      "Whatever you do, don't sit down, and I don't care how tired you are.",
      "It's really gone, then?\n\nI feel about ten years younger. I've done five today. I've never done five.\n\nHe's got one at the back that I've never been able to reach. I think I'm going to go and borrow a ladder.",
      R),
    Q("bnc_give_it_back", "The Best Jaw in the Country", KWAME, "Bridge-Keeper's", 49, 49,
      "He'd be better by now if it wasn't for the knee. Mr. Grange'll tell you. There's a hole on his chart, and it says 'fifty-seven,' and there's nothing drawn in. There ought to be a kneecap. "
      "A hyena got it. I don't mean three thousand years ago, I mean my grandfather saw it. It was lying loose, it was about as big as a cart, and a pup came by and picked it up, and it wouldn't put it down. It's never put it down! It's grown up round it. It's as big as a horse, and it goes round the Long Thigh with a kneecap in its mouth, growling. I've got no bridge. I haven't got anything to do. I'd like to give him back his *knee*.",
      [boss("The One That Got the Kneecap", R)],
      "I've tried a stick. It looked at the stick, and it looked at me.",
      "You've got it! It's all over teeth. Here, take the other end.\n\nMr. Grange came down with his pencil. We put it back between us, it took eleven of us with ropes. It went in with a sort of a *click*, and everybody looked at each other.\n\nHe's put the number in. He did it in ink.",
      R),
    Q("bnc_got_under_something", "It's Been in There for Years", TORVALD, "Splinter-Puller's", 49, 50,
      "Would you look at the end of the middle finger? It's gone red. You wouldn't think that a bone could go red. It's as tight as a drum, and if you put your hand near it then you can feel it throb. "
      "He's got a splinter. I'm not being funny. It's a great long white thing, off some other bone, I think, and it's worked its way in under there, and it's got up and it walks about, and then it goes back in and it *leans*. I had one once in my thumb for three days, and I'd have bitten anybody who came near me. He's had that for longer than we've had a town. If you were lying there, and you couldn't say. You'd close your hand, wouldn't you?",
      [boss("Splinter", R)],
      "Get hold of it low down, and pull it straight. If it snaps then we'll never get the rest of it out.",
      "It's all come out in one piece. Look at the *size* of it!\n\nIt went down in about an hour. It's gone quite white again. Kirsten put some butter on it.\n\nHe hasn't stopped, though. I'd hoped that it was that. He's slowed down a bit, like you do when it's not hurting. But he's still reaching for something.",
      R),
    Q("bnc_eleven_years", "Four Thousand Times", COLETTE, "Sister's", 49, 50,
      "You'll have seen them, up at the Break. They wear an apron, and they'll hold the door for you. I've still got mine. I've washed it, and I've ironed it, and I don't know who I think I'm going to give it to. "
      "Everybody here wants to know the same thing, and they won't come and ask me. They cross over the road. They think that I did it. I suppose that I did, I did a four-thousandth part of it. So you ask me. You've got an open sort of a face, and you aren't from here. I'll tell you anything that I know. I only want somebody to have asked, before you all go in there with swords.",
      [ask("mean", "doctor", "left")],
      "Do sit down. That's the chair for visitors. You're the first one.",
      "That's better out than in. Thank you.\n\nI'm going to go back. I don't mean to join. I'm going to go up there at six o'clock, when they say it, and I'm going to say something else.\n\nI don't know what yet. Would you come with me?",
      R, nxt="bnc_clear_the_rounds"),
    Q("bnc_clear_the_rounds", "The Ninth Strap", KWAME, "Strap-Loosener's", 49, 50,
      "They've put a fence round it. That's *my bridge*. I've had my dinner on that spot every day for twenty-two years, and now I've got to show a pass. "
      "They were always all right, the Order. They'd give you a cup of tea. It's since the leg took, they've gone odd. They won't have any noise. They won't have a dog. They had old Lars off the road for *coughing*. And it's those braces that I can't stand. They were only ever supposed to be holding him. They get up, now, and they go round, and if you're standing about with a bit of a stoop then they'll come and straighten you. I can hear Lars from here. We've got to thin them out before Sister Colette goes up there, or she'll never get near.",
      [kill("Brace That Walks Its Rounds", 5, zone=R), kill("Orderly on the Long Shift", 5, zone=R)],
      "The orderlies'll tell you to lie down, and I shouldn't do it if I were you.",
      "That'll do it. I've had a look through the fence. There's a gap that you could drive a cart through.\n\nLars says that his back's never felt better, he's furious about it.\n\nShe's coming up the road now. She's got her apron on.",
      R, nxt="bnc_better_soon"),
    Q("bnc_better_soon", "Better Soon", COLETTE, "Sister Colette's", 49, 50,
      "It's ten to six. I can hear them lining up. I know all of their shoes. "
      "I've worked out what I'm going to do. I'm not going to shout. I've brought the book, it's the first Doctor's, it's a hundred years old. I took it with me when I left, and I've read it right through, and I don't think that anybody's ever done that. I'm going to read to them. They're good people, and they've been so tired for so long, and I think that if somebody'd only read it to them slowly. They'll try to put me out. The braces will. I'll need about a quarter of an hour. Do you think that you could get me a quarter of an hour?",
      [stand("bnc_better_soon", "Stand with Sister Colette at the Break at six o'clock")],
      "My knees are going. Look at that. He'd have a strap on me in a minute.",
      "Nineteen of them came away with us! Nineteen, and the mop.\n\nThe rest have gone in to the Doctor. I called after them. I said, 'It isn't his leg! It was never his *leg*!' Somebody turned round.\n\nYou'll have to go in, won't you? Be as gentle as you can. He'll have his hand on the wall.",
      R, nxt="bnc_into_the_leg"),
    Q("bnc_into_the_leg", "It's Healed Over the Door", MOKRA, "Marrow-Walker's", 49, 50,
      "I've been in that leg a hundred times. My first job was carrying the lamp. You'd go in at the Break, and it was as dry as a biscuit, it was all little gray arches, and you could hear your own boots. "
      "I put my head in this morning. It's all gone red, and it's *warm*. There's that brace, the big one, they call it Number Nine, it's standing right in the way with its straps out. After that it's all wet, and it's got up, and it's walking about, and it's his blood. I don't know how else to say it to you. You'll have to go through the both of them. I hate it. I've spent my whole life telling cutters to be careful of him. You go in there, and you say sorry, and you mean it.",
      [boss("Splint Number Nine", L), boss("The Red, Coming Back", L)],
      "Put your hand flat on him first. You've got to say it out loud, mind.",
      "So you did say it, then.\n\nI said it too, from out here. I've got my hand on him now. It's going like a clock.\n\nI thought I'd be frightened. It's only that he's *well*. I've never known him when he was well.",
      L, nxt="bnc_the_one_idea"),
    Q("bnc_the_one_idea", "The One Idea", RUTH, "Headwoman's", 49, 50,
      "I've had the bell rung. They're all down in the square, with their bundles. I've told them nine o'clock. If you aren't back by nine then we go out by the Teeth, and we don't look round. "
      "Here's what Mr. Grange says. It'll be knitting, right up past the red. That's what joins it. Then there'll be the Doctor. He'll talk to you, and it'll all make sense, so I should try not to listen. And then there's the thing that's making him better, and that's up at the top end, where it's growing. That's the one. If it finishes, then he'll have two good legs. He'll put his hand down on the ground to push himself up, and you know what's in his hand. I don't want him to be hurt. I want him *mended*. I'd just like him to be mended lying down.",
      [boss("What Knits at Night", L), boss("Doctor Achterberg, Who Set the Leg", L), boss("What's Making Him Better", L)],
      "It's nine o'clock, remember. I'll give you until five past.",
      "It's four minutes past.\n\nIt's really stopped, and it's *sound*? Mr. Grange, sit down before you fall down. He's got two good legs, and he isn't getting up!\n\nTell them that they can unpack. Tell them, will somebody ring that, what is it, Torvald? What do you mean, it hasn't?\n\nIt's *still closing*?",
      L, nxt="bnc_a_verse_for_every_plank"),
    Q("bnc_a_verse_for_every_plank", "What Would You Want?", WENONA, "Song-Keeper's", 49, 50,
      "They're all shouting in there. Come outside with me. I've been singing it over to myself, and I've got as far as the end, and there's a verse at the end that nobody sings. It doesn't scan, and the children leave it out. "
      "It goes, 'And what did he want at the end of the day? A hand in his hand, and she'd gone on her way.' I've known that since I was three. I never thought that it was about anybody. Aldous says that the thumb's worn smooth. Zekani says that he's keeping the good nights. Torvald says that it isn't a fist. He was walking with somebody. He'd let go so that she could go on. It isn't his leg that he's been fretting about. Go round to them, would you? They've each got the one piece of it, and they've never been in the same room.",
      [steps([(*AT["square"], "Aldous Grange listens to you with his head on one side. Then he takes the drawing of the hand down off the wall, and he turns it over, and he starts to draw another hand on the back of it, going the other way. \"Yes,\" he says. \"Oh, my dear fellow, yes.\""), (*AT["palm"], "\"We can't give him one of *those*,\" says Uncle Torvald. \"There isn't one.\" He looks about him. He looks at the big gray stone by the cabbage patch, that his father could never shift. He puts his palm on it, and it's still warm from the sun."),
              (*AT["thumb"], "You go and stand by the thumb. It's as high as a house. You lean on it, on the inside, where it's smooth, and you feel it move, ever so slightly, against your back.")], "Take what you know to Brow, to the Palm and to the thumb", R)],
      "I'd go to the undead one first. He'll pretend that it's something in his eye.",
      "So it's a stone.\n\nIt's round, and it's about the right size, and if we were to keep it warm. Forty of us could carry it. We could go tonight.\n\nIt isn't her. He'll know that it isn't her. But you've sat up with somebody, haven't you? It never is the one that they're asking for. You hold their hand all the same.",
      R, nxt="bnc_something_to_hold"),
    Q("bnc_something_to_hold", "Something to Hold", TORVALD, "Hand-Holder's", 50, 50,
      "They're coming down the arm now. Look at the lanterns! I've never seen all of Brow in one place before. They've got it on poles, and they've wrapped it up in every blanket in the town. "
      "We've moved the cabbages. We'll put it here, right in the middle, where the lines cross. And then somebody's got to stand by it. I've thought about it, and I've got to be one of them, I was born here. If he squeezes too hard, then I'd like it to be somebody that he knows. You don't have to do it. I'd think none the less of you. But there's things living in the cracks of him that won't like it when he moves, and they'll all come out at once, and I'm sixty, and I've only got a hoe.",
      [stand("bnc_something_to_hold", "Stand in the palm of his hand while it closes")],
      "Stand here by me. Don't be frightened. He's never dropped anybody yet.",
      "You can come and go between the fingers. I paced it out. You could get a cart through, and I've still got the sun until about four.\n\nWe do a rota. There's somebody comes down every evening with a lamp, and they light a fire on the one side of it, so that it'll keep warm for him through the night. It's Nibs on Thursdays. Don't tell him that I told you.\n\nWenona's put a new verse in. It's got no planks in it at all.",
      R),
]
