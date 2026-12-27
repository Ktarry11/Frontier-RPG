"""The Round Road's quests, talks and scripted fights (docs/round_road_brief.md). Read by tools/round_road_data.py. More than half of them have something to kill or gather in them.

HOW IT GOES. The road's a circle, and the last temple's missing, and nobody can finish. The steps up to it are there for anybody who's already been round once, and so far that's only you. Inside it, four thousand staffs have been waiting to see if anybody'd come back.
Once it's open people can get to the end. The last thing that you do on a round road is go back to the first temple and say thank you, and that's when most of them ask what the weather's doing tomorrow.
"""
from tools import handbuilt_home_round_road as TW
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss

R, E88, W, P = "round_road", "eighty-eighth", "whirl", "kitchen_on_the_pass"
(HARUKO, KANAE, SHIGERU, MORI, URZOK, EDMUND, LINNEA, ITO, AKECHETA, AMA) = ("rnd_innkeeper", "rnd_smith", "rnd_stamps", "rnd_bus", "rnd_orc", "rnd_edmund", "rnd_linnea", "rnd_cook", "rnd_herd", "rnd_weaver")
KONDO = "rnd_kondo"
NOZOMI, YOSHIO, RYOSEN, FUMIKO = "rnd_tea", "rnd_bridge", "rnd_gate", "rnd_lamp"
AT = TW.SPOTS

STARTER_DROPS = {"Sandals, Worn Through": [("rndq_letter", "Letter in the Toe of a Sandal", "Somebody's folded it up very small and walked on it for seven hundred miles.", 0.12)]}
STARTER_IDS = {"rndq_letter": "rnd_in_the_toe"}
FETCH_DROPS = {
    "Raccoon Dog in a Hat": [("rndq_tangerine", "Tangerine, Hardly Bruised", "There's a bite out of it, and it's been turned around so that you wouldn't notice.")],
    "Macaque With Your Staff": [("rndq_staff", "Walker's Staff", "There's a colored cloth on the grip, and four lines written down the side, and tooth marks.")],
    "Mountain Goblin, Very Proud": [("rndq_leaf", "One Perfect Red Leaf", "He'd been keeping it flat, between two boards.")],
    "Three-Legged Crow": [("rndq_bell", "Little Brass Bell", "You tie it to your bag, so that the bears know to be somewhere else.")],
}
CALLED = {"Cedar Stump, Out for a Walk": "stumps", "White Fox on the Wall": "fox", "Raccoon Dog in a Hat": "raccoon dogs", "Macaque With Your Staff": "monkey", "Moss-Back Boar": "boar", "Umbrella Nobody Came Back For": "umbrellas", "River Child": "children", "Gorge Salamander": "salamanders",
          "Mountain Goblin, Very Proud": "gentlemen", "Three-Legged Crow": "crows", "Cliff Serow": "serow", "Sandals, Worn Through": "sandals", "Walker With No Face": "faces", "Lantern That Got Up": "lanterns", "The Raccoon Dog Who Sold You That": "a leaf", "Longer Than the Bridge": "centipede",
          "The One Who Says Ah": "gate", "The One Who Says Um": "gate", "Everything They Were Carrying": "bundles", "The Bell Nobody's Rung": "bell", "Everybody's Staff": "staff", "The Carp That Got Up the Falls": "carp", "The Old Woman With the Good Knife": "old woman", "Whirlpool Imp": "imps"}

FIGHTS = {
    "rnd_other_half": dict(zone="The Round Road", at=AT["bridge_end"], radius=5, level=24, waves=[["River Child", "River Child"], ["Gorge Salamander", "River Child", "River Child"], ["River Child", "River Child", "Gorge Salamander", "River Child"]], where="the near end of the vine bridge",
                           intro="The old bridge is down. It's lying in the river like a dropped ribbon, and there's one new vine across, and there are nineteen people on it, tying knots with their feet over nothing. \"Don't let anything pull it,\" says Yoshio. Down in the green water a lot of small round heads have come up to look.",
                           between=["\"That's the second line!\" They're singing, out there. It's how they keep the knots in time, and there's a troll's voice in it, a bit behind, getting the words wrong.", "One of the river children has stopped at the edge of the bank. He's holding on to a loose end. He looks at it, and he looks at you, and he hands it up to somebody, very carefully, so as not to spill. The others haven't noticed."],
                           won="Yoshio walks out to the middle. He jumps, once, with both feet. The whole thing swings out over the gorge and comes back, and nineteen people breathe out.\n\n\"There,\" he says. \"It's twelve hundred years old.\""),
    "rnd_all_of_them": dict(zone="The Round Road", at=AT["steps_foot"], radius=6, level=25, waves=[["Walker With No Face", "Walker With No Face"], ["Lantern That Got Up", "Walker With No Face", "Lantern That Got Up"], ["Walker With No Face", "Lantern That Got Up", "Walker With No Face", "Walker With No Face"]], where="the bottom of the Steps",
                            intro="They've all come up from the garden. There are eleven hundred of them, in white, and you can hear the little bells. The Abbot's at the front in his good sandals. He's looking at the place where you said that the steps were, and he can't see a thing, and he's lifted his foot up anyway.",
                            between=["\"I'm standing on something,\" says the Abbot. He sounds about six years old. \"I'm standing on something, and it isn't there.\" Behind him somebody's started to cry, and they've started to push.", "Mori's got the flag up. \"Two at a time, please, ladies and gentlemen! Mind the gentleman's staff!\" Not one of them can see it, and they're all going up."],
                            won="It takes the whole of the afternoon. They go past you in twos, up into the cloud, and every one of them bobs their head to you as they go by. You can hear the bells for a long time after you can't see them.\n\nLinnea's the last one. She stops with one foot on the bottom step. \"I haven't decided yet,\" she says, and she goes up."),
}

TOPICS = {
    "rnd_two_things": {
        "sky": ("\"It's only sky and sea.\"", "That's all that he had. He sat in there for a whole winter, and he'd come from a big house with a great many things in it.\n\nPeople ask me what the secret is. I tell them that there's a hole in a rock, and that you can see out of it."),
        "finished": ("\"What did he do when he'd finished?\"", "He went round again. That's what they say. They say that he's still going, and he's always just in front of you, and if you'd like to meet him then you've got to walk it the wrong way about.\n\nI've often thought that you'd not know. You'd nod to each other, wouldn't you? You'd say, 'It's a hot one.'"),
        "tired": ("\"You sound tired.\"", "I suppose that I am. I came for a week. I looked after my mother for nine years, and then one day I didn't have to, and I'd no idea what I was meant to do with my hands.\n\nThank you, nobody's ever asked. They come down here and tell me about their feet."),
    },
    "rnd_the_flag": {
        "put_down": ("\"You could put it down for a minute.\"", "I couldn't do that. Mrs. Kondo's eighty-three, and she can't see past the end of her arm, and she can see *yellow*. If I put it down then she'd stop.\n\nCould you just hold it for me? It's only for a minute. Oh, that's my shoulder. I'd forgotten that I'd got one."),
        "bus": ("\"What was the bus like?\"", "She was a Hino, she was a nineteen ninety-eight. She'd got antimacassars, and a karaoke machine. There was a knack to third gear. I used to talk to her on the hills.\n\nWe were in the car park at Eighty-Seven, and I'd gone to get them their tickets, and I turned round. There was only the oil stain. I've got it marked off with some stones."),
        "tell_them": ("\"Have you told them that you don't know the way?\"", "They all know. Mr. Hayashi took me to one side in the first week. He said, 'Mori, we're all aware. We've had a meeting. We'd like you to carry on.'\n\nThey pack me a lunch."),
    },
}

QUESTS = [
    Q("rnd_a_clean_page", "A Clean Page", SHIGERU, "Stamp-Bearer's", 22, 24,
      "You haven't got a book. Everybody's got a book. Here, I'll start you a clean one, and we'll say no more about it. It's three red stamps, and I write the name over the top, and then you blow on it. *There.* That's Number One, and now you're a walker, and people will give you tangerines. "
      "You go out of the gate and you turn left. Everybody turns left. The first bit's the Cedar Mile, and it's a thousand years old, and it's the best walk in the world. But the stumps have started to get up. When a tree's been standing in the one place for four hundred years, and it's been cut down, I don't suppose you can blame it for wanting to have a look around. They sit in the middle of the path, though, and they trip people. There's a fox, as well. There's always a fox. Clear me the way as far as the big lantern, and then come back and I'll see that your page is dry.",
      [kill("Cedar Stump, Out for a Walk", 7, zone=R), kill("White Fox on the Wall", 4, zone=R)],
      "If you hear a stick tapping along next to you, and there's nobody there, then you're doing it right.",
      "It's all dry. Look at that, there's not a smudge on it.\n\nYou've done this before, haven't you? I don't mean here. I can tell by how you came in through the gate. People who are starting look up at it. You looked at the step.",
      R, nxt="rnd_walkers_lunch"),
    Q("rnd_walkers_lunch", "You Don't Pay for a Walker's Lunch", ITO, "Tangerine-Carrier's", 22, 24,
      "It's a rice ball, and it's a tangerine, and it's in a bit of cloth. I do sixty a day. I put them out on the wall at five in the morning. I don't stop to be thanked, it embarrasses everybody. "
      "I've been short, this last month. I counted out sixty, and people were still going by hungry. So I got up at four, and I sat behind the wall with a broom. They came along in a line! They'd each got a hat on, and a stick, and a little white coat made out of a pillowcase. They bowed to me. They each took one, and they went round the corner, and they took their hats off, and they were *raccoon dogs*. I didn't know what to do. They'd bowed so nicely. But I've got people going up to the Red Valley on nothing but water. See if you can get some of them back.",
      [fetch("rndq_tangerine", 7), kill("Raccoon Dog in a Hat", 3, zone=R)],
      "Whatever they offer you for them, say no. It'll be a leaf.",
      "Seven, and there's hardly a mark on them. You're a good child, sit down there.\n\nI've made up my mind. I'm going to do seventy. I'll put ten of them out on the low bit of the wall, round the back, where nobody need see. If they're going to dress up for it, then they're walkers.",
      R, nxt="rnd_not_the_dish_rack"),
    Q("rnd_not_the_dish_rack", "It's Walked Further Than You Have", HARUKO, "Staff-Washer's", 22, 24,
      "When you come in at the door, you put your staff in the rack, and you wash its foot before you wash your own. That's the rule. It isn't a stick. It's *him*, the first one who ever walked it, and he's walked next to you all day, and he's got mud on him. "
      "I had thirty-one of them in that rack last night. I went out for the washing, and when I came back in there was a monkey going over the wall with four of them under its arm. They've got them up at the hot water. They sit in the pool all day with only their heads out, and they poke each other. There's an old gentleman upstairs who won't come out of his room. He's walked with that one since his wife died. He says that he can't very well go without them both.",
      [fetch("rndq_staff", 7), kill("Macaque With Your Staff", 3, zone=R)],
      "Carry them upright, if you would. You wouldn't carry a person under your arm.",
      "I've washed them, every one, and I've dried them, and I took the old gentleman's up to him myself. I stood it by his door and I knocked.\n\nHe came out with his hair combed. He looked at it, and he said, 'You've been in the bath, haven't you?' Then he laughed. I've not heard him do that.",
      R),
    Q("rnd_something_to_carry", "Something to Carry", URZOK, "Penitent's", 22, 24,
      "I'll tell you why I'm walking, because you haven't asked me. It was at a farm in Ashenvale. It wasn't a battle. There was a man in a doorway. I was eighteen, and I was frightened, and he'd only got a ladle. I've got the ladle. It's in my bag. "
      "You carry it round, and you put it down at the end, and nobody asks you what it was. I liked that. In the Horde they'd ask, and then they'd tell me that it was all right. It's not all right. I'm on my eleventh round. My feet are strong, and I get along with everybody, and I've started to talk to it. I caught myself this morning, I said, 'It's going to rain, ladle.' I don't want to get used to it. Walk the next bit with me. There's boar all over the Tea Hills, and there's nothing like somebody trying to kill you to keep you honest.",
      [kill("Moss-Back Boar", 8, zone=R)],
      "I'll stay on the path. I've done enough of the other thing.",
      "That was good. I didn't think about it for a whole hour, and then I did.\n\nThe Tea-Woman gave us both a cup. She didn't ask me anything. She only said, 'That's a heavy bag,' and I said that it was. I think that that might be the most that I've ever told anybody. Other than you.",
      R),
    Q("rnd_genuine_silk", "Genuine Silk", NOZOMI, "Tea-Picker's", 23, 24,
      "I've been had. I'm so *angry*. I'm the fourth in my family to work this hill, and my grandmother could tell a liar by how he held his cup. A man came by in a big hat. He'd got a bolt of silk, blue, with cranes on it, and he said that it'd been his mother's. I gave him my whole spring picking. It was the first flush! I drink that by myself with the door shut! "
      "I got it home, and I unrolled it on the bed, and it was a leaf. It was one large leaf. I should've looked at his feet. You can always tell by the feet. He's got my tea up there on the ridge, and he's having a party with it, I can hear them drumming on their stomachs.",
      [boss("The Raccoon Dog Who Sold You That", R)],
      "He'll try to sell you something. He can't help it. He'd try and sell you his own tail.",
      "He's drunk it. He's drunk the lot, the wretch. He's left me the tin. He's washed it out, and he's put something in the bottom.\n\nIt's blue silk. It's got cranes on. It's a real one, it's only about as big as my hand, and it's very old.\n\nWell, now I don't know what to think. I believe that it might have been his mother's.",
      R),
    Q("rnd_mustnt_spill", "It Mustn't Spill", YOSHIO, "Bridge-Weaver's", 23, 24,
      "There are children in the river. They aren't children. They've got a shell, and a beak, and a bowl of water in the top of their heads, and they'll have you by the ankle, and that's the last that anybody'll see of you. "
      "My father told me that what you do is bow. They're very well brought up, and they've got to bow back, and all the water runs out of their heads, and then they can't move. I've done it for fifty years. It's always worked. But there's a great many of them now, and it's got into the salamanders as well, and I can't be bowing to all of that, I've got a bridge to see to. It's three years, and it's time to take it down. I'll have nineteen people hanging over that river on one vine. I'd like for there to be some room under them.",
      [kill("River Child", 7, zone=R), kill("Gorge Salamander", 5, zone=R)],
      "Mind your manners. I'm not joking. It's the only thing that they respect.",
      "I watched you from the middle. You bowed to the last one. I saw him bow back, and I saw you fill his head up again out of your own hat before you let him go.\n\nMy father used to do that. He never told me about it. I only saw him the once, and I thought that I'd dreamed it.",
      R, nxt="rnd_other_half_q"),
    Q("rnd_other_half_q", "The Same Bridge", AMA, "Vine-Knotter's", 24, 25,
      "Dis is de day, mon. We cut her down dis mornin'. I had de knife in my hand, an' I couldn't do it. T'ree years I been learnin' dat bridge! De old man put his hand over mine, an' he push. She went down in de river like a big sigh. "
      "Now we make her again. It's de same vines, an' de same knots, an' de same song. I say to him, 'So where's de bridge now? Is it de one in de river, or is it de one dat we ain't made yet?' He say, 'It's in your hands, you're holding it up, pay attention.' So dat's me told. But dere's somet'in' down in dat water dat like to pull on a loose end. We only got de one line across. You stand on de bank, an' you don' let nobody touch it till de song is done.",
      [stand("rnd_other_half", "Guard the near end of the Vine Bridge while they build it again")],
      "It got forty-four verses. I only know t'irty.",
      "You feel dat? You jump on it, go on! See how she *swing*!\n\nI tied de last one. De old man check it, an' he check it again, an' he didn't say nothin', he just walk across. He's seventy-t'ree year old. He say dat de next one's mine to lead, an' he'll be sittin' on de bank wit' a cup of tea, tellin' me what I did wrong.",
      R, nxt="rnd_longer_than"),
    Q("rnd_longer_than", "Longer Than the Bridge", YOSHIO, "Archer's", 25, 25,
      "I didn't want to say it in front of the others. When the old bridge went into the river, something moved it out of the way. "
      "There's a story. There was a centipede that went seven times round a mountain, and it ate dragons. An archer shot it. He shot it twice, and the arrows bounced, and then he remembered something, and he licked the third one. It can't abide spit. That's the whole of the story. My mother used to tell it to me when I wouldn't eat my dinner. Well, there's one under my bridge. I measured it as it went by, against the posts. I've got ninety paces of bridge, and I got to ninety, and there was still more of it coming.",
      [boss("Longer Than the Bridge", R)],
      "Lick whatever you're going to hit it with. I know what it sounds like, but do it.",
      "You did lick it? I'd have been ever so cross if my mother had been right, and I'd never told you.\n\nThe nineteen of them walked across tonight with lanterns, just for the pleasure of it. I counted the paces, and it's ninety-one. It's always been ninety. I think that she's tied an extra knot.",
      R),
    Q("rnd_one_perfect_leaf", "Come As I Am", EDMUND, "Late Walker's", 24, 25,
      "I died in a ditch outside Brill, and I got up again, and I was very cross about it for some years. Then I heard that there was a road where you dress for your own funeral and then go for a nice walk. I thought, 'Edmund, that's you.' "
      "I'd like to leave something at each of the temples. The living leave a coin. I haven't got a coin. I've been leaving a leaf, a red one, out of the Valley, it's the best color that there is, it's like being shouted at. But there are some gentlemen up there with very long noses and a great opinion of themselves, and they've been *collecting*. They've got the good ones pressed between boards. One of them told me that I wasn't fit to pick up a leaf, because I hadn't suffered. I showed him my ribs. He said that it wasn't the same thing.",
      [fetch("rndq_leaf", 6), kill("Mountain Goblin, Very Proud", 3, zone=R)],
      "They can't stand to be laughed at. I'd start with the nose.",
      "Oh, look at them. That one's still got the green in the middle.\n\nI left the first of them at the little shrine by the bridge. I stood there for a bit. I've been round four times, and I'd always thought that I was doing it for a joke. I'd got my head bowed, you know, and my hands like this. I thought, 'Who are you doing this for, you old fool?' And I'd really like to know.",
      R),
    Q("rnd_so_the_bears_know", "So the Bears Know", AKECHETA, "Herd-Walker's", 23, 24,
      "They all tie a bell on. It's a small one, it's brass, it goes on the bag. I asked what it was for, and a woman said that it was so the bears would know to be somewhere else. I thought that that was very courteous. "
      "I've been walking at the back. That's where I'd walk with a herd. You hear all of the bells in front of you, going up through the trees, and you know that they're all right. There are fewer of them this month. I went to look, and it's the crows, the ones with the three legs. They like anything that shines. So now I've got people in front of me, in the mist, and I can't hear them. A herd that can't hear itself comes apart. I've seen it happen. I'd like to put the bells back.",
      [fetch("rndq_bell", 7), kill("Three-Legged Crow", 3, zone=R)],
      "In my grandmother's stories, a crow with three legs is showing you the way. I'd leave a few of them.",
      "I gave them back out this morning, at the gate. They each shook theirs, once, to see.\n\nIt was thick, up by the Red Valley. I couldn't see my own hand. And there they all were in front of me, going up in a line. I shut my eyes. It was the herd. It was my own herd, on the way up to the summer grass, and I was nine years old, and I was at the back with my uncle.",
      R),
    Q("rnd_the_flag", "The Yellow Flag", MORI, "Tour Leader's", 23, 25,
      "I've got thirty-one of them, and they've paid for nine days. It's been four years. I've done them a refund, on paper. Nobody'll take it. "
      "They're very good about it. They get up, they do their stretches, and they line up behind the flag. I go left. I've been saying the same things on the way round, there's a whole patter that goes with it. 'On your right you'll see the famous Cedar Mile.' They laugh in the same places. I was up in the night, and I thought, I've got to stop, I've got to tell them that I don't know how to get them home. I've been practicing. You've got a kind face, would you let me say it to you?",
      [ask("put_down", "bus", "tell_them")],
      "I won't be long. We leave at eight.",
      "Well, that wasn't at all what I'd practiced.\n\nIt's ten to eight. They're all out there, look, in their hats. Mrs. Kondo's got my lunch.\n\nLadies and gentlemen! On your *right*...",
      R),
    Q("rnd_something_to_hold", "Something to Hold It By", KANAE, "Knife-Grinder's", 23, 24,
      "Everybody wants the blade. They pick it up, and they hold it to the light, and they say, 'Ooh.' Nobody ever looks at the handle. The handle's the bit that you'll be holding for forty years. "
      "I make mine out of cedar. It's got to be a stump that's been standing in the wet for a good long time. It goes hard, and it stops minding things. I used to go up the Mile with a saw, and pick one out, and say sorry to it. Now they've got up, and they won't hold still. And there's a serow on the Cape that's been at my horn pile, and I do the collars out of horn. So I've got nine blades on the bench, and they're the best that I've ever done, and you can't pick one of them up. Would you see to that for me? I'd go, but I'm not allowed to run any more.",
      [kill("Cedar Stump, Out for a Walk", 5, zone=R), kill("Cliff Serow", 6, zone=R)],
      "Say sorry to the stumps, if you don't mind. I always do.",
      "Go on, shut your hand on it, and have a feel. It isn't cold, is it? A bad one's always cold.\n\nI've done nine, and I've kept the tenth back. My hands aren't what they were. I thought that I'd make one to fit them how they are now, and not how they used to be. It's a bit of an odd shape. It's the only one that I've ever made for me.",
      R),
    Q("rnd_hundredth_try", "The Last Ten Feet", LINNEA, "Undecided Walker's", 24, 25,
      "There's a fish. I know, but listen. There's a cave behind the falling water, down at the Cape, and there's a waterfall in it, and there's a *carp*, and it's as big as a bus, and it's trying to get up it. If it gets to the top it turns into a dragon. Fumiko told me. It's always the last ten feet. "
      "I went to watch it every day for a week. I thought that it'd be inspiring. It goes up, and it goes up, and then it falls off. And it's got angry. It's been thrashing around so much in there that the whirl's getting wider, and there was a boat, yesterday, that only just got out. I've done eleven exams, and I passed them all, and I sat there on a rock and I cried about a *fish*. The imps have come up to watch as well, there's a whole row of them, and they laugh at it every time that it falls. I think that somebody's got to tell it that it's allowed to stop.",
      [boss("The Carp That Got Up the Falls", W), kill("Whirlpool Imp", 5, zone=W)],
      "It's got one horn already. It's so close. That's what gets me.",
      "It let go? It just stopped, and it went down, and it was only a fish?\n\nFumiko says that she saw something go out past the point, about sunset. It was long, and it was gold, and it wasn't in any hurry. She says that it wasn't the light. She says that maybe it was never about the ten feet.\n\nI've got a letter from the university. I'm not going to open it yet. I'm not *scared* of it. I just want to see what's round the next bit.",
      R),
    Q("rnd_the_other_room", "Don't Look in the Other Room", HARUKO, "Early Riser's", 24, 25,
      "There's a hut on the pass, above the Red Valley. It's got a light on. I've told my guests for years, 'If you're caught out by the dark, there's an old woman up there who'll take you in.' I'd never met her. I'd only heard. "
      "I had a boy come back down on Monday, with no shoes on. He'd run the whole way. He'd been given soup. She'd told him to warm his feet, and she'd be just a minute, she only had to sharpen something, and he wasn't to look in the other room. So he'd looked. He won't say what he saw. He's sitting in my kitchen, holding on to the table. How many have I sent up there? I keep a book. I've been going through my book. I've got to the summer before last, and I can't turn the page.",
      [boss("The Old Woman With the Good Knife", P)],
      "I'm coming up after you, with a lamp, and I'm going to take that light down.",
      "I went in when it was over. I looked in the other room, somebody ought to. I've written all their names down that I could find.\n\nI've put a new light up. It's a big one, you'll see it from the valley. I've sent the boy's mother up there, she's a widow, and she makes a good soup. There isn't any door on the other room now. I took it off myself.",
      R),
    Q("rnd_two_things", "You Can Manage Two Things", FUMIKO, "Cape-Watcher's", 24, 25,
      "Mind the edge. There, you can sit on that one, it's dry. You've come down out of the noise. I can always tell, people come round that rock with their shoulders up here. "
      "I look after the cave. There's nothing to do. I sweep it. It's where he stayed, the first one, before there was any road, when he was nineteen and he'd walked out on everybody. He looked out through the hole, and there was the sky, and there was the sea. That's all that's ever been in it. I've had kings in there, so I'm told, and they've all come out looking the same. Go in for a bit. Then come and tell me what you thought, or don't.",
      [steps([(*AT["cave_mouth"], "It's cold, and it's smaller than you'd have thought. Somebody's swept it. There's a round hole in the end wall, and the top half of it's one blue, and the bottom half of it's another, and that's the whole of it. After a while you notice that you've stopped working out what to do next.")], "Look out of the cave on the Cape", R), ask("sky", "finished", "tired")],
      "Take as long as you want. There's nobody behind you.",
      "You were in there for an hour and ten minutes. Everybody thinks that it was about five.\n\nThis is for you. I don't sell anything. It's just that people leave things on the step, and that one's been there since the spring, and I looked at it this morning, and I thought, that's not for me.",
      R),
    Q("rnd_in_the_toe", "In the Toe of a Sandal", RYOSEN, "Letter-Walker's", 24, 25,
      "Where was this? It was in a *sandal*? Let me find my other glasses. It's been walked on, it's as thin as an onion skin. "
      "'To whoever does my last stamp. I'm sorry about the state of the book. It got wet at Thirty-Eight, and a goat had some of it. I wanted to say that I didn't think that I'd get this far. I started because I'd lost my job, and I didn't want to tell my wife. I'm going to tell her when I get home. Would you mind writing something nice on the page? She's going to want to see it.' It's dated the night before. He'd have been standing right here. I know who that is, he does my gutters. He's never said a word. His sandals got up and walked off with it, along with everybody's. Go and get me some peace out there, would you? I'd like to be able to take a man to one side without being trodden on.",
      [kill("Sandals, Worn Through", 6, zone=R)],
      "I'm going to go and make a pot of tea, and I'm going to put three cups out.",
      "He told her. She was on the *bus*. She'd come out to surprise him, she was sitting six feet away from him when it happened. She'd known since the March, his boss had telephoned.\n\nThey've got the tent by the pond. He still gets his book out, of an evening, and he looks at the last page. I've written on it for him. It's got no stamp, I haven't got the right. I just put, 'Well walked.'",
      R),
    Q("rnd_nearly_there", "Nearly There", RYOSEN, "Garden-Sweeper's", 24, 25,
      "Welcome to Eighty-Seven. You're nearly there! I'm so sorry, I say it without thinking. I've said it to eleven hundred people, and they're all in my garden. "
      "I did send them on, to begin with. They'd go out by the back gate, and they'd walk for a day, and they'd come in by the front one, and there'd be Number One again. They'd look at me as if I'd done it. In the end they just sat down. They're tired, and it isn't their legs. They took their sandals off, and they put them in a pile by the wall, and I thought, well, that's sensible. And the pile got up. It's all of that walking, you see, it's got to go somewhere. It goes round and round my wall every night, left, right, left, right, with nobody in it. And it's set off the umbrellas, and they're hopping. None of us can sleep.",
      [kill("Sandals, Worn Through", 8, zone=R), kill("Umbrella Nobody Came Back For", 4, zone=R)],
      "If you find a pair that fits you, I'd leave them. You don't know where they've been.",
      "It's so quiet. I'd forgotten that there were frogs.\n\nI've a question for you, and you'll think that I'm silly. When you came in at the front gate, I said, 'Welcome,' and you stopped, and you looked up over my head. You looked for quite a time. There's nothing up there, it's only cloud.\n\nWhat were you looking at?",
      R, nxt="rnd_the_wrong_way"),
    Q("rnd_the_wrong_way", "The Wrong Way About", RYOSEN, "Backward Walker's", 25, 25,
      "There are *steps*? You can see steps? No, don't laugh at me, I'm an old man, I've got to sit. "
      "I'll tell you something that we don't put in the guidebook. There's a way of doing it backward. You start from the end, and you go round the other way. It's harder, because all the signs are facing away from you. They say that he's always just ahead, the first one. So if you turn round, and walk against everybody else, then sooner or later you'll meet him. And they say that you can only do it if you've already been. Have you been round *before*? You go and stand where the road turns, in three places, with your back to where you're going, and you tell me if you can still see them.",
      [steps([(*AT["turn_cedar"], "You turn round, and you stand with your back to the way that everybody's going. The cedars go up on both sides, and there's the mist, and there's the mountain. There's a step. It's a bit of old gray stone with moss on it, and it's about as high as your knee, and it's hanging in the air."),
              (*AT["turn_bridge"], "There are more of them, from here. They go up out of the trees, one after another, as if somebody'd only just put them down. A walker goes by you on the road and bobs his head to you. He looks at where you're looking. He doesn't see anything, and he goes on."),
              (*AT["turn_red"], "It's all there. It's eighty-eight steps, and there's a gate at the top, and there's a light in it. You've got the oddest feeling that it's been waiting for you to turn round.")], "Turn round and look up at the mountain, from the Cedar Mile, the Vine Bridge and the Red Valley", R)],
      "Don't walk into anybody. They'll all apologize, and it'll take you the whole day.",
      "From all three? And it's eighty-eight of them, and it's got a light in it.\n\nI've been under it for four years. I've been sweeping *leaves*.\n\nNobody else is going to be able to see it, are they? They've none of them been round. They've only nearly been round, eleven hundred times.",
      R, nxt="rnd_eleven_hundred"),
    Q("rnd_eleven_hundred", "Two at a Time", RYOSEN, "Step-Finder's", 25, 25,
      "I've told them. I got up on the bell, and I said it. I said, 'There's a way up. You can't see it, and nor can I. There's somebody here who can.' There wasn't a sound. Then old Mrs. Kondo put her hand up, and she said that she couldn't see anything at all, and that it had never stopped her. "
      "We're going now. There are eleven hundred of us. We're going to go in twos, and hold on to the one in front, and we'll put our feet where you say. But there are others up there on the lower steps, in the mist. They've got no faces. I think they're the ones who tried it by themselves, in the first year, at night. They'll want to come with us, and they don't know how to do it gently. Would you stand at the bottom?",
      [stand("rnd_all_of_them", "Stand at the bottom of the Steps while they all go up")],
      "I've got my good sandals on. I've been saving them.",
      "I'm on the ninth one. I'm on the *ninth one*, and I've got one foot on nothing, and it's as solid as my own floor!\n\nWe've had to stop. It's the gate. It's shut, and there are two of them standing at it, and they're as tall as trees, and they don't know who we are.\n\nWell, that's quite right. That's what they're for. I think that it's got to be you.",
      R, nxt="rnd_ah_and_um"),
    Q("rnd_ah_and_um", "Ah and Um", RYOSEN, "Gate-Opener's", 25, 26,
      "There's one on each side. There's one at every gate on the road, and I've walked past mine every morning for thirty years, and I say good morning to them. The one with his mouth open, he's saying the first sound that there is. The other one's saying the last. It's everything, between the two of them. Nothing gets by. "
      "They were left up there on their own. Nobody's told them good morning for four years. They were made to frighten off whatever's wicked, and I think they've been so frightened themselves that they can't tell any more. You'll have to go through them. I'm sorry for it. They were very fine work. When you've done it, there's a bell, just inside, on the left. You ring it. It's how you say that you've come.",
      [boss("The One Who Says Ah", E88), boss("The One Who Says Um", E88), boss("The Bell Nobody's Rung", E88)],
      "Say good morning to them first. It might not help. I'd like them to have heard it.",
      "I heard it! They all heard it! They'll have heard it at Number One!\n\nMrs. Kondo sat down on the step, and she said, 'That's the one. That's the one that's on the postcard.' She's had that postcard in her bag since she was a girl.\n\nThere's somebody still in there, isn't there? I can hear them. They're knocking on the floor. It's very slow. It's like somebody who's waiting to be asked to come out.",
      R, nxt="rnd_leaning_on_the_wall"),
    Q("rnd_leaning_on_the_wall", "Leaning on the Wall", KONDO, "Staff-Bearer's", 26, 26,
      "It's where you leave your staff. You've leaned on him for seven hundred miles, and you get to the last one, and you don't need him any more. You put him on the wall with the rest of them, and you say thank you, and you walk down the hill with nothing in your hand. I did it when I was twenty. I cried like a baby. "
      "There were four thousand of them in that hall, on the night that it all came apart. They've been on that wall in the dark ever since, and there's been nobody. I don't know if you've ever been left somewhere. You'd start to wonder what you'd done. I think that they've got up. I think he's put himself together out of all of them, and he's standing in the door, and he won't let anybody finish, because he knows what they do when they've finished.",
      [boss("Everybody's Staff", E88)],
      "Take yours in with you. I'd like it if he saw that somebody'd brought one.",
      "He came apart in your arms? They just all lay down?\n\nWe went in after you. Nobody said anything. We picked them up, one at a time, and we leaned them back on the wall, and it took us until it was light. Everybody found their own. There was a man from the bus who found his father's.\n\nAnd I'll tell you what, not one of us could do it. We'd come all of that way to leave them there, and we stood in that hall with our sticks in our hands, and we looked at each other. So there's eleven hundred people going down the hill, and they've every one of them still got hold of him.",
      R, nxt="rnd_say_thank_you"),
    Q("rnd_put_it_down", "Put It Down", URZOK, "Unburdened Grunt's", 25, 26,
      "So it's open. I was at the back. I went up those steps with my eyes shut and the bag on my shoulder, and I got as far as the big room, and I couldn't go in. "
      "There's a thing in there, in the second hall, and it's made of what everybody put down. It's bundles, and trunks, it's seven hundred years' worth. It's as big as a siege tower. It looked at my bag. It held its arms out, like you would for a child. It *wants* it. And I thought, if I give it to that, then it's only going to be one more thing that it's got to carry. That isn't putting it down. That's only giving it to somebody else. You go and put a stop to it. I've got to think about this ladle.",
      [boss("Everything They Were Carrying", E88)],
      "There's a man's name on the handle. I've never told anybody that. His name's Oren.",
      "I went in when it was quiet. It was only luggage. There were people's names on it.\n\nI sat down there. I took it out, and I washed it, and I made soup. There was a pot. There were some old folk from the bus who hadn't had any dinner. I served it to them out of his ladle, and I told them whose it was, and I told them what I did. Nobody said that it was all right.\n\nOne of them held her bowl out again.\n\nI'm going to keep it. I'm going to be in that hut on the pass, with the widow. We'll need a ladle.",
      R),
    Q("rnd_say_thank_you", "Say Thank You at Number One", SHIGERU, "Eighty-Eighth", 25, 26,
      "I heard the bell. I was doing somebody's page, and my hand jumped, and there's a line right across it. She says that she's going to have it framed. "
      "Now give me your book. No, I'm not going to stamp it, I've done yours. I only want to look. There it is, there's the last one, that's the Abbot's writing. He's got it a bit crooked. You think that you've finished, don't you? Everybody thinks so. There's one more thing, and it isn't in the guidebook, and nobody ever tells you. You've gone round, and you've come out where you started, and it's a circle, and it isn't shut. You've got to go to the first ones, and say thank you. You say it to the lantern, and you say it to the wall where you had your lunch, and you say it to the gate. *Then* it's a circle.",
      [steps([(*AT["thanks_lantern"], "It's the big lantern at the end of the Cedar Mile. You didn't look at it, on the way out. There's a frog living in it. You say thank you, and he looks at you, and he gets on with what he was doing."),
              (*AT["thanks_wall"], "There's a rice ball on the wall, and there's a tangerine, and there's a bit of clean cloth. It isn't noon yet. You say it quietly, and behind the wall somebody blows their nose."),
              (*AT["thanks_gate"], "It's the red gate. People are coming in through it, and they're looking up. You put your hand on the post, and it's worn, just there, at about the height of a hand. You say it.\n\nThen somebody says, 'Excuse me,' because you're in the way.")], "Say thank you to the big lantern, the wall and the red gate at Number One", R)],
      "You needn't say it out loud. I say it out loud, because I'm deaf, and I like to be sure.",
      "That's it, then. That's it shut.\n\nI'm going to tell you what I tell all of them. In forty years I've had two thousand people come back in through that gate, and say thank you, and go and sit on that bench. They take their boots off. They look at their feet. They say, 'Well, that's that.' And they sit there for about as long as it takes to eat a tangerine.\n\nThen they say, 'What's the weather doing tomorrow?'\n\nHere's a clean book. I started it for you while you were out there. I've done you the first page.",
      R),
]
