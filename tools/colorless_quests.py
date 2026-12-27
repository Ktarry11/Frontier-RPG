"""The Colorless Country's quests, talks and scripted fights (docs/colorless_country_brief.md). Read by tools/colorless_data.py. More than half of them have something to kill or gather in them.

HOW IT GOES. The town's on the edge of the bowl and everybody in it has saved something. The color's running downhill out of the last three rings and in at the back of the Vat House, and there's a woman in there who can't stop weaving. Her
daughter's in the town, in grey, and nobody's told you who she is until you've known her for a while. When the cloth comes off the loom it all goes back, a field at a time, and people argue about what to have first.
"""
from tools import handbuilt_home_colorless as TW
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss

R, V, J, P = "colorless_country", "vat_house", "hare_warren", "ochre_pit"
(BENOIT, PILAR, HROLF, ODALYS, MIREILLE, CHIDI, ZAL, ALASDAIR, NADIA, ODA, BERTIL) = ("clr_innkeeper", "clr_shop", "clr_smith", "clr_mayor", "clr_daughter", "clr_painter", "clr_troll", "clr_undead", "clr_child", "clr_bees", "clr_tailor")
TAMSIN, YUSUF, ISHBEL, ESKIL, ANNIS = "clr_madder", "clr_weld", "clr_woad", "clr_wood", "clr_downs"
AT = TW.SPOTS

STARTER_DROPS = {"Drowned Dyer": [("clrq_song", "Song Sheet, Soaked Through", "It's got forty names down the side, and which verse each of them sings.", 0.12)]}
STARTER_IDS = {"clrq_song": "clr_forty_verses"}
FETCH_DROPS = {
    "Picker With Red Hands": [("clrq_madder", "Bundle of Madder Root", "It's been pulled up a year too early. It's still red when you snap it.")],
    "Weld Bee": [("clrq_pollen", "Ball of Yellow Pollen", "It's about as big as a pea, and it's the brightest thing in your bag.")],
    "Runoff, Unmixed": [("clrq_runoff", "Jar of Runoff", "There are three colors in it. You shake it, and they go round each other, and they won't mix.")],
    "Digger, All Clay": [("clrq_ochre", "Lump of Old Red", "It's warm, and it comes off on everything.")],
}
CALLED = {"Paled Stag": "stag", "Washed-Out Wolf": "wolves", "Owl Gone White": "owls", "Boxing Hare": "hares", "Flint-Back": "flint", "Madder Root, Dug Up": "madder", "Picker With Red Hands": "pickers", "Weld Bee": "bees", "Straw Man, Still Yellow": "straw", "Woad-Painted Raider": "lads", "Heron, Bluer Than It Was": "herons",
          "Runoff, Unmixed": "runoff", "Drowned Dyer": "dyers", "Nobody in Particular": "nobody", "The Hart With the Banners On": "hart", "Grandmother Dust": "moth", "The Rook Who Stole Purple": "rook", "What Settled in the Red Vat": "vat", "The Mordant": "mordant", "Blue-Handed Orrin": "Orrin", "Isaure Vell, Master Dyer": "Isaure",
          "The Cloth of Every Color": "cloth", "Old Jack, Who's Always Been White": "Jack", "What They Dug Past": "hill", "Warren Hare": "hares"}

FIGHTS = {
    "clr_hold_the_gap": dict(zone="The Colorless Country", at=AT["blue_gap"], radius=5, level=46, waves=[["Woad-Painted Raider", "Woad-Painted Raider"], ["Heron, Bluer Than It Was", "Woad-Painted Raider", "Woad-Painted Raider"], ["Woad-Painted Raider", "Runoff, Unmixed", "Woad-Painted Raider", "Runoff, Unmixed"]], where="the gap in the Woad Ring",
                             intro="There's a gap between two of the stones, on the downhill side, and the blue's going out through it like water under a door. Ishbel's got a cartload of rocks and a bucket of clay. \"Give me as long as it takes to sing a psalm,\" she says. \"A long one.\" Somebody's come up out of the reeds, and he's blue to the eyes.",
                             between=["\"You're keeping it all for yourself!\" one of them shouts. Ishbel doesn't look up. \"I'm keeping it for *you*, Domnhall, you daft lump,\" she says, and she slaps on another handful.", "It's got thinner. It was as wide as a road, and it's as wide as a rope. Something down the hill has noticed. The stream's stopped running away from you, and it's started to come back up."],
                             won="She puts the last stone in, and she leans on it with her whole back. The blue comes up against it, and it stops, and it starts to go round.\n\n\"It won't hold forever,\" says Ishbel. \"It'll hold until the spring.\""),
    "clr_first_back": dict(zone="The Colorless Country", at=AT["pool"], radius=6, level=46, waves=[["Picker With Red Hands", "Picker With Red Hands"], ["Runoff, Unmixed", "Picker With Red Hands", "Runoff, Unmixed"], ["Drowned Dyer", "Runoff, Unmixed", "Drowned Dyer", "Picker With Red Hands"]], where="the pool at the bottom of the Run",
                           intro="The pool's moving. It's started to turn, very slowly, the other way about, and there's a thread of red coming up out of the middle of it. The whole town's walked down to look. Nobody's said anything. Then somebody at the back says, \"There's hundreds of pounds' worth there,\" and there's the sound of a sack being shaken out.",
                           between=["The red's got as far as the bank. It goes up through the grass one blade at a time. It's so quiet that you can hear the grass. A mother's got her little boy up on her shoulders so that he can see it come.", "They've come up out of the water, the ones in the aprons. They don't want to hurt anybody. They only want to know if it's time to start work."],
                           won="It goes past you. It goes up the hill, red in front and yellow after it, and the blue comes last, and it's taking its time. A woman in an apron stands and looks at her two hands. They're brown, and they've got freckles on. She laughs, and there's nobody there.\n\nFrom somewhere behind you a small voice says, \"What's *that* one called?\""),
}

TOPICS = {
    "clr_extremely_cheerful": {
        "green": ("Show him something green.", "Oh. Oh, look at that! It's got a bit of yellow in it, and there's a bit of something else, and you can't get them apart again. Hold it up. No, a bit further away.\n\nMy mother had a green door. I'd *forgotten* that. I've been up here for four years and I'd forgotten the door."),
        "go_home": ("\"You could come down for a week.\"", "I could. I've got my bag packed, it's just inside. I've had it packed for two years.\n\nIt's just that if I went, and it was gone when I came back, then I'd have been in the bath. Do you see? I'd have been having a nice bath, somewhere, when it stopped."),
        "who_else": ("\"Who'd watch it for you?\"", "That's what Oda says. She says that the bees would. I told her that you can't leave a hill to a lot of bees, and she said, 'Who do you think's been doing it?'\n\nShe's got a way of looking at you."),
    },
    "clr_what_was_it_like": {
        "blue": ("Tell her what blue's like.", "Cold? But not a bad cold. It's further away than the others, and it's what's left at the end of the day.\n\nThat's the bowl. That's what it was! I used to put my face right down in it to drink the last of the milk, and it was like being out of doors."),
        "red": ("Tell her what red's like.", "Loud? I'd have thought it would be. People here talk about red the way that they'd talk about somebody who'd left.\n\nMy mother's hands were red. They never washed clean, they were always a bit red, all around the nails. I'd know which of them had touched my face."),
        "mother": ("\"Where's your mother?\"", "She's at work.\n\nI expect that you've worked it out. Most of them know, and they're good about it, they don't say it in front of me. I was sixteen, and I wanted a dress for a dance. I said, 'What color?' and I was only being difficult, and I said, '*All* of them.' She's been getting it ready for me ever since."),
    },
}

QUESTS = [
    Q("clr_on_the_wall", "Put Something on the Wall", ODALYS, "Wall-Keeper's", 43, 45,
      "You're new, so I'll tell you how it goes. You've got something on you with a color in it, because everybody has. It might be the lining of your coat. You don't have to give it to me. You only have to know that there's a place for it. "
      "They still come, you see. They walk in over the grey hills with a bird's feather, or half of a plate, wrapped up in a blanket, because they've heard that we've got a wall. There was a family last night, and they'd had to run the last two miles. The wolves have gone the same color as the ground. You don't see one until it's already made up its mind. The stags have gone strange as well, they'll come at you if they see anything bright. Would you clear the road for me? I'd like the next ones to be able to walk in.",
      [kill("Washed-Out Wolf", 7, zone=R), kill("Paled Stag", 4, zone=R)],
      "Cover up your sleeve before you go. I'm sorry, but it's a very nice sleeve.",
      "There was an old man came in this morning, on his own, and he hadn't seen a single one. He'd brought a tile. It's off his kitchen floor, and it's got a green leaf on it.\n\nHe wouldn't put it up until I'd found him a hammer of his own. I've put you a nail in, over by the door. There's no hurry.",
      R, nxt="clr_it_goes_downhill"),
    Q("clr_it_goes_downhill", "It Goes Downhill", CHIDI, "Doorstep Painter's", 43, 45,
      "Everybody'll tell you that it's fading. That's what we say. We say, 'The color's fading,' and we shake our heads. I'm a house painter, and I'll tell you that it isn't. I know what fading looks like, it gets thin. This doesn't get thin. It goes *somewhere*. "
      "I painted the step red one night, and I sat down next to it with a lamp. At about two in the morning it slid off. It went over the edge, and along the gutter, and out under the gate, and off down the hill. It wasn't in any hurry. I lost it in the dark. But there are three rings of stones up there with the color still in them, and I've heard that there's something running out of every one. Go and look at them for me, will you? Tell me which way they're going.",
      [steps([(*AT["stream_red"], "It's about as wide as a cart, and it's red, and it makes no sound at all. You put your hand in it. It isn't wet. It parts round your fingers, and it joins up again, and it goes on down the hill."),
              (*AT["stream_yellow"], "This one's yellow, and there are a dozen bees walking along the edge of it with their feet in. It's come from the northeast, and it's going the same way as the red."),
              (*AT["stream_blue"], "It's blue, and it's slower than the others. From here you can see all three. They come down off the hills, and they bend towards each other, and there's a big dark building at the bottom with a wheel on the side of it. It's got no lights on. The wheel's turning.")], "Follow the three streams and see which way they're going", R)],
      "I'm going to do the step in green tomorrow. I'm working up to it.",
      "It was all three of them? And it's the Vat House.\n\nI've painted that door. I did it the summer before, it was forty coats, you've never seen a black like it. There were people in there singing.\n\nSo it isn't gone. I knew that it wasn't. I'm going to have to sit down for a minute. Somebody's *got* it.",
      R, nxt="clr_thread_through_the_needle"),
    Q("clr_thread_through_the_needle", "Before I'd Got the End Through", BERTIL, "Journeyman's", 44, 45,
      "The wheel's turning. I didn't know that. I've been sitting here for four years telling people that I didn't know. "
      "I left forty people in there. I'd like to tell you that I ran, but I put my coat on, and I folded my apron up. I said, 'I'll see you all in the morning.' They'd have come out in the end, I thought. They'd have got hungry. Then in the second winter some of the dyers did come out, by the water gate, and they went into the pool. You'll have seen them. They wring their hands, and they ask you for their baskets. I know them all. Agnete's the one with the scarf. I can't do it. Would you be kind, and be quick, and let them go home?",
      [kill("Drowned Dyer", 7, zone=R)],
      "If one of them asks you what the time is, then say that it's six o'clock. That's when we stopped.",
      "Did Agnete have her scarf on? She knitted it on her breaks. It was to be a surprise for somebody, and she'd never say who.\n\nI've got her basket. I've got eleven of them, I picked them up off the bank, and they're all under my bed. I've been thinking that it's time I took them round to people's houses.",
      R, nxt="clr_eleven_baskets"),
    Q("clr_eleven_baskets", "Eleven Baskets", BERTIL, "Basket-Carrier's", 44, 45,
      "I've done eight of them. I knocked, and I said who I was, and I held it out. One lady shut the door, and she opened it again. A man asked me in for soup. I'd been so sure that they'd hate me. "
      "I've got three left, and I've been walking up and down outside with them since noon. They're the ones that I sat with. There's Agnete's sister, she's by the tailor's. There's old Per's wife, she's across the square in the long house. And the last one's Orrin's. He never had a basket, he had a lunch tin, and he's got a boy who's down by the south gate. Would you come round with me? You needn't talk. I only want there to be two of us on the step.",
      [steps([(*AT["door_a"], "Agnete's sister looks in the basket for a long time. There's a ball of wool, and it's grey, and there's a label on it in Agnete's writing. 'It's *green*,' she reads out. 'Don't you dare tell her.'"),
              (*AT["door_b"], "She doesn't say anything. She takes the basket, and she takes Bertil's face in both hands, and she looks at him as if she was reading him. Then she goes back in, and you can hear her put the kettle on."),
              (*AT["door_c"], "He's about twelve feet from the door when he sees the tin. He's a big man, and he's got his father's shoulders. 'He's still in there,' he says. 'I know he is. I can feel it in my shoes, some nights.'")], "Go round to the last three houses with Bertil", R)],
      "I've ironed my shirt. Do I look all right?",
      "That's the last one. There's nothing under my bed. I looked, just to see.\n\nPer's wife wants me to come on Sunday. She's got his loom in the shed, and it's a good one, and it's only been standing there. I said that I didn't weave any more. She said, 'I didn't ask you if you did, I asked you if you'd have a look at it.'",
      R),
    Q("clr_forty_verses", "Forty Verses", BERTIL, "Second Tenor's", 44, 46,
      "Where did you get that? No, give it here, it's soaking, you'll tear it. "
      "It's the song. It was one verse each. You'd sing yours, and then you'd throw the shuttle, and the next one would come in, and it went all the way down the room and back. If somebody was off sick then we'd leave a gap for them. Here's Orrin, he was the bass, down in the blue room. You could feel it through your shoes. This one's Isaure's, it was always the last. This is me. I've got a terrible voice. I'm going to sit by the pool tonight, and I'm going to sing the whole of it. There's a good deal of that runoff about down there, and it gets on everything. Would you keep it off me? I'd like to get to the end.",
      [kill("Runoff, Unmixed", 8, zone=R)],
      "I shan't leave any gaps. I'll do them all.",
      "I got to thirty-nine. I was as hoarse as a crow.\n\nThen I stopped, because the last one isn't mine. I sat there in the dark, and I left the gap. And it came up from inside the Vat House, ever so small, over the noise of the loom. She sang it. She'd been *counting*.",
      R),
    Q("clr_holding_on", "Three Years in the Ground", TAMSIN, "Root-Digger's", 44, 45,
      "Madder's a patient sort of plant. It's nothing to look at on top, and all of the red's down in the root, and you've got to leave it for three years. This lot was planted by my husband. He'd be cross with me. They ought to have been dug last autumn. "
      "I put the fork in, and it pulled *back*. I know how that sounds. They don't want to come up. They've felt it all going past them down the hill, and they've taken hold of what they've got. Some of them have got so full of it that they've pulled themselves up and gone for a walk. They're red to the elbow, and they'll drag you under if they catch hold of your foot. I can't have them loose in the rows. They'll set off the others.",
      [kill("Madder Root, Dug Up", 8, zone=R)],
      "Snap one, when you've done, and have a look inside. I still like to.",
      "It's quieter up here now, and they've all settled down.\n\nI got down on my knees last night, and I talked to the first row. I told them that nobody was going to take it off them. I said that they could have another year if they wanted it. I could've sworn that they let go a bit. My husband used to do that with the hens.",
      R, nxt="clr_share_nothing"),
    Q("clr_share_nothing", "A Year Too Early", PILAR, "Button-Seller's", 44, 45,
      "I buy things. I won't pretend that I don't. A man comes to my counter with something red, and I give him a fair price, and I don't ask. Well, I've started asking. "
      "There's a crowd of pickers up in the Madder Ring with sacks. They go in at night, and they pull up the roots by the armful, they're only two years old, they've hardly got any color in them. They boil it down, and they sell it by the spoonful to people who've sold their beds. One of them tried to sell it to *me*. I was a pickpocket for eleven years, I've done things that I'm not proud of, and I've never stolen anybody's red. Get back what you can, and I'll see that it gets to Tamsin. I'd like it if you were unpleasant about it.",
      [fetch("clrq_madder", 7), kill("Picker With Red Hands", 3, zone=R)],
      "They'll offer you half. It's always half.",
      "She's planted them again. They might take, she says.\n\nI had a woman in this morning who'd come to buy a spoonful. She'd got her wedding ring in her hand. I took her over to the wall, and I lifted her up so that she could get close to the flag, and I held her there until my arms gave out. I didn't charge her anything. Don't tell people.",
      R),
    Q("clr_follow_the_bees", "Somebody Who's Hungry for It", ODA, "Bee-Keeper's", 44, 45,
      "The bees are the ones who found the yellow ring. We'd all been past it. It was foggy, and nobody'd looked up. I followed them with my hand on the old queen's box, and I walked out of the fog, and I cried. "
      "They go up every morning, and they come home every night with their legs yellow. That's what I put in the bread. It's only a pinch, and it doesn't do anything for you, but it makes it a *color*, and the children eat it. This last month some of them haven't come home. They've drunk so much of it that they've forgotten they were ever bees. They're as big as my hand, and they think that the hill's theirs. I'd like my pollen back, and I'd like the old ones to be able to get to the flowers.",
      [fetch("clrq_pollen", 7), kill("Weld Bee", 3, zone=R)],
      "Move slowly, and hum. It doesn't matter what you hum, they aren't musical.",
      "That's enough for forty loaves. Take the first one, it's by the window.\n\nI've told the little ones that it's the sun that does it. It nearly is. I had one of them ask me if he could have the end bit, and he didn't eat it. He's got it on the shelf over his bed.",
      R),
    Q("clr_what_the_straw_wants", "It Wants to Be a Field", YUSUF, "Hill-Watcher's", 44, 45,
      "I stood those up. I did them when I first came, for the company. There were six of them, and I put my old coats on them, and I used to say good morning. I'd got names for them all. "
      "It's got into the straw. It *is* straw, so I suppose that it would. They've been going about the hill at night, picking up every bit of yellow that they can find, and stuffing it down their fronts. I followed them. I think that they're trying to be a field again. I'd let them get on with it, only they've been pulling it up by the roots, and there's a sickle, and one of them took a swing at a child. There are a great many more than six.",
      [kill("Straw Man, Still Yellow", 8, zone=R)],
      "If one of them's wearing a brown coat with a patch on the arm, that's Mustafa. He was always the nicest.",
      "I found Mustafa's coat. I've spread out what was in him, over on the bare patch at the top.\n\nIt's come up. I went to look before breakfast. It isn't much, it's about as big as a tablecloth, but it's wheat, and it's standing up. So he did it. The rest of them were going about it the wrong way.",
      R, nxt="clr_extremely_cheerful"),
    Q("clr_extremely_cheerful", "Extremely Cheerful", YUSUF, "Cheerful", 44, 45,
      "I'm perfectly all right. It's a lovely color! It's the color of the sun, and of egg yolks, and of lemons, and of butter, and I've been through all of them, I've got a list. I've been through it a good many times. "
      "Somebody's got to be up here. If the ring goes, then there ought to be somebody who saw it. I drew the short straw. I say that I drew it. I put my hand up. I'd only just come, and I didn't know anybody, and I thought that it would be a nice way to be useful. You haven't got to do anything. It's just that people come up here and they look at the hill. You're looking at me. Would you mind sitting down?",
      [ask("green", "go_home", "who_else")],
      "I made tea. It's yellow, I'm afraid.",
      "Well, that's the longest that I've talked to anybody since the winter.\n\nI'm going to go down on Friday. I'm going to have a bath, and I'm going to stay for my dinner. Oda's coming up to sit with the hill, and she's bringing the bees. I've asked Benoit if there's a room without any windows.\n\nI'm not packing. I've been packed for two years.",
      R),
    Q("clr_the_last_ones_left", "The Last Ones Left", ISHBEL, "Woad-Wife's", 45, 46,
      "There've been MacAras picking woad in the Blue Hollow for four generations, mother and daughter, and we'd never had a stick of trouble. Those lads down in the reeds were the ones who used to carry my baskets. "
      "They got hold of an idea. It was Domnhall's, he's always been the one for ideas. He said that it was all going, and that whoever had the most of it on him at the end would be the last man left with any. So they've painted themselves with it, every inch, and they've been drinking it. They've stopped knowing who I am. They go for anybody who comes near the ring. The herons have done the same, and I can't even be cross with a heron. Knock them down, and knock some sense into them, and don't let them get up again until they're sorry.",
      [kill("Woad-Painted Raider", 7, zone=R), kill("Heron, Bluer Than It Was", 4, zone=R)],
      "Domnhall's got a scar on his chin. I gave him that. He was six, it was with a spoon.",
      "I had three of them up at the house, last night, in blankets, with their teeth chattering. They'd been scrubbing at it. It doesn't come off, you know, not for a month, they've all got blue ears.\n\nI gave them their soup. I said, 'And what was the last man left going to *do*, tell me, with nobody to look at him?' They'd none of them thought of that.",
      R, nxt="clr_the_downhill_side"),
    Q("clr_the_downhill_side", "The Downhill Side", ISHBEL, "Gap-Stopper's", 45, 46,
      "I walked right round the ring this morning, with my hand on the stones. There are twelve of them. There are meant to be twelve of them, my grandmother used to make us count. "
      "There are eleven, and a hole. It's on the downhill side. It isn't fallen over, there's nothing there, there's only a dent in the grass where it's been *taken*. It'll have been in the first year, with rollers, at night. And I asked the lads who'd want a thing like that, and Domnhall looked at his feet. He said that there was a lady came, and she'd paid them in silver. She'd been crying. She only wanted a bit of blue. I've got a cartload of rocks, and I've got clay, and I've got a strong back. Will you stand in front of me while I fill it in?",
      [stand("clr_hold_the_gap", "Hold the gap in the Woad Ring while Ishbel fills it")],
      "I'll be singing. It's to keep the time, so you needn't clap.",
      "That's four years I've been blaming the weather.\n\nI'm not angry with her. I thought that I would be. I stood there last night with my hand on the new bit, and it's all lumps, my grandmother'd be ashamed of it. I thought, if my girl had wanted something, and it was only a wee bit of blue, and there was such a lot of it...\n\nWell, I'd have paid them in silver as well.",
      R),
    Q("clr_only_pale", "They're Only Pale", ESKIL, "Forester's", 43, 45,
      "Put your hand on that one. Go on, take your glove off. You can feel it, can't you? It's slow, but it's going up. That tree's as alive as you are. "
      "People have started to come in here with saws. They say, 'It's all dead, Eskil, it'll only fall on somebody.' I've had to stand in front of an oak. I'll tell you what doesn't help. It's gone so quiet that it frightens them. The birds have left, apart from the owls, and you can't hear an owl. It'll take the hat off your head in broad daylight now, it can't tell when it's night. And the wolves have come in under the trees. If I could get a few people to walk through here and not be bitten, then they'd see. It wants visitors.",
      [kill("Owl Gone White", 6, zone=R), kill("Washed-Out Wolf", 5, zone=R)],
      "I'll be the one who's talking to a birch. Don't mind me.",
      "I brought eleven of them through this morning. I made them all take one glove off.\n\nThere was a lad with a saw. He stood there with his palm on the big oak for the longest time. He said, 'It's humming.' I said, 'That's right.' He's asked me what they were all called, and I've told him that it'll take a while.",
      R, nxt="clr_banners"),
    Q("clr_banners", "The Hart With the Banners On", ESKIL, "Hart-Watcher's", 44, 45,
      "There was a day that they kept, in the old times, when the dyers would tie a ribbon on for every color they'd made that year. They'd catch the biggest stag in the wood, they'd tie them on to his antlers, and they'd let him go again. It was for luck. You'd see him for weeks afterwards, going through the trees like a parade. "
      "He's still got them on. I think that he's the last one that they did. It's four years, and they've held. He's the only thing in this whole wood with any color to him, and everybody who sees him wants a piece of it. They've been after him with nets, with crossbows. He's run half mad. He'll kill the next person he sees, or he'll break his heart. I've known him since he was a calf, and I can't get within a hundred yards. I don't like to ask you.",
      [boss("The Hart With the Banners On", R)],
      "If you can get him to stop running, then that's all that I want.",
      "He lay down? With his head in your lap?\n\nI've been to see him. I took the ribbons off, one at a time, and he let me. I've kept them for the wall. There's a mark on his neck where the knot was.\n\nHe got up when I'd done. He's as grey as the rest of them, you can't tell him from the trees. He walked off, and nobody so much as turned their head. He looked ever so pleased.",
      R),
    Q("clr_white_on_white", "White on White", ANNIS, "Shepherd's", 44, 45,
      "I've got two hundred sheep, and they're white, and it's white grass, and there's a white sky. I've never lost one yet. You don't look for the sheep. You look for the bit of the hill that's chewing. "
      "Now I'll tell you what I can't have. I can't have the hares boxing them. They used to keep to the top. They've got proud, since everything else went grey, and they come down here in a gang, and they stand up on their back legs and hit my lambs. There's something wrong with the flints, too. They've been lying in that chalk since before there was anybody, and they've started to sit up. If you hear a sort of a click behind you, that's one of them opening its eyes.",
      [kill("Boxing Hare", 6, zone=R), kill("Flint-Back", 5, zone=R)],
      "Look for the bit that isn't chewing.",
      "That'll do, Fly, come by! There's a good dog.\n\nThat's a black dog, by the way. She's *black*, she always was, and it's not gone. People walk all the way up here from the town to look at my dog. She thinks that it's because she's clever.",
      R, nxt="clr_old_jack"),
    Q("clr_old_jack", "He Hadn't Moved", ANNIS, "Warren-Runner's", 45, 45,
      "There's a story that we tell up here. When the grey came, it came up out of the bowl like the tide, and everybody ran. It got as far as the edge of the chalk. Old Jack was sitting there. He's a hare, he's as big as a calf, and he's got a torn ear. It came up as far as his front feet, and he looked at it, and it stopped. "
      "My father says that it's because we were white already, and there was nothing to take. I know which one I'd sooner believe. The dyers would leave a cabbage out for him every year, and nobody has since. He's got it into his head that the whole hill's against him. He's had the front door off my lambing shed. He's down in the warren, and he's got all the other hares stamping. I've got a cabbage, but I'm not going in there with it until somebody's had a word.",
      [boss("Old Jack, Who's Always Been White", J), kill("Warren Hare", 5, zone=J)],
      "Mind your legs. He's one for the shins.",
      "I took it down to him. I put it on the big stone, and I sat a good way off, and I looked the other way. That's manners, with a hare.\n\nIt took him an hour. I could hear him chewing. When I got up to go he was sitting in the doorway, with the leaf hanging out of his mouth, looking down the hill at all that grey. He looked as if he was only waiting for it to try again.",
      R),
    Q("clr_how_hot_it_is", "How Hot It Is", HROLF, "Fire-Reader's", 45, 46,
      "I told you that it's the fire I miss. I'll tell you why, and it isn't sentiment. A fire talks. It's a dull red, and then it's a cherry, and then it's orange, and there's a straw color, and that's the one you want, and if it's white then you've burned it, lad, start again. My master hit me with a hammer until I could tell them apart. Now it's grey, and it's light grey. I've ruined nineteen blades this year. "
      "But there's a hole in the hill, out past the Madder Ring, where they used to dig red earth. It's never faded down there. I want a few lumps of it. I'm going to set them in a row along the hearth, from the yellow to the darkest, and then I'll have something to hold up next to it. The diggers dug through into something, and they've turned to clay themselves. You'll have to talk to whatever's at the bottom.",
      [fetch("clrq_ochre", 6), boss("What They Dug Past", P)],
      "Bring me a good dark one. I've always been able to find a yellow.",
      "Put them down there. No, that's cherry, it goes next to the orange.\n\nCome and look at this. It's still grey, it looks like nothing. But I hold up the third one, like that, and I squint, and it's the same grey. It's the *same grey*! That's as sweet a straw color as I ever saw in my life.\n\nPass me the tongs.",
      R),
    Q("clr_grandmother_dust", "It's Been at the Flag", PILAR, "Lamp-Holder's", 45, 45,
      "I went to look at the wall last night, with a candle, the way that I do. There's a hole in the flag. It was in the red. It had a neat little edge to it. "
      "I know a moth when I see one. My aunt had a fur coat. This one's as big as a barn door, and she's grey, so you can't see her. She comes in off the Downs after dark, and she folds herself up against the side of a house as if she was a shutter. She's had a bite out of the boat as well. That belonged to a little boy. I've been sitting up with a broom. I'm not somebody who sits up with a broom! She'll go home at sunrise, up on the chalk, and I'd like you to be there.",
      [boss("Grandmother Dust", R)],
      "Take a lamp. She can't help it, poor old thing. It's how they get all of them.",
      "I've darned the flag. I used the lining of my own coat, it was the only red thing that I've got, apart from the button.\n\nIt doesn't match. You can see just where I did it. Odalys says that it's the best bit. I told her that she's soft in the head, and then I went back out and I looked at it for a while.",
      R),
    Q("clr_three_in_a_jar", "They Won't Mix", ZAL, "Dye-Pot Stirrer's", 45, 46,
      "You seen dat runoff down by de pool? It get up an' it walk around. It got all de red in it, an' de yellow an' de blue, all goin' round, an' dey don' never touch. You put red an' blue in *my* pot, you get purple before you can say your own name. "
      "So I been t'inkin'. It ain't dat dey can't mix. Dey don' *want* to. Dey know which field dey come from! You bring me some, in de jar, an' I sit down wit' it, an' I ask it nice, an' maybe I can get de red to come out by itself. If one jar can go home, mon, den all of it can go home. Dat's what I want to know. Mind your boots.",
      [fetch("clrq_runoff", 6), kill("Runoff, Unmixed", 4, zone=R)],
      "Don' you shake it. It get upset.",
      "You come look at dis! I put de jar in de window, on de side dat face de Madder Ring. I don' do not'in'. I went to bed.\n\nAn' dis mornin' de red's all on de one side. It's got its nose up against de glass! De yellow gone over dere, an' de blue dere. Dey all lookin' out of a different window.\n\nIt want to go *home*. You go tell Odalys. No, you wait, I'm goin' to tell her.",
      R),
    Q("clr_nobody", "Nobody in Particular", ALASDAIR, "Unremarkable", 45, 46,
      "I'm going to be honest with you, since you've got an honest sort of face. I walked up to the Blank last month. That's where it went first. There isn't any grass there, it's just white, and there's an arch, and there's nothing behind it. I'd thought that I might stay. "
      "You can see how it'd appeal. I've been a dead man for a good while now, and people scream. Up there nobody's anybody. I sat down, and it was very peaceful, and I'd got as far as not being sure what my name was. And one of them came and sat down next to me. It hadn't got a face. It put its hand on my arm, it was ever so friendly. I ran the whole way back. I've been thinking about it ever since. They were people. Would you go up there, and see if there's anybody left who knows who they were? And if there isn't, then I'd rather that they didn't have any more company.",
      [steps([(*AT["blank"], "It's white in every direction. There's an arch, and you walk through it, and you're on the other side of it. You go to say your own name out loud, only to hear it, and there's quite a long pause first.")], "Go through the arch in the middle of the Blank", R), kill("Nobody in Particular", 7, zone=R)],
      "Say your name as you go. I'd write it on your hand.",
      "There wasn't anybody, was there? I thought not.\n\nI've had a card made. It says, 'Alasdair Mould,' and it says, 'Deceased.' I gave one to that lady, the one who took my arm. She read it, and she looked at me, properly. I waited for it. She said, 'Well, Mr. Mould, are you going up the hill again on Sunday?'",
      R),
    Q("clr_purple", "The Rook Who Stole Purple", NADIA, "Purple-Finder's", 46, 46,
      "It's for my little boy. He's four, and he's asleep, so keep your voice down. He was born the winter after, and he knows grey, and he knows light grey, and he knows the one on Zal'amari's jar. She told him that there's one called *purple*. She said that it's what you get if red and blue have a baby. He said, 'Can I see it?' and I had to say that there wasn't any. "
      "There was a bit. It was on a lady's hat, and a bird took it. It's a great big rook. It's got it all over itself, and it walks up and down on the roof of the Vat House, and it won't let anybody look for longer than a minute. I've told a lot of lies to that boy to keep him cheerful. I'd like to be able to tell him one thing and then *show* him.",
      [boss("The Rook Who Stole Purple", R)],
      "It doesn't have to be a big piece.",
      "I held it up in front of the window, and he didn't say anything at all. He always says something.\n\nThen he said, 'It's when it's nearly bedtime, and it's not dark yet, and you can still hear everybody talking downstairs.'\n\nI've been trying to think of a better way to put it ever since. I used to teach art.",
      R),
    Q("clr_what_was_it_like", "What It Was Like", MIREILLE, "Mireille's", 45, 46,
      "You go in and out of the rings, don't you? I've seen you come back. You've always got something on your boots. "
      "I don't go. It's better if I don't. I've got used to it, I think that I might even like it, you can see the shapes of things. But I was doing the dishes, and I thought of that bowl, and I can say the word, I can say 'blue.' It's like having somebody's name and not being able to get the face. I don't want to *see* it. I only wondered if you'd tell me. You needn't make it pretty.",
      [ask("blue", "red", "mother")],
      "You can sit down. It's a clean chair.",
      "Thank you. That's what I wanted. I'd got it nearly right.\n\nShe used to sing the last verse, you know. All the other verses are about work, and hers is about going home. She'd come in at the door still humming it.\n\nI can hear that loom from here, when the wind's in the north. I expect that you thought it was a mill.",
      R, nxt="clr_the_sea_and_back"),
    Q("clr_the_sea_and_back", "Go and Look at It for Me", MIREILLE, "Sea-Gazer's", 45, 46,
      "I've got something to ask you, and you'll think that it's a long way to go for it. "
      "There's a beach on the Feralas side, down past the Twin Colossals. She took me there. I was seven, and I'd had a fever. She'd carried me the last part on her back, and she put me down on the sand, and she said, 'There. That's what I'm trying to do, every day, in a bucket, and I've never got it yet.' I've been thinking that somebody ought to go and see that it's still that color. I'd go myself, only then I'd know. You'll have to stand in the same place. There's a flat rock.",
      [steps([(56, 78, "It's still doing it. It's green where it's thin, and it's blue where it isn't, and further out there's a color that hasn't got a name. There's a flat rock. Somebody's scratched two lines on it, a tall one and a short one, holding hands.")], "Look at the sea from the flat rock on the Forgotten Coast", "forgotten_coast")],
      "Take your time over it. That's what she'd say.",
      "It's still there? All of it, and nobody's had to *hold on* to it?\n\nThere were two lines on the rock. I'd forgotten that I did that. I'd got a shell, and I pressed so hard that it broke.\n\nI want to go and get her. I don't care about the dress. I never cared about the dress, I wanted to go to the *dance*.",
      R, nxt="clr_the_water_gate"),
    Q("clr_the_water_gate", "By the Water Gate", BERTIL, "Vat-Breaker's", 46, 47,
      "She told me. She walked right up to my loom, and she said, 'Bertil, how do I get in?' I haven't heard her raise her voice in four years. I've known that child since she was as high as a shuttle. "
      "It's a ring, that house. Nobody can go straight to the loom, it was so that the steam wouldn't get to the cloth. You go in at the drying hall, and you go round, and it's red, and yellow, and then blue. It was always that way. There's a vat in each of them, and they've been left on the boil for four years with nobody to skim them. The mordant's in the yellow one. That's the stuff that makes the color stay, and it'll take the skin off you. And Orrin's in the blue room. He went back for her, at the end, he was the only one of us who did. I don't think that he'll know you. Go round, and put the fires out. Then somebody can get to her.",
      [boss("What Settled in the Red Vat", V), boss("The Mordant", V), boss("Blue-Handed Orrin", V)],
      "Don't breathe in, in the yellow room. We used to hold our noses and run.",
      "The fires are out. I can see it from here, there isn't any steam.\n\nHe was the best of us, was Orrin. He taught me to tie a weaver's knot. I'd got nine thumbs, and he sat with me until eight o'clock at night, and he said, 'It only has to hold, son. It doesn't have to be pretty.'\n\nShe'll be on her own now, with that thing. You'd better go quickly.",
      R, nxt="clr_the_last_row"),
    Q("clr_the_last_row", "The Last Row", MIREILLE, "Dressmaker's", 47, 47,
      "I'm coming as far as the door. I've got my good shoes on. "
      "Everybody calls her Isaure, and I call her Mum, and she won't look round for either. You'll have to stop her hands. I've been trying to think what I'd say, and it's all stupid. I was going to say, 'Mum, it's time for your dinner.' She's not a bad person. She started it because she loves me, and then she found out what it was doing, and she thought that if she kept it on the loom then at least it'd be *busy*. She's been holding it shut. She's been holding it shut with both hands for four years, and nobody ever went in to help her. So stop her, and then it'll get up. You'll know what to do about that. Don't let it look at you for too long.",
      [boss("Isaure Vell, Master Dyer", V), boss("The Cloth of Every Color", V)],
      "Tell her that it's six o'clock.",
      "She's asleep in my bed, and she's got her shoes on, I couldn't get them off her. She put her hand up when I came in, and she felt my face, all over, like she was looking for something. She said, 'You've grown.' She said, 'I hadn't got the hem done.'\n\nI told her that it was lovely. I told her that I'd wear it.\n\nI've got a yard of it here. It isn't doing anything. It's only cloth. It's the ugliest thing that I ever saw in my life, it's got *everything* on it.",
      R, nxt="clr_what_to_have_first"),
    Q("clr_what_to_have_first", "What to Have Back First", ODALYS, "First Light's", 46, 47,
      "It's all stopped running. Chidi came running up in with no trousers on. The step's still *red*. He did it last night, and it's still there, and he's sitting on the pavement, and he won't let anybody tread on it. "
      "So it's all in that pool, and it's got to come back up. Zal'amari says that it knows the way, and that we've only to let it. And we've had a meeting. I've never heard anything like it. Half of them want green first, for the trees. Eskil banged on the table. Hrolf wants red, and he won't say why. Somebody said *pink*, and there was a fight. I told them that I didn't think it was going to ask us. But there'll be others who've heard, and they'll have brought their sacks, and I don't want it to take one look at us and stop where it is. Will you stand by the water with us?",
      [stand("clr_first_back", "Stand by the pool in the Run while the color comes back")],
      "I've told Nadia to bring her boy. He ought to be able to see.",
      "It's got as far as my window box. I sat and watched it from my kitchen. It did the geraniums, and then it had a rest.\n\nIt's going to take years. It's doing it a field at a time, and it does one leaf, and then it goes back and does it again. Bertil says that it's how anybody'd do it who cared about the work.\n\nThey asked me about the wall. Everybody can have their things back, there's no need for it now. I put a notice up, and nobody's come. I went out there this evening, and somebody had put up another nail.",
      R),
]
