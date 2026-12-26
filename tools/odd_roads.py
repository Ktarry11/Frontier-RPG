"""Odd roads: the places that nobody'd put on a map (the wave, the undelivered post, the Tallows, the Hush, the salt, the shadow, the marsh), for somebody
who's been through before. The eighth batch of the quests that only open with a prestige. Read by tools/build_climb_story.py.

WHAT THEY'RE ABOUT. What happened next. Every one of these places had one large thing wrong with it, and you helped, and you left. It's a few years on.
"""
from tools.first_steps_again import kill, look, say

A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PRE, FILE, HEAD = "or_", "climb_odd_roads", "ODD ROADS"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": lv + 4, "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def fight(fid, label):
    return {"type": "fight", "target": PRE + fid, "count": 1, "label": label}


def fetch(item, count):
    return {"type": "fetch", "target": PRE + item, "count": count}


def boss(name, zone):
    return {"type": "kill_boss", "target": name, "count": 1, "zone": zone}


LETTERS, NPCS = [], []

ITEMS = {
    "wreck_nail": ("Copper Nail", "It's bent, and it's green, and it's good for another hundred years.", ["Hush-Boy Diver", "Jelly Going Nowhere"]),
    "late_card": ("Birthday Card, Late", "'Now you are six.' She'll be nineteen.", ["Loose Leaf", "Postman's Dog"]),
    "soot_story": ("Bit of Soot With Something to Say", "It's trying to spell a name on the inside of your hand.", ["Soot Curl", "Runoff"]),
    "dropped_fare": ("Four Coppers in a Twist of Paper", "It says 'for the ferry' on it.", ["Bedwater Snapper", "Mud-Lark Leech"]),
    "photo_plate": ("Glass Plate, Scratched", "There's somebody on it, waving. You can't make out who.", ["Reflection, Loose", "Salt-Cutter"]),
    "good_wool": ("Wool Off a Strayed Ram", "It's got burrs in it, and a bell, and half a sandwich.", ["Strayed Ram", "Pale Mole"]),
    "napkin": ("Stolen Napkin", "It's embroidered, 'A PRESENT FROM TOLLA'.", ["Bluefen Fisher", "Bluefen Tide-Talker"]),
    "star_case": ("Empty Star Case", "The lock's been broken from the inside.", ["Star-Taker", "Bailiff of the Count"]),
    "whisker": ("Baby Feather", "It's as long as you are, and it's extremely soft.", ["Nest-Robber", "Cat That Got In"]),
    "kettle_lid": ("Kettle Lid", "It fits nothing that you've ever owned.", ["Blackwood Warrior", "Reef Crawler"]),
}

QUESTS = [
    # ------------------------------------------------------------------------------------------------ low down
    q("fares_please", "Fares, Please", "ub_captain", "underbed", 10, 1,
      "It's forty-three now! That's what I've got in the book now, all forty-three, with a tick against each. I've had the hull patched, and I've had her turned the right way up. She'll be the first ferry on this river since we were under it.\n\nHere's the thing. They've all lost their fares. They'd got it in their hands, four coppers, in a twist of paper, and then the world went upside down. I said that it didn't matter. They said that it did. Dunstan Pike says that he's not going to have come all this way and then not have *paid*. "
      "It'll have gone to the bottom. That's us, we're the bottom. The snappers eat anything that shines.",
      [fetch("dropped_fare", 7), kill("Reed Lurker", 5, "underbed")],
      "I'll take buttons, if it comes to it. I want to see their faces when I clip the tickets.",
      "That's forty-three fares, so hold on to the rail, will you? I'm going to cast off.\n\nWe went over, and we tied up on the other side, and nobody got off. They all just sat there. Then Dunstan Pike stood up, and he said, 'Well, that was very nice.' He's bought a return.", "man_in_front"),
    q("man_in_front", "The Man in Front", "qk_widow", "quiet_kingdom", 13, 1,
      "I was to have married him on the Saturday. You'll know how it came out, you were there, you saw who was standing in that queue all along with everybody else, letting people go in front. I'd stood eleven places behind the back of his head for ninety years.\n\nWe've had a talk. It took about a week. We've decided that we'll do it. Neither of us is getting any younger, or any older. I've still got the dress, and I've had it let out where the ribs go. "
      "There's only one difficulty. There are people who do very well out of a wake that doesn't end. There's a tout selling black gloves by the gross, and there's somebody on the gate who won't let the flowers in. I'd like to be married without a fuss.",
      [kill("Queue Jumper", 6, "quiet_kingdom"), kill("Funeral Tout", 6, "quiet_kingdom")],
      "You'll want something that isn't black. Everybody's got to go and find something that isn't black.",
      "He said, 'After you.' And I said, 'No, after you.' And the Queue-Warden shouted out that if one of us didn't get a move on, then he'd marry the pair of us to the door.\n\nHere's a slice. It's from Jem Ruddock. It's the first cake that he's ever made with icing, and he cried on it, so mind the salty bit.", None, POOL="queue"),
    q("now_you_are_six", "Now You Are Six", "un_mistress", "undelivered", 25, 1,
      "The doors are open. We've had four hundred thousand letters through, and we've done it by hand, and we're down to the last eleven sacks. I ought to be happy.\n\nIt's the birthday cards. I'd been putting them to one side. There's nine hundred of them. 'Now you are six.' She'll be nineteen! You can't put that through a girl's door. I said to them all, 'We'll leave those,' and little Kit Swift, who's never been any trouble, put his bag down, and he said, 'I'd want mine.' "
      "So we're sending the lot. We've written on the back of every one, 'Sorry, this is ours, not theirs.' There's a few dozen blew off into the lanes while we were arguing, and that's where you come in.",
      [fetch("late_card", 7), kill("Stamp-Moth", 5, "undelivered")],
      "If there's a coin in it, it's been counted. I'm only saying.",
      "That's all of the birthdays. Kit's gone out with the first bag. He's going down the lane *whistling*.\n\nThe girl wrote back. She said that her dad had always sworn that he'd sent one, and she'd told him that he was a liar, when she was seven, and she's just been round there. She was still in her slippers.", None, POOL="post"),
    q("nobodys_dogs", "The Dog and the Postman", "un_gate_e", "undelivered", 26, 2,
      "You got the Postmaster out of his chair, and you got the doors open, and I've been on the round ever since, and it's grand. I've done eleven miles before breakfast, and I'm as brown as a boot.\n\nIt's the dogs. They've been waiting for years. They'd got nobody to bark at. You could see it in them, they'd gone all flat. And now there's forty of us going up and down, and they can't *believe* it. It's the best thing that's ever happened to them. They've eaten four pairs of trousers since Monday. "
      "I don't blame them, and I don't want any of them hurt that can be helped. But there's a pack out by the inkwells that's gone past barking, and there's the one that's had nine of us. He wants to be told.",
      [kill("Postman's Dog", 7, "undelivered"), boss("Rex, Who's Had Nine Postmen", "undelivered")],
      "Take a sausage. It won't help, but it's kind.",
      "You can hear the difference. That's a proper bark, that. That's 'I know who you are, and I'm going to tell everybody.'\n\nI had one follow me the whole way round this morning. He carried a parcel. He got to the end, and he gave it to the wrong house, and he looked so pleased that I've left it."),
    # ------------------------------------------------------------------------------------------------ the shadow and the herd
    q("careful_how_i_sit", "The Biggest Shadow in the World", "lsh_noon", "long_shadow", 26, 1,
      "I'm four feet and a bit, and I've got the biggest shadow in the world. I told you that I'd have to be careful how I sat down. I sat down in March, and it was night in Ratchet for about a minute.\n\nIt's been very good for me. We go out in the mornings together, and it looks after its cows. But there's a thing that's upset it. There are people cutting bits off! They come along the edge with shears, and they roll it up, and they sell it for blinds. It doesn't hurt it. It just doesn't know why anybody'd do that. It keeps on pulling itself in, and tucking its corners under, so now half the town's in the sun. "
      "I'd have a word with them, but I come up to their belts, and when I shout at people it all goes dark, and they scream.",
      [kill("Shade-Cutter", 8, "long_shadow"), kill("Sunstruck Hyena", 5, "long_shadow")],
      "It'll come along behind you. You needn't look round, it's shy.",
      "There, look at it stretch! That's right out over the fourth button. They'll be able to have their hammocks back.\n\nIt wanted me to give you something. We've not worked out the talking yet, but it holds its hand over a thing until I notice. It's been holding it over this for two days.", "two_hundred_and_twelve"),
    q("two_hundred_and_twelve", "Two Hundred and Twelve", "lsh_nodin", "old_herd", 28, 1,
      "There's two hundred and eleven of them. I've counted them every night of my life, and so did my father, and it's always been two hundred and eleven. It isn't a number that changes. They're all *dead*.\n\nIt was two hundred and twelve last night.\n\nI did it again. I did it four times, with the lamp right down on the grass. There's a calf. It's about so high, it's only there from the knees up, and it keeps falling over. I don't know how that can happen. I've been sat here all day with my hat in my hands. "
      "I do know that everything out here which likes the taste of a shadow's going to have heard about it. The harpies have been going round and round since sundown. The big ones are standing in a ring with their horns out, and they can't bite anything.",
      [kill("Horn-Ridge Harpy", 8, "old_herd"), kill("Herd-Thief Outrider", 5, "old_herd")],
      "It's behind the third big one on the left. Don't let on that you've seen it, the mother's nervous.",
      "It's walking about. It's got all four of its feet on now. It's been running at that bull, the wild one, and he keeps on pretending to be knocked down.\n\nI've had to cut a new notch. There wasn't any room on the stick, so I've put it on the end, round the corner. My father would've said that that's where the good things go.", None, POOL="herd"),
    # ------------------------------------------------------------------------------------------------ the salt, the wave, the marsh
    q("wave_back", "Somebody, Waving", "oll_photo", "salt_mirror", 34, 1,
      "I've got four thousand plates now. I take one of anybody who asks me, and I've never charged for it. They're all in the cold room, in rows, and I had a woman come in last month who'd walked from the Barrens, because she'd heard that I had her brother. And I did! He was wearing a silly hat. She stayed for three hours.\n\nThe Loose Ones got in on Sunday. They don't mean anything, they're only reflections that've come unstuck. They saw all those faces, and I suppose that they thought it was a sort of a party. They took about two dozen, and they've been going round out there wearing them. "
      "They're the ones that I hadn't put a name on yet. I don't know who they are. That's why I want them.",
      [fetch("photo_plate", 8), kill("Salt Crust, Walking", 5, "salt_mirror")],
      "Hold them by the edges, please. If they wave at you, it's all right to wave back.",
      "That's twenty-three, and there's one that isn't mine at all. I never took this. That one's *me*. I'm out on the salt with the tripod, from behind.\n\nSo somebody out there's got a camera, then. It's really very good. They've waited for the light.", None, POOL="salt"),
    q("float_her", "I Could Float Every One of Them", "wav_carpenter", "standing_sea", 36, 1,
      "There's forty ships in here. I always said that I could float the lot of them, if somebody'd only give me something to float them on. I said it to everybody. It was my joke.\n\nIt's not a joke now. The thing's moved. You'll have felt it, as you came in, there's a bit of a lean on the floor. That wave's thinking about it. It might be this year, and it might be a hundred, but it's going to come down one day, nice and slow, and there's going to be sea here, and I've got forty ships with holes in them, and there's a family living in every one. "
      "I've done nine. It's nails that I'm short of. It wants to be copper, or it'll go off like a biscuit. Those Hush Boys have got sacks of it that they've pulled out of our own hulls.",
      [fetch("wreck_nail", 8), kill("Shark, Turning Left", 5, "standing_sea")],
      "I'll straighten them. I've got a rock, and I've got a lot of evenings.",
      "That's Britta's done, and that's number ten. I gave her a knock, and she sounded like a drum.\n\nI've told them all to keep a bag packed. And Kaleo's been round. He's asked if I could do him a board. I said, 'It's eleven hundred feet high, son.' He said, 'I know.' I've never seen anybody so happy.", None, POOL="wave"),
    q("after_you", "Forty Napkins", "dwm_nurse", "brackenwall_village", 37, 1,
      "It's forty napkins, every day, and Tolla does them, and she hangs them on the line. She's put a flower on the corner of every one. It takes her all winter.\n\nLast night there were none on the line! Forty ogres came down to supper, and there were no napkins, and everybody looked at everybody else. Nobody knew what to do. Then Thunk looked at his sleeve, and it all went *very* quiet. Chief Morok stood up. He said, 'We'll wait.' They sat there with their soup in front of them, until it was cold, and nobody ate one bit, and Tolla cried. "
      "It's the murlocs. They've got them on their heads. They think that they're hats. Tolla would like them back, please, and thank you.",
      [fetch("napkin", 8), kill("Causeway Crocolisk", 5, "drowned_road")],
      "Tolla's made you a sandwich. She cut the crusts off, and then she ate the crusts.",
      "They're all here, and they only smell a small bit of fish.\n\nTolla's got one over. One of the murlocs brought it back himself. He'd folded it. He stood there by the gate, and Hum said, 'How do you do?' and he said, 'Mrgl.' He's coming on Sunday. We've put him next to the Professor.", "third_line"),
    q("third_line", "It's About the Step", "dwm_poet", "brackenwall_village", 38, 3,
      "Gurda's poem goes, 'Wet, and ours, and mind the step.' It's all finished. Everybody's got it by heart. They say it when they come in, and they say it to the babies.\n\nNow somebody's come from *Orgrimmar*. He's got a hat, and he's got a book, and he says that it's got to be longer, or it isn't a poem. He says that it ought to have a battle in it, and it should rhyme. Gurda told him that she'd think about it. She went outside, and she thought about it, and she sat on the step. "
      "You've gone round and come back, so you'll know. When a thing's finished, do you put any more on it?",
      [say("no_more", "new_one", "hat")],
      "Gurda isn't upset. She's only got something in both of her eyes.",
      "Gurda's told him. She said, 'Mind the step.' He said, 'I beg your pardon?' and then he fell over it.\n\nIt's the best that anybody's ever read it."),
    # ------------------------------------------------------------------------------------------------ the Tallows and the Hush
    q("names_in_the_soot", "Whose Was It?", "tal_school", "tallows", 38, 1,
      "I've got twenty-six in the class now, and we do names on a Thursday. They won't let me stop. It started with the Cold Stubs, you'll remember, there was one with no name on it, and she put her own, so that they could share.\n\nWell, they've all wanted one. They've each picked a stub that hasn't got a name, and they've been trying to find out. They've asked their grandmothers. They've been through the parish wax. And then Pip said, 'Why don't we ask the soot?' It's people's candles that didn't get to finish. It *knows*, it's only that it can't spell. "
      "I've got a blackboard, and I've got a box of chalk, and I've got twenty-six little kobolds who can spell very nicely. I just need some soot that'll sit still.",
      [fetch("soot_story", 7), kill("Crusted Digger", 5, "tallows")],
      "Tell it that it's not in trouble. That's what I always start with.",
      "We've done nineteen of them. It curled up on the board, and it went round and round, and Pip held its, well, she held the end of it, and she said, 'Is it an M? Do an M.'\n\nThat one's called Marn. He was a baker, and he was forty, and he liked whistling. She's written it on the shelf. She's put, 'Shares with Pip.'", None, POOL="tallow"),
    q("red_hair", "What Goes With Red", "hsh_hide", "white_fold", 41, 1,
      "They've found out that Alasdair's hair's red. I expect that you heard about it. He's gone about for a fortnight with a bag on his head, and now he can't stop looking in the pond.\n\nI weave them, you know. I do everybody, by thumb, when they've gone, or when they're about to. I've got four hundred on the walls. I thought that I'd got them right! I'd got every line. And I went round them with a lamp last week, and they're all *grey*. I'd used what came off the sheep. I never thought. I'd nobody to tell me. "
      "Yusuf's going to help me with the dyes. I'll need to do my sister first, she's only down as far as the elbows. She's holding on for it. She wants to be yellow. She doesn't know what it is, she only likes the way that he says it.",
      [fetch("good_wool", 8), kill("Listening Hound", 5, "white_fold")],
      "Get me the soft stuff, from under the chin. It takes the color better, or so I'm told.",
      "That's her, then, to the ends of her fingers. She had the lamp on it, and she looked at it for a long time, and she said, 'Is that what I was like?' I said, 'You are, you daft thing, look at you.'\n\nShe's got up. She's having soup! She says that she'd like to see what it goes with.", None, POOL="fold"),
    q("the_boat_back", "Nobody Came Back for the Boat", "lsk_nan", "low_hoist", 44, 1,
      "That one's my husband. You can say what you like. He went over the side on the ferry, and there was a new one the next night, low down, by the Heron's foot.\n\nI know what they are, now. I'm not a fool. They've let them all out, and I sat on the jetty, and I watched them go back up. There were people cheering. And the one by the Heron's foot didn't go up with the rest. It went *along*. It went right along the edge of the water, very slowly, as if it was looking for something, and it stopped over the old landing, and it's been there ever since. "
      "He'll have gone back for the boat. He never could leave a boat untied. There are clingers all over that landing, and there are roof-droppers. I'm eighty-one years old. I've got a rope, and I know how to tie it.",
      [kill("Blackwater Clinger", 7, "low_sky"), kill("Roof-Dropper", 6, "low_sky")],
      "I'm not going to say anything soft. I'm going to tell him that he's late.",
      "I tied her up. I did the knot that he showed me. I looked round, and it'd come right down, it was just over my shoulder, as close as you are. It was quite warm. It smelled of eel.\n\nThen up he went. He's by the Heron's foot, look, back where he should be. I've told him that I'll be along, and that he's not to wait up.", None, POOL="star"),
    q("broken_from_inside", "The Lock's on the Outside", "lsk_count", "low_hoist", 45, 2,
      "I resigned, you know. I counted for nineteen years, and I handed my notice in, and I told everybody that I'd stopped. I've not stopped. I do it in my head. You can't help it, you look up, and there it is, it's nineteen thousand and four.\n\nIt was nineteen thousand and four last night, and it's nineteen thousand and three now, and I've been over it, and it's him. It's the one who used to be the Royal Astronomer. He's got himself a case, and he's *in* it. He climbed in, and he shut the lid. He thinks that he ought to be locked up. "
      "The Bailiffs have still got all the cases, out on the dry lake, and they won't say which he's in. They're waiting to be told what to do. They're very lost. But they hit people. I want those cases, every one, till we've found him.",
      [fetch("star_case", 7), kill("Bailiff of the Count", 6, "dark_quarter")],
      "I'll bring the pin. She let me keep it. I was good.",
      "He was in the fifth one. He'd got his knees up under his chin. He said, 'You'll have to put me down as missing, Slate.' I said, 'I've got you down as one, sir. I've got you down as one, and I'd like you where I can see you.'\n\nHe's having his supper. It's eel again. He's asked if he can help with the owls."),
    # ------------------------------------------------------------------------------------------------ up a tree, down a crater
    q("first_flap", "It Doesn't Mean To", "oc_feeder", "open_cage", 15, 1,
      "It's been a baby for eleven years. I had two good coats when I started. I love it, I do, I'd do anything for it, but I looked at it this morning, and it's got *feathers*. They're real ones, on the ends.\n\nIt stood up on the edge of the nest, and it put its wings out, and it looked at me. I said, 'Not yet!' I was ever so sharp with it. It went and sat down in the corner with its face to the wall. I've been in bits. She left it with us, and I always thought, well, I'll know when it's time, and I don't. I only know that I'm not ready. "
      "There are cats about, and there are nest-robbers after the down. I can't let it so much as try until they've gone. That's the reason. That's one of the reasons.",
      [fetch("whisker", 6), kill("Sparrow the Size of a Pony", 5, "open_cage")],
      "Bring me any of the down that they've got off it. I'm keeping it in a box, and I'm not discussing it.",
      "It went from the Feather to the Perch. It's a hundred and seventy yards. It flapped the once, and it *screamed* the whole way, and it hit the bell.\n\nIt came straight back and got under my arm. It's got one wing up on the chimney, it doesn't fit under there at all. I said, 'Well, that's one, then.' We're going to do another one tomorrow.", None, POOL="cage"),
    q("kettles", "Four Thousand Years of Glaives", "dsh_smith", "auberdine", 14, 1,
      "I made glaives for four thousand years, and then a man asked me if I could mend a kettle. I've mended every kettle on this coast. I've been happier than I've ever been, and I'd like you not to tell my sister.\n\nI've been given a commission. It's from the furbolgs, the ones that you made friends with. Moss-Ear walked all the way down here in the fog and stood in my doorway until I noticed him. They'd like to have tea. They've heard that it's what you do when you're tired, instead of hitting things. They've got no kettles, and the sick ones have, they've been wearing the lids. "
      "I could make new ones. But I've had the kettles of this coast through my hands for three years, and I know every one. I'd like my lids back.",
      [fetch("kettle_lid", 6), kill("Blackwood Shaman", 5, "darkshore_south")],
      "If you should find one with a small bird on the handle, that one's mine.",
      "I took them up there myself. They'd laid a cloth on the ground. There were thirty of them, in a circle, being very careful with their claws.\n\nNobody spoke for a while. Then a very old one put his cup down, and he said, 'Oh.' That was all. He said it as if somebody had just taken a stone out of his foot.", "silverwake_supper"),
    q("silverwake_supper", "Sixty-One Bowls", "dsh_nan", "auberdine", 15, 1,
      "Sit yourself down there, duckie. No, not that one, that one's laid. I've been laying sixty-one extra since the Silverwake went. It's not that I'm expecting anybody. It's that if you were out there in that fog, and you'd been out there for years, and you came up that pier, and there wasn't a bowl for you, well. You'd turn round, wouldn't you?\n\nShaldra thinks that I'm cracked. But she sits with me while I do it. She does the spoons.\n\nI'm short of fish. You can't get the boats out, for the fishers at Cliffspring. They've had the nets, and there are crawlers all along the shingle with their claws going. I'm not having a one of those bowls go out with nothing in it.",
      [kill("Cliffspring Fisher", 7, "darkshore_north"), kill("Shingle Crawler", 6, "darkshore_north")],
      "If you're passing the pier, then have a look down the end of it for me. I always do.",
      "That's the pot filled. You're a good soul. Have you got a sister? You've the look of somebody with a sister.\n\nI'd got them all set out, last night, and the horn went, and I turned round to put the lid on. When I looked back, somebody'd had the bread out of one. It was only the one. It'll be the cat. I haven't told Shaldra. I've washed that bowl by itself.", None, POOL="fog"),
    q("last_wish", "Before I Put the Lid On", "wsh_nurse", "falling_star", 23, 5,
      "There, now, you've got a wish on you. I can always see them, they sit just here, behind the ear, like a pencil. It's a bit battered, isn't it? I should think that it's been round with you a good few times.\n\nThey come to me when nobody's heard them. I tuck them in, and I tell them that they were a very good wish. But there's a thing that I don't often say, and it's that some of them don't get lost. Some of them, it's that the person got to where they were going, and then they went on wishing for it, out of habit. The poor thing doesn't know where to put itself. "
      "I wonder if you'd let me have a look at yours. You needn't tell me what it is. You could only tell me if you still want it.",
      [say("still_do", "had_it", "dont_know")],
      "It's all right. Nobody ever knows straight off, and there's cocoa.",
      "There, that's better. It was only a bit cold.\n\nI've given it a wash, and I've turned its collar, and I'm going to give it you back. You ought to have something to go on with. And here's one that somebody left behind. It hasn't got a name on it. I think that it might've been meant for whoever came in next.", None, POOL="wish"),
]

SPOTS = {}

TOPICS = {
    "or_third_line": {
        "no_more": ("No, you leave it alone, and you go and have your dinner.", "Gurda thinks about it, and she nods, and it takes a long time, because she's got a big head. \"Gurda *was* hungry,\" she says."),
        "new_one": ("You leave that one, and you start another.", "Gurda looks at you as if you'd told her that there was a second moon. \"Another,\" says the poetess. She looks at the marsh for a while. \"What if it began with 'Dry'?\""),
        "hat": ("I'd ask him if he's ever written one.", "Gurda gets up. She goes over to the door, and she puts her head in, and you hear her ask. There's a very long silence. When she comes back out, she's patting somebody's hat. \"He's going to try,\" she says. \"He's got as far as 'The'.\""),
    },
    "or_last_wish": {
        "still_do": ("I still want it.", "Nurse Balm puts her hand behind your ear, and there's a small warm weight there that you'd never noticed, and it sits up. \"Then you'd better say good night to it now and then,\" she tells you. \"They do like to be told.\""),
        "had_it": ("I got it. A long time ago.", "She's quiet, and she holds something in her cupped hands that you can't quite see. \"Did you hear that?\" she says to it. \"You came true. You came *true*, you clever thing.\" The light in the ward goes up, just a little."),
        "dont_know": ("I don't know any more.", "\"Well, that's honest,\" says Harriet Balm. \"I'll tell you a secret. It doesn't know either. It only likes the company.\" She fluffs up a very small pillow. \"You go on carrying it for a bit, and see who gets tired.\""),
    },
}

FIGHTS = {}
BOSSES = {}
TUNE, BOSS_TUNE = {}, {}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "queue": (16, [("Something That Isn't Black", "back", "of the Prophet", _a("cloth"), H), ("After-You Gloves", "hands", "of the Tiger", _a("leather"), A), ("Ninety-Year Engagement Ring", "ring", "of the Champion", None, S)]),
    "cage": (18, [("Box of Baby Down", "off_hand", "of the Prophet", None, H), ("Third Good Coat", "chest", "of the Tiger", _a("leather"), A), ("Rung-by-Accident Bell", "neck", "of the Champion", None, S)]),
    "fog": (18, [("Lid With a Small Bird", "off_hand", "of the Sorcerer", None, I), ("Kettle-Mender's Mallet", "main_hand", "of the Champion", _w("mace_1h"), S), ("Bread From the Sixty-First Bowl", "neck", "of the Prophet", None, H)]),
    "wish": (26, [("Wish Left Behind", "ring", "of the Prophet", None, H), ("Collar, Turned", "neck", "of the Tiger", None, A), ("Cocoa-Warmed Wand", "ranged", "of the Sorcerer", _w("wand"), I)]),
    "post": (28, [("Kit's Whistle", "neck", "of the Tiger", None, A), ("Slippers Worn Outdoors", "feet", "of the Prophet", _a("cloth"), H), ("Late-Post Satchel Strap", "waist", "of the Champion", _a("mail"), S)]),
    "herd": (31, [("Notch Round the Corner", "two_hand", "of the Prophet", _w("staff"), H), ("Calf-Knocked Breastplate", "chest", "of the Champion", _a("mail"), S), ("Corner of the Big Shade", "back", "of the Tiger", _a("cloth"), A)]),
    "salt": (37, [("Somebody Else's Photograph", "off_hand", "of the Sorcerer", None, I), ("Cold-Room Gloves", "hands", "of the Prophet", _a("cloth"), H), ("Tripod Leg", "main_hand", "of the Champion", _w("mace_1h"), S)]),
    "wave": (39, [("Rock for Straightening Nails", "main_hand", "of the Champion", _w("mace_1h"), S), ("Bag Kept Packed", "back", "of the Tiger", _a("cloth"), A), ("Tenth Hull's Nameplate", "neck", "of the Sorcerer", None, I)]),
    "tallow": (41, [("Shares With Pip", "off_hand", "of the Prophet", None, H), ("Marn's Rolling Pin", "main_hand", "of the Champion", _w("mace_1h"), S), ("Chalk-Dust Robe", "chest", "of the Sorcerer", _a("cloth"), I)]),
    "fold": (44, [("Una's First Yellow", "back", "of the Prophet", _a("cloth"), H), ("Bag Off Alasdair's Head", "head", "of the Tiger", _a("leather"), A), ("Thumb-Woven Belt", "waist", "of the Champion", _a("mail"), S)]),
    "star": (47, [("The Knot That He Showed Her", "waist", "of the Tiger", _a("leather"), A), ("Eel-Smelling Star", "ring", "of the Prophet", None, H), ("Landing Hook", "two_hand", "of the Champion", _w("polearm"), S)]),
}
