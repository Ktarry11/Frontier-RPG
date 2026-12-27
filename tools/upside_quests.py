"""The Upside-Down Forest's quests, talks and scripted fights (docs/upside_down_brief.md). Read by tools/upside_data.py. About half of them have something to kill or gather in them.

HOW IT GOES. The town's slipping, an inch a night, and it's because somebody's carting the clouds away. You stop the winch, and you go down to the top of the tree, and it flowers. It sets one seed. The old lady who planted the first one's got to
decide which way up it goes, and she tells you something that she's never told anybody.
"""
from tools import handbuilt_home_upside as TW
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss

R, V, L, P = "upside-down_forest", "crown", "larder", "under_the_pond"
(ROSAMUND, KWABENA, HILDE, PIOTR, WILHELMINA, ZUNJI, MORGHA, CUTHBERT, HALONA, FEMI, SIGNE) = ("upd_innkeeper", "upd_shop", "upd_smith", "upd_mayor", "upd_gardener", "upd_troll", "upd_orc", "upd_undead", "upd_tauren", "upd_postie", "upd_nurse")
TAM, PERLA, ULRIKA, IGNATIUS, SHUFEN = "upd_green", "upd_waters", "upd_low", "upd_slip", "upd_gold"
AT = TW.SPOTS

STARTER_DROPS = {"Cloud-Netter": [("udq_invoice", "Invoice for Forty Barrels", "It's from a town called Dry Creek. It says, 'Please hurry.'", 0.12)]}
STARTER_IDS = {"udq_invoice": "upd_please_hurry"}
FETCH_DROPS = {
    "Red Squirrel With Opinions": [("udq_letter", "Letter With a Bite Out of It", "It's been buried, and dug up, and thought about, and buried again.")],
    "Spider Gone Down for the Winter": [("udq_thread", "Reel of Green Thread", "It's as thin as a hair, and you can't break it.")],
    "Cloud-Netter": [("udq_net", "Cloud Net", "The mesh is so fine that it's wet all the way through.")],
    "Beetle, Wrong Way Up": [("udq_shell", "Polished Beetle Shell", "It's green, and then it's purple, if you tip it.")],
}
CALLED = {"Sky Mole": "moles", "Red Squirrel With Opinions": "squirrels", "Beetle, Wrong Way Up": "beetles", "Hart With Leaves On": "harts", "Tree That's Had Enough": "had enough", "Root That Wants a Hand": "roots", "Boar, Mostly Moss": "boars", "Spider Gone Down for the Winter": "spiders", "Owl in a Burrow": "owls",
          "Bat That Stands Up Straight": "bats", "Cross Little Sprite": "sprites", "Cloud-Netter": "netters", "Cloud on a Rope": "clouds", "The Fox Who Fell Up": "fox", "The Sunday Moth": "moth", "The Hill That Walked Off": "hill", "Drury, Who Sells It by the Barrel": "Drury", "Old Hollow": "Hollow",
          "The Owl Who Sleeps Standing Up": "owl", "Puddle That Fell In": "puddle", "The Star-Moss": "moss", "What's Eating the Blossom": "blossom", "The One Who's Been Counting": "counting", "Weevil in the Stores": "weevils", "The Newt on the Ceiling": "newt", "Diving Beetle": "beetles"}

FIGHTS = {
    "upd_hold_the_winch": dict(zone="The Upside-Down Forest", at=AT["winch"], radius=5, level=34, waves=[["Cloud-Netter", "Cloud-Netter"], ["Cloud on a Rope", "Cloud-Netter", "Cloud-Netter"], ["Cloud-Netter", "Cloud on a Rope", "Cloud-Netter", "Cloud-Netter"]], where="the big winch in the Nettery",
                               intro="Kwabena's got his shoulder against the brake. \"It's got to go up *slowly*,\" he says. \"If we just let go, then it'll take the roof off somebody.\" There's a cloud on the end of the rope, as big as a church, and it's leaning. Behind you somebody says, \"Oi! That's paid for!\"",
                               between=["The rope goes out a yard at a time. The cloud's stopped straining. It's looking at the hole that it came from. \"Easy,\" says Kwabena. \"Easy, my darling.\"", "It's up among the roots now. One of them's moved. It's put out one long finger, and it's touched the edge of it. \"Did you *see* that?\" says Kwabena, and he nearly lets go."],
                               won="The end of the rope goes by your ear, and up, and it's gone.\n\nAll of the roots close on it, very gently, one after another, the way that you'd take a baby from somebody. And the whole wood creaks. It isn't slipping. It's going *up*, about an inch.\n\n\"That's one,\" says Kwabena. He's got something in his eye. \"How many have they got?\""),
    "upd_which_way_up": dict(zone="The Upside-Down Forest", at=AT["old_edge"], radius=6, level=34, waves=[["Tree That's Had Enough", "Bat That Stands Up Straight"], ["Bat That Stands Up Straight", "Bat That Stands Up Straight", "Tree That's Had Enough"], ["Cloud-Netter", "Tree That's Had Enough", "Cloud-Netter", "Cloud-Netter"]], where="the edge of the Old Well",
                             intro="It comes up the middle of the Well, all by itself, turning over. It's a seed, and it's gold, and it's about as big as a loaf. You can't hear anybody breathing. Then every tree within a hundred yards leans in to look, and there's something flapping, and from the back there's a man's voice. \"What'd you say that a thing like that was worth?\"",
                             between=["Wilhelmina's walked right out along the root in her slippers. She's got her hands up, like you would for a bird. \"Come on, then,\" she says. \"I'm not going to run.\"", "It's going round her, quite slowly. It goes round three times. The big trees have stopped where they are, and they're all looking somewhere else, as if they'd been told that it was rude."],
                             won="It comes down in her two hands, and she sits down with a bump.\n\n\"It's warm,\" she says. \"I'd forgotten that. The other one was warm as well.\"\n\n\"What other one, Mrs. Oakes?\" says the Alderman, and she goes bright pink."),
}

TOPICS = {
    "upd_told_nobody": {
        "field": ("Ask her about the field.", "It was ever so flat. You could see your own house from the other end of it. I'd got this acorn off my grandfather, and he'd said, 'You put it in with the point down, Minnie, and in a hundred years somebody'll sit under it.'\n\nI thought, 'A hundred *years*?' I was six. I thought that that was a dreadful thing to say to an acorn."),
        "wrong": ("\"So you got it the wrong way up?\"", "That's what I've let people think. I never said it. I only never said that I didn't.\n\nI had it in my hand. I knew quite well which end it was. I looked at the ground, and it was all dark down there, and there'd be nobody to talk to. And I looked at the sky, and I thought, 'It'll never get to see where it's *going*.'\n\nSo I turned it round. I did it on purpose. I've never told anybody that."),
        "sorry": ("\"Are you sorry?\"", "I was, for about ten years. The cow fell in.\n\nThen I came out one morning, and I'd have been sixteen, and the first of the roots had got as far as a cloud. It was only a little one. It'd got hold of the corner of it, like a child with a blanket. I thought, 'Oh. It's *happy*.'\n\nI've had a cushion embroidered. It says, 'Which way's up?' People think that it's a joke."),
    },
    "upd_wrong_hole": {
        "dark": ("Ask him what it was like.", "It was very quiet. I'll say that for it. I lay there, and I composed letters. I was a solicitor's clerk. I'd got as far as 'Further to my previous,' and then something had hold of my collar, and it was a lady with a shovel.\n\nI've often thought that if I'd only been let alone for another week, I'd have got it finished."),
        "leaves": ("\"Have you been down to look?\"", "I've been as far as the edge. I put my hand over. There's a draft comes up, and it's warm, did you know that? It smells of cut grass.\n\nI'd had it in my mind that it was all roots. I'd thought that that was all there was, you see, under everything. I went home, and I sat on my bed for some time."),
        "go": ("\"Go down. I'll come with you.\"", "Would you? I've got a clean collar.\n\nNo. No, I think that I'll go by myself, if it's all the same. I went down the last time with a lot of people standing round looking at their shoes. I'd rather like to see what it's like if you walk."),
    },
}

QUESTS = [
    Q("upd_an_inch_a_night", "An Inch a Night", PIOTR, "Alderman's", 31, 33,
      "You'll want to know which way's up. It's that way, and it's also that way. You'll pick it up. I'm Alderman Lis, and I do the drains, and the dances, and I do the measuring. "
      "Come and look at this nail. I put it in on the first of the month, and it was level with the sill. We're slipping, my friend. The whole tree is. It hangs from its roots, and the roots hold on to the clouds, and I can't think why there should be fewer clouds. And as if that weren't enough, there are moles. They're digging in the *roots*. They think that it's the ground! They fall out on people, and they weigh as much as a pig. And there are beetles going about on their backs, who think that they're walking. I can't have them loosening what we've got left. Could you clear the ones over the road?",
      [kill("Sky Mole", 7, zone=R), kill("Beetle, Wrong Way Up", 4, zone=R)],
      "Look up as you go. I know that you'd normally look down, but look up.",
      "Thank you! It's a relief just to walk home without an umbrella.\n\nI've measured it again, and it's seven-eighths. I don't know if that's you, or if I'm holding the ruler differently. I haven't told people what I told you. I've said that it's settling. It's a good word, isn't it, 'settling'?",
      R, nxt="upd_what_they_hold"),
    Q("upd_what_they_hold", "Holding Hands", HALONA, "Root-Listener's", 32, 33,
      "He's told you that it's settling. He's a kind man. I've lain on my back under every one of the big ones this week. I'd like you to do the same, and then tell me what you think. I may only be sad. "
      "There's a root over by the Green Well, and there's one by the Red, and there's one by the Gold. Find the end of each of them. You'll have to follow it up with your eyes, right up to the tips, and see what it's got hold of. There isn't any hurry. They don't like to be stared at, but they don't mind if you're lying down.",
      [steps([(*AT["root_a"], "You lie down, and you follow it up. It goes up and up, and it gets thinner, and right at the end there are five small tips. They're holding a bit of cloud. It's about as big as a pillow."), (*AT["root_b"], "This one's bigger, and it's open. It's like a hand, when somebody's just let go of it. Every so often one of the tips closes, and there isn't anything there, and it opens again."),
              (*AT["root_c"], "It's got hold of the same cloud as the tree next to it. They've got one end each. You can hear them, if you listen, and it's not quite creaking.")], "Lie down under the roots by the Green, Red and Gold Wells and see what they're holding", R)],
      "Take a blanket. The ground's damp, and you'll be longer than you think.",
      "Then it isn't only me.\n\nThey're not letting go. It's being taken off them. I've seen that hand before, the open one. It was my mother's, when my brother went to the war.\n\nThere's a camp in the north, with ropes. I'd thought that it was for fishing.",
      R, nxt="upd_by_the_barrel"),
    Q("upd_by_the_barrel", "By the Barrel", KWABENA, "Hook-Seller's", 33, 34,
      "I'm going to tell you something, and I'd like you to not look at me while I do it. I sold them the hooks. "
      "It was a very big order! He's called Drury, he's got a nice coat, and he paid cash. He said that it was for bales. I went up there on Sunday to see if he wanted any more, and they'd got a *cloud* on one. They've got a whole row of clouds on ropes, like cows. They wring them out in a barrel, and they put a lid on. It kept on trying to go back up. I've got one of my own hooks in my pocket now, I took it out of one. I don't sleep. Bring me the nets, as many as you can get off those netters, and I'll put them on a fire, and then I'm going to go up there and I'm going to stand on his foot.",
      [fetch("udq_net", 7), kill("Cloud on a Rope", 4, zone=R)],
      "If a cloud's still got a hook in it, then it'll rain on you. It doesn't mean it.",
      "That's the last one on the fire. They don't burn, they just steam.\n\nI wrote him a letter. I said, 'Sir, I'm returning your money, and I'd like my hooks back.' He sent me a boy with a note. It says, 'No refunds.' I'm not a violent man. Hold my apron.",
      R, nxt="upd_slowly_now"),
    Q("upd_please_hurry", "Please Hurry", FEMI, "Postman's", 33, 34,
      "That's never been posted. Look, there's no stamp. You found it on one of them? Then it's lost mail, and lost mail's mine. "
      "It says, 'Dear Mr. Drury, we have had no rain since the winter. We've sold the bell to pay you. The first barrels were very good, but they don't last, so please hurry.' Oh, that's a real place. It's off my old round, there's a school. They don't *know*. They think that he's got it out of a well. I'm going to write them a letter. I'm going to tell them where it's been coming from. They're decent people, they'd sooner go thirsty. But there's a wagon of it on the road up there, and the netters are guarding it, and I'd like that one to get through first. They've been waiting long enough.",
      [kill("Cloud-Netter", 6, zone=R)],
      "I'll drive the wagon. I've got a hat that says 'MAIL,' and nobody ever stops a hat.",
      "They came out to meet me. All of them did, with cups.\n\nI gave them the letter after, when they'd had a drink. The schoolteacher read it out. Nobody said a thing, and then a little girl said, 'Can't we ask one to come and *visit*?'\n\nSo that's what they've done. They've written to a cloud. I've got it here, it's got a stamp on. I don't know who I'm meant to give it to, so I've left it on a high root.",
      R),
    Q("upd_slowly_now", "Up, and Slowly", KWABENA, "Brakeman's", 33, 34,
      "I didn't stand on his foot. I got there, and I saw it, and I forgot. There's one on the big winch. It's the biggest that I've ever seen, and it's got four of my hooks in it, and it's stopped pulling. It's just hanging there. "
      "I've had a look at the winch. I can let it out, but it's got to go slowly, because it's got the whole of the sky pulling on the one end and me on the other. It'll take me ten minutes. They're going to see it go, you can't hide a cloud. All I'm asking you for is ten minutes. I've got strong arms, and I've got a great deal to be sorry for.",
      [stand("upd_hold_the_winch", "Stand by the big winch in the Nettery while Kwabena lets the cloud up")],
      "Don't let anybody cut the rope. If somebody cuts it, you'll be able to see it from Orgrimmar.",
      "We did nine. We did nine in one night, and my hands are like raw steak, and I've never been so happy.\n\nThe Alderman came running. He'd got his nail with him, he'd pulled it out of the wall. He said, 'It's gone *up*, Kwabena! It's gone up by an inch!'\n\nI haven't told him that it was my hooks. I'm going to. I'm just going to have this one breakfast first.",
      R, nxt="upd_drury"),
    Q("upd_drury", "He's Got a Permit", MORGHA, "Siege-Climber's", 34, 34,
      "The shopkeeper's told us all about it. He stood on a table, and he cried, and nobody shouted at him. In my clan somebody'd have lost an ear. I'm getting used to it. "
      "But there's still the one with the coat, and he's called Drury. He came to the inn. He put a paper on the bar and he said that it was a permit, and that it was for the sky, and that he'd be putting his men back up in the morning. He looked at me and he said, 'And what are you going to do about it?' I've got one bad knee, and I'm fifty-eight, and I've been trying for six years to be somebody who doesn't answer that question. So I'm asking you to answer it.",
      [boss("Drury, Who Sells It by the Barrel", R)],
      "He'll offer you a share. Everybody's got a face that they make when they're offered a share, and I'd like to know what yours is.",
      "That's the face I was hoping for. You didn't even ask how much.\n\nI read the permit. It's for one cloud, it's eleven years old, and it's made out to his brother. There's a picture of the brother pinned to it. He was a farmer. I think that there was a drought, and he had a farm, and then there was only the one brother.\n\nIt doesn't make it right. I've put the picture up behind the bar all the same.",
      R, nxt="upd_down_to_the_top"),
    Q("upd_down_to_the_top", "Down to the Top", WILHELMINA, "Seed-Planter's", 33, 34,
      "Is that you, dear? Mind the step. I've been counting on my fingers. It'd have been eighty years, this spring, and I'd clean forgotten. It flowers, you see. It does it the once. "
      "You've to go down the Old Well, there's a stair on the inside. I used to go when I was a girl. There was a hollow tree by the door, we'd put our marbles in it, and I don't believe that we ever went back for them. It'll be cross. There was an owl, too, who'd be ever so embarrassed if you caught him asleep. I'd go myself, but it's two hundred and eleven steps, and then there's the same again, and nobody's ever been able to tell me which of them's up. Would you go and see if it's come out? I'd so like to know what color it is.",
      [boss("Old Hollow", V), boss("The Owl Who Sleeps Standing Up", V)],
      "If you find a blue one with a twist in it, then that's mine. The marble, I mean.",
      "You got the *twist*! Oh, look at it. I swapped a boy a whole tooth for that.\n\nAnd is it out? You couldn't get by? What do you mean, there's something *eating* it?",
      V, nxt="upd_eighty_years"),
    Q("upd_eighty_years", "Eighty Years, This Spring", WILHELMINA, "Blossom-Keeper's", 34, 34,
      "It's a caterpillar. Well, of course it is. It'd have hatched in the bud. You can't blame it, it's a flower, and it's a caterpillar. But there's only the one flower. "
      "You'll have to be firm with it. There's a puddle got down there as well, the poor thing slid off its roots when the shaking started, and it's raining on everybody. And there's a moss that thinks it's the night sky, we never had that in my day. Get by the lot of them. Then get that caterpillar off my blossom! I've waited eighty years, and I'm eighty-six, and I can do sums. There's not going to be another one.",
      [boss("Puddle That Fell In", V), boss("The Star-Moss", V), boss("What's Eating the Blossom", V)],
      "I'll be sitting at the edge. I'm going to put my good shoes on.",
      "I saw it. I was looking down, and it was all dark, and then it was like somebody'd opened a door. And it's *pink*, it's a great big silly pink one, like a hat!\n\nI said, 'Oh, you beauty,' out loud. There were people there. I don't care.\n\nIt's set, you know. It's got a seed in it. It'll be on its way up.",
      V, nxt="upd_a_loaf_of_gold"),
    Q("upd_a_loaf_of_gold", "I'm Not Going to Run", PIOTR, "Seed-Watcher's", 34, 34,
      "It's coming up tonight. Tam's been on his stomach by the Well since noon, and he says that it's let go, and that it's rising about as fast as a balloon. There's only the one, and it's a whole wood. It's a whole *other* wood, my friend. "
      "Everybody's going to be there. I've had bunting done. But the trees will want to look, they always lean in, and there's some of them have had enough of people by now, and I wouldn't blame them. The bats'll come for the lamps. And I'm told that not all of Drury's men went home. She's eighty-six, and she's told me that she's going to go out on the root and catch it by herself, and I've never in my life been able to tell her what to do. Will you stay close?",
      [stand("upd_which_way_up", "Stand at the edge of the Old Well while the seed comes up")],
      "Hats off, when it comes. I think hats off, don't you?",
      "She caught it! Did you see that? She never even took a step, it came to her like a dog.\n\nI've called a meeting about where it ought to go. We've got a committee, and we've got a map. And the schoolmaster put his hand up, and he said, 'Which way up?'\n\nIt went very quiet. We all of us looked at her, and she looked at her shoes. She says that she'll only talk to you.",
      R, nxt="upd_told_nobody"),
    Q("upd_told_nobody", "What She's Never Told Anybody", WILHELMINA, "Acorn-Turner's", 34, 34,
      "Shut the door, dear. Put the cat out. No, she can stay, she's deaf. "
      "They want me to say which way up. They've got a committee! They think that I'd know, because I'm so old. I've had eighty years of people asking me how it all started, and I've said, 'I couldn't tell you.' I *could* tell you. I was there. I was six, and I'd got mud on my pinafore. I've never said it to my husband, God rest him, and he fell in the Red Well twice. I'd like to say it the once. You've got a face like a shut door, I mean that nicely. Would you ask me?",
      [ask("field", "wrong", "sorry")],
      "Have a biscuit. I'll be braver if you've got your mouth full.",
      "Now that I've said it, I feel as light as anything.\n\nI went and planted it this morning, before the committee was up. I went right out past the Low Wood, where there's still a bit of a field. I had it in my hand, and it was warm, and I turned it over, and I turned it back.\n\nI put it in on its *side*.\n\nWell, it's not for me to say, is it? I told it, 'You have a look round, and you see what you fancy.'",
      R),
    Q("upd_only_the_tops", "I've Only Ever Seen the Tops of Them", TAM, "Buzzard-Watcher's", 32, 33,
      "Shh, get down. No, right down, on your front. You see them? They're going round. That's him, he's got the bent feather. They've got a chick this year, I can hear it. "
      "I'll tell you what I can't stand. It's the harts. I know, they're lovely, they've got leaves on. But they've started coming down to the edge to rub, and they've had half of the bank in, and it goes down there like a bomb. And there's a lot of spiders gone down for the winter, and they've got it into their heads to spin right across the Well, from side to side. She flew into it on Tuesday. I had to crawl out on a root with my penknife. I'd do it again. I'd sooner not have to, though. I was sick.",
      [kill("Hart With Leaves On", 6, zone=R), kill("Spider Gone Down for the Winter", 4, zone=R)],
      "If you go out on the root, keep three things on it. It doesn't matter which three.",
      "It *flew*, it really flew! It got up on the edge of the nest, and it fell off, and it went straight down, and I'd got my hands over my face. And then it came up.\n\nIt came right up out of the Well, and it went past me, as close as that, and it looked at me. I saw the front of it! I've never seen the front of one. It's got such a surprised sort of face.",
      R),
    Q("upd_not_bridges", "They Aren't Bridges", MORGHA, "Root-Walker's", 32, 33,
      "I'll tell you how you cross one. You don't look down, and you don't look at your feet. You pick something on the other side, and you walk to it as if it owed you money. I've been across all four of them now. It took me two years. "
      "But the roots over the Red Well have gone bad. They're tired, and nobody ever asked them if they'd mind being a bridge. There was a man on one last night, and it just rolled over, like somebody in bed. We got him by the braces. Some of them have come loose altogether, and they grab hold of you, because they want something to hold on to. And the boars don't help, they've been scratching their backsides on the ends. Clear me a way across. I promised that I'd take my granddaughter on Sunday.",
      [kill("Root That Wants a Hand", 6, zone=R), kill("Boar, Mostly Moss", 5, zone=R)],
      "Say thank you when you get to the other side. It's only manners.",
      "She ran across it. I'd got my hand out, and I'd got a speech ready about being brave, and she ran straight over it. She was hopping. She stopped in the middle, and she lay down on her front, and she said, 'Gran! There's a *bird!*'\n\nI looked down. I'd never done it before, not on purpose.\n\nIt was only a pigeon. I've thought about it every day since.",
      R),
    Q("upd_tuesdays", "I'm Sick on Wednesdays", FEMI, "Letter-Carrier's", 31, 32,
      "It's the squirrels. I've got a good name to keep up, I've never lost a letter in nineteen years, and I've got a sack here with a hole in it. They think that they're nuts. "
      "No, I mean that they think that the *letters* are nuts. They'll take anything that you look after. They bury them! They dig a little hole, and they pop it in, and they pat it down. I've got a love letter gone, and I've got a bill, and there's one with black round the edge that somebody's waiting for. You can get them back if you give the squirrel a shake. And there's a hoard of theirs, off by the Gold Well, with a proper door on it, and if there's one in there, then I'd bet my boots that there's more.",
      [fetch("udq_letter", 7), kill("Red Squirrel With Opinions", 3, zone=R)],
      "They'll tell you what they think of you. You mustn't take it to heart.",
      "That's the black one. That's all I was worried about, I'll take that round myself, and I'll take my cap off.\n\nThe love letter's got a bite out of it. It says, 'My dearest, I've wanted to tell you for so long that I,' and then there's a hole. I took it round anyway. She read it, and she looked at the hole, and she said, 'Well, I think that we can guess.'",
      R, nxt="upd_four_thousand"),
    Q("upd_four_thousand", "Four Thousand and Eleven", FEMI, "Tally-Keeper's", 32, 32,
      "I put my ear to the door. There's somebody in there *counting*. I knocked, and I said, 'Post!' and it stopped, and there was a dreadful silence, and then it said, 'One.' "
      "I think I've made an enemy. It's a mole. They've got him in to do the stores, he's a professional, and every time that anybody knocks he's got to go back to the beginning. He's thrown a sack of hazels at me through the letterbox. The thing is, he's got two years of the mail in there. He's filed it. He's got it under 'Not Sure.' There's weevils in with it, and they're eating the addresses. You'll have to go in there and have it out with him. Try and let him get to the end of a row first.",
      [boss("The One Who's Been Counting", L), kill("Weevil in the Stores", 4, zone=L)],
      "Don't say any numbers. Whatever you do. If he asks you what time it is, say, 'Late.'",
      "It's all here. It's in *order*. He's done it by the smell of the glue.\n\nI went back and had a word with him, when he'd got his breath. I said that the Post Office could use a man like that. He said, 'How many letters are there?' I said that I didn't know, nobody's ever counted. He put his hand on his heart. He had to sit down.",
      R),
    Q("upd_a_drop", "It Was Only a Drop in the Spring", PERLA, "Pool-Keeper's", 31, 33,
      "That's nineteen big ones, and there's seven small. I know them all. That's Long Harriet, and that's the Sulky One. You can put your hand flat on the bottom of them, if you're gentle. It's like touching a cat. "
      "It's these sprites. They're cross, I don't know what about, it's their nature. They fly straight through the pools, for the noise of it! It goes 'plop,' and there's a hole, and everything that lives in there's suddenly out on the grass. I lost a Tuesday's worth of tadpoles. And the beetles have worked out that if a lot of them hang on to one side, then it tips. I'd like to see the little one get to the summer. It's only got two water boatmen, and one of them's shy.",
      [kill("Cross Little Sprite", 7, zone=R), kill("Beetle, Wrong Way Up", 4, zone=R)],
      "Duck under them. They've got feelings.",
      "It's got a *frog*! It turned up last night, and it had a look at every one of the others, and it chose the little one. It hardly fits.\n\nI had to move the flag. The pool's gone and grown another three inches, just since this morning. I think that it's pride.",
      R, nxt="upd_other_way_up"),
    Q("upd_other_way_up", "It Thinks It's You", ZUNJI, "Pool-Jumper's", 32, 33,
      "You know de big one, by de path, on de west side? I jump in dere every mornin'. You go up t'rough de bottom an' you come out inside, an' it's a whole little world, wit' a sun. "
      "Yesterday I come up, an' dere's a face. It's *dis* big. It's a newt, mon, a great big smilin' newt, an' it's standin' on de ceilin', an' it look at me like I'm de one who's upside down! An' it reach out, very kind, an' it pick me up by de foot, an' it try to put me de right way round. I nearly drown. It mean well. Dat's what make it so bad. It been doin' it to all of dem, de frogs an' de beetles are all standin' on dere heads. You go an' tell it dat we're fine.",
      [boss("The Newt on the Ceiling", P), kill("Diving Beetle", 4, zone=P)],
      "Take a big breath. An' don' let it help you.",
      "It let go? It come down off de ceilin'?\n\nI went back in dis mornin'. It's sittin' on de bottom now, or on de top. It give me a little wave. I been t'inkin' about it. I say to it, 'Maybe you was right, mon. How would I know?' An' it smile, but it always smile, so dat don' tell me nothin'.",
      R),
    Q("upd_little_ones_low", "There's Nothing Wrong With It", ULRIKA, "Nursery-Keeper's", 32, 33,
      "They've stopped growing. You can see it in the leaves. There's one over there who's started to lean, he's trying to get his head down to the ground, he wants to be like his father. I found him yesterday with a branch in the mud. "
      "It's what people *say*. The squirrels sit up there on the big ones, and they make remarks. I don't speak squirrel, but you can tell. And there are boars who come through every night and knock one of them flat, and they don't even look round. I've been up with them till all hours. I'm reading to them. It's a book about an orchard. Would you chase that lot off? They're only small. They need somebody big to be on their side for once.",
      [kill("Red Squirrel With Opinions", 5, zone=R), kill("Boar, Mostly Moss", 5, zone=R)],
      "Say something nice about their leaves when you go by. Say it as if you hadn't meant them to hear.",
      "One of them's put out a bud. It's on the leaning one! He's stood up. He's standing up as straight as a post.\n\nI don't know what you said to him. I asked, but he wouldn't tell me. He's gone all pink at the tips.\n\nI got to the end of the orchard book. They all wanted to know what happened next. I said, 'Apples.'",
      R, nxt="upd_the_hill"),
    Q("upd_the_hill", "The Hill Got Up", ULRIKA, "Copse-Finder's", 33, 33,
      "There's eleven of them missing. I counted, and I counted again. I'd planted a dozen on that little hill by the fence, because it got the light, and I went out there this morning with the watering can, and there wasn't a hill. "
      "There were *footprints*. It's a tortoise. It'd been asleep there for so long that it'd got grass, and I've gone and planted a copse on its back. It's woken up, and it's got eleven saplings on it, and it doesn't know what's tickling. It's gone right through the fence, and it's knocked down the shed. It'll have them all off under the first low root that it goes beneath. You'll have to stop it. Oh, do be careful of the third one from the left, because she bruises.",
      [boss("The Hill That Walked Off", R)],
      "It'll be the only hill that you can hear breathing.",
      "They're all here. They're all eleven of them here, and they're filthy, and they won't stop talking.\n\nThey've been to the *river*. They've seen a bridge. They've seen a field with a cow in it, and a whole wood, right out past the arch, where every single tree's the same way up as they are. They'd told me that they hadn't believed me about that.\n\nThe leaning one's furious that he missed it.",
      R),
    Q("upd_a_very_good_hat", "It Was a Very Good Hat", IGNATIUS, "Hat-Finder's", 31, 33,
      "I'll tell you how it was. I was up a ladder. I'd got a nail in my mouth. There was a sigh, like when you let go of something heavy that you'd forgotten you were carrying, and I looked round, and the church had gone. "
      "People don't come here. I don't blame them. The trees along the edge have had enough, they saw it happen, and they've been swinging at anything that walks. I can't get any nearer than this. I was thinking that if I could get to the edge, just the once, I could look down and see if it's all right. I don't mean the hat. There was a dog that belonged to the smith. We never did find the dog.",
      [kill("Tree That's Had Enough", 7, zone=R), steps([(*AT["slip_edge"], "It goes down a very long way. There's nothing in it. Then you get used to the dark, and there's a bit of green, and it's moving. Something's growing down there. A long way off, and only the once, you hear a dog bark.")], "Look over the edge of the Slip", R)],
      "Lie down for the last bit. It's what I'd always meant to do.",
      "It barked, did it? You're sure that it was a bark? It wasn't an echo?\n\nI'm going to get a rope. I'm going to get all of the rope that Kwabena's got. There'll be people who'll come, if I ask them. I think that they've all been waiting for one of us to ask.\n\nThat'll be Biscuit, down there. He'll have my *hat*.",
      R, nxt="upd_enough_rope"),
    Q("upd_enough_rope", "Enough Rope", IGNATIUS, "Rope-Maker's", 32, 33,
      "I've got forty-one people! They came out of every door. Half of them have never spoken to me since. I've got a basket, and I've got a bell to put on it. What I haven't got is rope, not enough, he's only got four hundred feet. "
      "But there's that green thread. The spiders make it, down by the Well, and it's as thin as anything, and I've seen a deer hang from it. If I plait it nine times, it'd hold a horse. I'd need eight good reels. And Hilde wants some beetle shell to line the pulley with, she says that nothing's as slippery. She's been up all night with it. She told me that it was because she couldn't sleep, and she'd got four pairs of dog's boots on the anvil.",
      [fetch("udq_thread", 6), fetch("udq_shell", 5)],
      "I'm going down myself. I've got a bit of cheese for him.",
      "He *knew* me. He was sitting on the church step, at the bottom, as if somebody'd told him to wait. He's got fat. There's rabbits down there, and there's grass, and there's a bit of a stream. There's a new tree coming up, out of the middle of the font. It's going the right way. Or it's going the wrong way. It's going *up*.\n\nHe'd got my hat. He'd been sleeping in it. I've let him keep it.",
      R),
    Q("upd_wrong_hole", "Only the Wrong Hole", CUTHBERT, "Clean-Collared", 32, 33,
      "May I ask you something? You're alive, so I expect that you'd know. When you look down there, what do you think of? "
      "I'll tell you why I ask. I was down for eleven months. I don't talk about it. One's friends all went through the same thing, and one doesn't like to go on. I'd made up my mind about what there was, under things, and I'd got quite used to it. Then I moved here for the quiet, and I was putting out my rubbish, and I looked over the edge. I've been a bit shaky ever since. I wonder if I could just talk at you for a minute or two?",
      [ask("dark", "leaves", "go")],
      "You can stop me at any time. I shan't be offended.",
      "I went on Thursday. I put the collar on, and I walked down, and I counted the steps.\n\nThere's a bough about halfway that's just the right height. I sat on it. There were leaves all round, and the sun was coming through them, from underneath. I don't sleep, as a rule. I slept for nine hours.\n\nI finished the letter, by the way. 'Further to my previous,' it says, 'please disregard it.'",
      R),
    Q("upd_red_streak", "He Fell Up", SIGNE, "Fox-Chaser's", 32, 32,
      "I've had nine this week, and it's all from the one fox. I've got it on a chart. "
      "He jumps, do you see, and he doesn't come down. He lands on the underneath of a root, and he sits there and he laughs. And everybody who sees it thinks, 'I could do that.' I've had a farmer. I've had a priest. I had two brothers who'd bet each other, and I had their mother, who'd gone up to fetch them. He *waits* for them. He gives them a sort of a nod. I don't hold with hurting a fox, but he bit the priest. I've run out of plaster, and I'd like you to go and take him down a peg. Or up one.",
      [boss("The Fox Who Fell Up", R)],
      "Whatever he does, don't copy it. Put your hand on something, and keep it there.",
      "You tried it, didn't you? Let me see. How many fingers?\n\nYou're all right. You've only bumped it.\n\nI'll tell you a secret, since you're concussed. I tried it. It was last night, and there was nobody about. I had a run-up. I was up there for a good two seconds, and it was simply marvelous, and then I remembered that I was a nurse.",
      R),
    Q("upd_the_next_one", "I'll Catch the Next One", SHUFEN, "Leaf-Catcher's", 32, 33,
      "My sister and I used to come. She lives in Hammerfall now, she's got a shop. She always said, 'You're just going to stand there with that net, aren't you?' And I'd say, 'I'm choosing.' "
      "It's not the season, but there's always one or two that let go early. I'd got as far as putting my hand out, and an owl came up out of the ground and took it! The owls have gone and dug burrows, all round the edge, and they pop up like corks. They don't even want the leaves. They just don't like to see anybody else with one. And the bats over by the Old Well are as bad. If I could stand there for just one evening and not be flown at, I might do it. I might actually catch one.",
      [kill("Owl in a Burrow", 6, zone=R), kill("Bat That Stands Up Straight", 5, zone=R)],
      "Knock on the ground first. They're better if they've been asked.",
      "I've got one. I've *got* one! I shut my eyes, and I put the net out, and I'd stopped choosing.\n\nIt's not even a good one. It's got a brown bit, and there's a hole in it. I thought that I'd want to keep it.\n\nI've put it in an envelope. I've written, 'I caught it,' and nothing else, she'll know. Femi's got it in his bag. He's sitting on it, because of the squirrels.",
      R, nxt="upd_sister_in_hammerfall"),
    Q("upd_sister_in_hammerfall", "She'll Know", FEMI, "Special Delivery", 33, 34,
      "I've never done this before. I've got a letter here that wants to go to Hammerfall, and that's three days there and three days back, and it's not on my round. I could put it in the big bag. It'd get there. "
      "But I was there when she caught it. I saw her face. It doesn't seem right to put a thing like that in the big bag. You're a traveler. You'll be going that way, sooner or later, everybody does. There's a gate, and there's a fire just inside it where they all stand about of an evening. She's got a shop, and she comes out to the fire when she's shut it. You needn't say anything. You just hold it out. I'd do it standing up straight, if I were you, and I'd say, 'Post.'",
      [steps([(52, 66, "There's a woman by the fire with her sleeves rolled up. You hold it out, and you say, 'Post.' She turns it over, and she looks at which way the stamp's gone, and she opens it. She looks at the leaf for a long time. There's a hole in it. Then she puts it up to her eye, and she looks at the fire through the hole, and she laughs until she's got to sit down.")], "Take the letter to the fire inside Hammerfall's gate", "hammerfall")],
      "Don't bend it. And if there are squirrels, then you didn't see me.",
      "She *laughed*, did she? And did she write anything back?\n\nShe'd put it in your pocket. Look, it's the same envelope. She's crossed out the one name and put the other. It says, 'About time. I'm coming in the autumn. Bring two nets.'\n\nNineteen years I've been doing this. People ask me why I don't pack it in.",
      R),
]
