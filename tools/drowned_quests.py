"""The Drowned Cathedral's quests, talks and scripted fights (docs/drowned_cathedral_brief.md). Read by tools/drowned_data.py. About half of them have something to kill or gather in them.

HOW IT GOES. You learn how to walk on a roof, and then you find out who's underneath it. The bucket comes up at six, and you help to answer it. The prayers have changed: it's stone now, and rope, and lime. The Bishop's building a stair to
heaven out of people's houses. You go down to Evensong and you stop it, and then the town's got to write a letter, and it's the first true one that it's ever sent.
"""
from tools import handbuilt_home_drowned as TW
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss

R, V, A, F = "drowned_cathedral", "evensong", "attic", "font"
(BERNADETTE, TOBIAS, INGRID, PROVOST, AGATHA, ZEKORO, DROGATH, OCTAVIA, KANOA, LUCA, MIRIAM) = ("dnc_innkeeper", "dnc_shop", "dnc_smith", "dnc_mayor", "dnc_bucket", "dnc_troll", "dnc_orc", "dnc_undead", "dnc_tauren", "dnc_baker", "dnc_tiler")
HOB, REN, ABBOT, PEARL, CANON = "dnc_chimneys", "dnc_copper", "dnc_monks", "dnc_gutters", "dnc_nave"
AT = TW.SPOTS

STARTER_DROPS = {"Climber From Below": [("dncq_ticket", "Letter for the Ground", "It's addressed in a round, careful hand, to a ship's captain at Ratchet.", 0.12)]}
STARTER_IDS = {"dncq_ticket": "dnc_captain_at_ratchet"}
FETCH_DROPS = {
    "Stone-Thief in a Wet Coat": [("dncq_lime", "Bag of Quicklime", "It's stamped with a mitre, and it's dry in the middle.")],
    "Crow That Reads Over Your Shoulder": [("dncq_prayer", "Stolen Prayer", "It's been folded eight times, and there's a beak-mark in the corner.")],
    "Eel Up the Downpipe": [("dncq_eel", "Yard of Eel", "It's still arguing.")],
    "Copper Dome, Walking": [("dncq_copper", "Green Copper Sheet", "It's got rivet holes down the one side, and somebody's initials.")],
}
CALLED = {"Gutter Rat, Bigger Than You'd Think": "rats", "Gull Off the Weathervane": "gulls", "Crow That Reads Over Your Shoulder": "crows", "Slate That Slid": "slates", "Gargoyle Come Loose": "gargoyle", "Eel Up the Downpipe": "eel", "Lamplighter, Still on His Rounds": "lamplighter", "Copper Dome, Walking": "domes",
          "Climber From Below": "climb", "Stone-Thief in a Wet Coat": "wet coat", "Jelly Like a Street Lamp": "jelly", "Pike in the Shallow End": "pike", "The Cock Off the Steeple": "steeple", "The Heron on the High Gutter": "heron", "Eight Arms and an Umbrella": "umbrella",
          "The Ringer Who Can't Let Go": "ringer", "The Choir, All Breathing In": "choir", "The Organ With the River in It": "organ", "The Sexton Who Dug Up": "sexton", "The Bishop Who's Building a Stair": "Bishop", "Somebody's Best Hat": "hat", "Dressmaker's Dummy": "dummy", "The Pike Who's Had Every Wish": "pike", "Font Eel": "eel"}

FIGHTS = {
    "dnc_top_of_the_ladder": dict(zone="The Drowned Cathedral", at=AT["leads"], radius=6, level=59, waves=[["Climber From Below", "Climber From Below"], ["Stone-Thief in a Wet Coat", "Climber From Below", "Climber From Below"], ["Stone-Thief in a Wet Coat", "Climber From Below", "Stone-Thief in a Wet Coat", "Climber From Below"]], where="the Bishop's Leads",
                                  intro="There's a hand on the gutter. It's wet, and it's got a wedding ring on it. A man comes up over the edge, in his good coat, and he stands on the lead with the water running out of his sleeves, and he looks at the sky. \"Oh,\" he says. \"It's all so *big*.\" There are more of them behind him, and they've got crowbars, and they've been told that there's stone up here.",
                                  between=["Canon Marsh is talking to them. He's got his hands held out, and he's saying it in the old way, the way that they'd know. One of them's sat down. She's taken her shoes off, to let them dry. The others go round her.", "\"Is my mother here?\" somebody asks you. He's about sixty. \"She said that she'd wait by the gate.\""],
                                  won="They go back down. The Canon tells them that it isn't time, and they nod, as if they'd thought as much. The man with the ring's the last. He looks round at all of it once more, the clouds, and the birds, and Drogath's roof.\n\n\"It wants a bit of flashing round that chimney,\" he says, and he goes back down the ladder."),
    "dnc_six_o_clock": dict(zone="The Drowned Cathedral", at=AT["bucket"], radius=5, level=59, waves=[["Crow That Reads Over Your Shoulder", "Crow That Reads Over Your Shoulder"], ["Gargoyle Come Loose", "Crow That Reads Over Your Shoulder", "Gargoyle Come Loose"], ["Pike in the Shallow End", "Crow That Reads Over Your Shoulder", "Gargoyle Come Loose", "Jelly Like a Street Lamp"]], where="the bucket at Eaves",
                            intro="It's half past five. The rope's gone down with the letter on it, and everybody in the town's here, and nobody's sitting. Agatha's got her hand on the winch. The water's as flat as a slate. And then there's a crow on the rail, and it's got its head on one side, and there's another one. They've never had a letter as good as that one.",
                            between=["The rope twitches. \"That's them,\" says Agatha. \"That's them opening it.\" All over the city, one after another, the lights are going out. Then they come back on.", "Nobody's said anything for ten minutes. You can see them, a long way down. They've come out into the street. There are hundreds of them, and they're all standing in the road with their hats in their hands, and they're looking up."],
                            won="It's six o'clock. The bell rings, underneath, and the rope goes tight.\n\nAgatha winds it up. It takes her four goes to get her fingers to work. There's one letter in it, and it isn't folded very small. It isn't folded at all. She reads it, and she hands it to the Provost, and she goes and stands by the rail with her back to everybody."),
}

TOPICS = {
    "dnc_number_nine": {
        "noticed": ("\"What did you notice?\"", "It was my hand. I'd put the forks out, and one had floated off. I'd put it back, and it floated off again, and I thought, 'I must do something about that.' I'd been thinking it for a hundred and ninety years, I suppose, every night at ten to seven.\n\nAnd I looked at my hand, and I thought, 'Octavia. You're holding that fork *down*.'"),
        "edwin": ("\"Who's still there?\"", "Edwin. He's got his back to us. That's his bald patch.\n\nI told him. Of course I told him. I said, 'Edwin, look at the forks.' He said, 'Is it pie?'\n\nHe isn't stupid. He was a very clever man, he was in insurance. It's that he was happy. It's extraordinarily hard to get somebody to notice a thing when they're happy."),
        "back": ("\"Do you want to go back?\"", "I've been down. I've stood in the doorway. There's my chair, and it's pulled out.\n\nI can't sit in it. I know, now. I'd be sitting there, and I'd be holding the forks down, and I'd be *pretending*, and he'd know it in a minute, he could always tell.\n\nI wave at ten to seven. He never looks up. I'm not cross. He never looked up when I was in the room."),
    },
    "dnc_what_to_say": {
        "truth": ("\"Tell them what happened.\"", "Just like that? 'Dear all, there was a flood.'\n\nMy grandmother tried it. Did you know? She wrote it out, and she'd got it in the bucket. And there was one come up that same evening, from a little boy, and he wanted to know if his dog could have wings.\n\nShe took it back out. We've got it framed. We've every one of us looked at it, and thought, 'Well, not *today*.'"),
        "kind": ("\"Tell them that they've been good neighbors.\"", "Yes. Oh, that's good. That's how to start.\n\n'We're not angels. We're only upstairs. We're a baker, and a thatcher, and a woman who fixes the lead. We've had your letters for two hundred years, and we've kept every one.'\n\nI'd have to stop there for a bit. I'd have to go and walk about."),
        "ask": ("\"Ask them what they'd like.\"", "What *they'd* like?\n\nDo you know, in two hundred years, I don't believe that anybody's ever thought of that. We've sat up here every night and argued about what was best for them. We've had fist fights about it.\n\n'Is there anything that you'd like to know?' That's the last line, isn't it? And then we'll have to have the kettle on, and be ready to answer."),
    },
}

QUESTS = [
    Q("dnc_felt_slippers", "Mind Your Boots", PROVOST, "Provost's", 56, 58,
      "A very good evening to you. It's always evening, here, we keep their hours. You've come in heavy boots, I see. No, no, nobody ever knows. It's only that there's a family of five underneath you, and they've just this minute put the baby down. "
      "I'll be brief, then. We live on the roofs, and they live in the houses, and there's sixty feet of water in between, and neither of us makes a fuss. But it's got noisy up here. There are rats in the gutters as big as terriers, they gallop, there's no other word for it. And the gulls have taken to dropping things on the slates to crack them. I had a letter up on Tuesday. It said, 'We were sorry to hear that there's a war in Heaven.' I'd like to be able to tell them that it's over.",
      [kill("Gutter Rat, Bigger Than You'd Think", 8, zone=R), kill("Gull Off the Weathervane", 4, zone=R)],
      "Tobias does a felt slipper. I'd take it as a kindness.",
      "Listen to that. You can hear the clock in number fourteen.\n\nThere's been an answer already. It says, 'We're so glad that you've won.' There's a drawing with it. It's you, I think. You've got wings, and you're hitting a rat with a shovel.",
      R, nxt="dnc_the_bucket"),
    Q("dnc_the_bucket", "The Bucket Comes Up at Six", AGATHA, "Answerer's", 56, 58,
      "You'll be the one with the shovel. Come and sit here, by the winch, and keep your voice down, this is the best bit. There, that's them ringing the little bell. "
      "There's nine tonight. Now, that's a loaf, that's easy, that's the Millers. This one wants to know if his leg'll get better. This one's from a little girl, and she'd like it to be her birthday again. I do what I can. You can't do legs. But I've got a candle here, and I've got a clean blanket, and there's a honey cake from the brothers with an 'E' on it. They've each got to go down their own chimney, or there's talk. I've done my knees in on that ladder. Would you take them round? You put it on the hook, and you let it down slowly, and you knock three times.",
      [steps([(*AT["house_a"], "You let the candle down. You can feel it go, all the way, and then it stops. You knock three times. There's a long wait, and somebody knocks twice, and then somebody else says, 'Say *thank* you, Arthur,' and there's one more."), (*AT["house_b"], "The blanket goes down. The line shakes, and it goes slack. When you pull it up there's a button on the hook, tied on with a bit of red wool. It's the only thing that they had."),
              (*AT["house_c"], "You let the honey cake down on its string. Nothing happens for a bit. And then there's a noise, very faint, and it takes you a minute to know what it is. It's eleven people under sixty feet of water, singing 'Happy Birthday.'")], "Let the candle, the blanket and the honey cake down three chimneys in Eaves", R)],
      "Don't look down the flue. They get shy.",
      "They tied a *button* on? Let me see it. It's off a coat. That's off his good coat.\n\nI've got a drawer, look. Buttons, and there's a tooth, and there's a marble. There's a wedding ring. They always want to pay. I've never known what to do about it. I can't send it back, it'd hurt them. So I keep it all, and I dust it.",
      R, nxt="dnc_stone_and_lime"),
    Q("dnc_stone_and_lime", "Stone, and Rope, and Lime", AGATHA, "Prayer-Reader's", 58, 59,
      "I want you to look at these. I haven't shown the Provost. That's last month's. It's bread, and a dry Sunday, and could we look after Mother. And that's this week's. "
      "'Please send stone.' That's all that it says. That one's the same, and so's that one. 'Please send rope.' 'Please send lime.' It's all in different hands, but they're the same words, as if somebody'd stood at the front and told them what to put. There isn't a please-and-thank-you among them that they've thought of for themselves. And there's been folk seen on the Bishop's Leads after dark, prying up the parapet, and every one of them's in a wet coat. They aren't from up here. Find out what they've got in those bags.",
      [fetch("dncq_lime", 7), kill("Climber From Below", 4, zone=R)],
      "If they're ones who can climb, then they've been told that they may. I'd like to know who by.",
      "It's got a mitre on it. That's the *Bishop's*. That's out of the cathedral store.\n\nOh, I don't like this at all. You don't send for lime to say your prayers with. You send for lime when you're building.",
      R, nxt="dnc_a_different_lesson"),
    Q("dnc_dinner_time", "What's for Dinner at the Aldertons'", HOB, "Chimney-Listener's", 56, 58,
      "You can tell a lot from a chimney. I've never met any of them, and I know who's burning the toast. I know when somebody's sitting up. I've got three that I'm worried about, and I've got a cough, and if I put my head down there and cough then they think it's thunder. "
      "You needn't do anything. Just put your ear down, and tell me how they sound. There's the Aldertons, that's the one with the two pots. There's old Mr. Finch by himself. And there's the school. I haven't smelled the school in a week. I don't know what I'll do if you tell me that it's cold.",
      [steps([(*AT["chimney_a"], "It's warm, and it smells of rosemary. There's a clatter of plates. A man's voice says, 'Is there any more gravy?' and four other people say 'No!' all at once, and there's a great deal of laughing."), (*AT["chimney_b"], "There's only a small fire in this one. Somebody's reading out loud, slowly, to nobody. He gets to the end of the page, and he stops, and he says, 'You'd have liked that bit, Margaret.'"),
              (*AT["chimney_c"], "This one's as cold as a stone. You put your head right in. It doesn't smell of chalk, it smells of new mortar, and there isn't any echo. There ought to be a room under there. There's only water.")], "Listen at the Aldertons' chimney, Mr. Finch's and the school's", R)],
      "Take your hat off, or it'll go down. I've lost four.",
      "The Aldertons are all right, then. They've been out of gravy for thirty years, he always asks.\n\nAnd there isn't any school? What do you mean, there isn't a *room*? They can't have taken the *school*. There's forty children.\n\nWhere've they put the children?",
      R, nxt="dnc_still_on_his_rounds"),
    Q("dnc_still_on_his_rounds", "Still on His Rounds", HOB, "Lamp-Trimmer's", 57, 58,
      "I'll tell you who'd know. There's a lamplighter. He does the whole of Tallow Street, and he goes in and out of everywhere, and he's come up here lately because he's run out of lamps. "
      "They've taken the posts, you see, for scaffolding. He's still got his pole, and he's still got to light *something*, it's all he's ever done. There's a dozen of them wandering about on my roofs with a naked flame, and they've been trying to light the pigeons. I had my eyebrows off. You'll have to put them out, I'm sorry to say. And mind the slates as you go by, they've started to come up by themselves and walk about. It's the nails. Somebody's been pulling the nails out from underneath.",
      [kill("Lamplighter, Still on His Rounds", 7, zone=R), kill("Slate That Slid", 4, zone=R)],
      "Say 'Good evening' to him. He'll say it back. Whatever else he's forgotten, he's kept hold of that.",
      "He told you? What did he say?\n\n'The little ones are carrying for the Bishop, sir, and very good they are at it.' They've got them on the *hods*.\n\nI've never been angry with one of them before. I didn't know you could be. I'm going to go and hit something with a brush.",
      R),
    Q("dnc_tick_and_tock", "Tick, and Tock", MIRIAM, "Tiler's", 57, 58,
      "Walk across there for me, that's the way. Do you hear that? Tick, tick, tick, and there, that was a *tunk*. That's a gargoyle that's come off. They used to sit on the nave, all along the edge, and they'd spit when it rained. "
      "The nave's shaking. It's so slight that you'd have to be a tiler. It's that chipping noise, underneath, and it's shaken them loose, and they've got down and they're walking about, and they've been sitting so long that they're in a vile temper. They're heavy, too! There's one gone clean through a skylight. The people were at breakfast. I had to put a tarpaulin over it, and they thought that it was the end of the world, and they all got under the table.",
      [kill("Gargoyle Come Loose", 8, zone=R)],
      "Hit them on the seam. Everybody's got a seam somewhere, and with a gargoyle it's behind the ear.",
      "Tick, tick, tick, tick. That's a lovely thing, I could listen to it all day.\n\nIt hasn't stopped, though, the other one. I put my ear flat on the lead this morning, at the top end, over the altar. It's not chipping now, it's *tapping*. It's what you do with the handle of the trowel, to bed the stone in.\n\nThey're about nine feet down.",
      R),
    Q("dnc_a_bit_heavy", "The Bread's a Bit Heavy", LUCA, "Pie-Maker's", 57, 58,
      "I want to do them something special. It's the baker underneath, at number three. He's dead, I know that they're all dead, but he's a *baker*. I can smell his oven, he gets up at four, the same as me. We've been working back to back for eleven years, with a floor in the middle. "
      "He sent me a recipe! It came up in a tin, with a stone in it. It says, 'For whoever does the bread. Try it with eel.' It's for a pie. It wants a yard and a half of it, fresh, and I'm frightened of them, they come up the downpipes in the Gutters and they look at you. I'll do the pastry. If I get it right I'm going to send him down the first one, and I'm going to put the note in, 'From next door.'",
      [fetch("dncq_eel", 6), kill("Gutter Rat, Bigger Than You'd Think", 4, zone=R)],
      "Don't let them get in the flour. I mean the rats, but I suppose that I mean both.",
      "It came back! The dish came back, and it was *washed*. There's a note. I've got it off by heart.\n\n'Dear Next Door. A very good crust. I'd have gone a touch longer. You want to mind that back left corner of your oven, it runs hot, mine always did.'\n\nIt *does* run hot! It's the same oven. It's the same *chimney*. I've got a, I don't know what you'd call it. I've got a friend.",
      R),
    Q("dnc_stars_and_lamps", "She's Called Vesper", REN, "Star-Charter's", 57, 58,
      "I'll show you. Put your eye there. That's Tallow Street, and that's the river stairs. Go left a bit. Now, do you see that one, all by itself, a bit yellower than the rest? She's up at three every night. I've got eleven hundred observations of her. I call her Vesper. "
      "Nine have gone out this month. I thought that it was my lens. They don't fade, they're there at midnight, and at one o'clock there's a gap, and it's always a whole house. It's walking up Tallow Street. She's the next but four. I need to get the big telescope pointed the right way, and I can't, because the domes have got up. They've come off their walls, and they roll about, and they ring. I want some sheets of copper off them as well, to make a longer tube. I've got to know if she's all right.",
      [kill("Copper Dome, Walking", 5, zone=R), fetch("dncq_copper", 5)],
      "I know how it sounds. She's a lamp in a window. I've never thought that she was a *star*.",
      "I've got her! I've got her, she's there, she's at the table with her darning.\n\nShe's got a bag packed. It's by the door. They've told her that she's got to move out, they're coming for the wall on Thursday.\n\nI've written her a letter. It took me all night. I've never sent one down before. I wrote, 'You don't know me, but I've been up at three as well.'",
      R),
    Q("dnc_midnight", "It Crows at Midnight", DROGATH, "Thatcher's", 57, 57,
      "There's a chicken. It's green, it's eleven feet high, and it's off the top of the steeple. I've been told that it used to turn round very nicely. "
      "I don't mind that it walks about. I'm an orc, I've shared a tent with worse. It's that it crows, and it does it at *midnight*. It goes off like a siege horn, and every soul under the water thinks that it's morning, and they all get up. I can hear them. They get dressed, and they put the porridge on, and the children cry. And they look out of the window, and it's still dark, and it's always still dark, and they go back to bed. That's the only cruel thing that I've ever seen happen in this place. I want it stopped. I'd like it if you brought me a drumstick.",
      [boss("The Cock Off the Steeple", R)],
      "It points at you before it comes. It's a weathercock. It can't help pointing.",
      "I lay awake until one. I was waiting for it.\n\nThere was nothing. There was just somebody snoring. There was a whole city of them, all snoring, right down as far as I could hear.\n\nI've put it back up on its spike. It's bent, but it turns. I told it, 'You can point as much as you like.'",
      R),
    Q("dnc_quarter_of_an_hour", "A Quarter of an Hour After Supper", ABBOT, "Silent Brother's", 57, 58,
      "It's the crows. I'd never thought that I'd say an unkind word about a bird. They've learned to read. "
      "The brothers write the answers out for Agatha, on Sundays, we've got the best hand. And the crows come and look over our shoulders. They don't take them all. They take the *good* ones. There was a letter from a widow, and Brother Osric had written her pages and pages, and one of them had it off the desk before the ink was dry. They sit up on the nave, and they read them out to each other. I've heard them laugh. I'd like the prayers back, and I'd like the crows to be sorry. Then there's a kind of a jelly that comes over the wall at night, it shines, and it's been getting in the beehives.",
      [fetch("dncq_prayer", 7), kill("Jelly Like a Street Lamp", 4, zone=R)],
      "You mustn't read them yourself. Well, you may read the one on the top.",
      "That's all but one. That's the widow's. We'll send it down with a honeycomb.\n\nI ought to tell you, there's one in here that we didn't write. I don't know this hand at all. It's very beautiful. It's signed, 'An Angel.' It says, 'Come down to the river stairs after dark, my dear, and don't tell anybody.'\n\nThere's somebody else answering.",
      R, nxt="dnc_a_very_long_way_down"),
    Q("dnc_a_very_long_way_down", "A Very, Very Long Way Down", ABBOT, "Wish-Keeper's", 58, 58,
      "It wasn't ours, the font. They built it up through the roof, so that it'd be nearer. They throw a penny in from underneath, and it falls *up*, and it lands in our basin, and we send them down a blessing. It's worked very well. "
      "They've stopped landing. I've had nothing for a month. Brother Osric leaned in to have a look, and there's a pike in there, as long as a pew. It's been catching them. It must've had thousands. And it spoke to him! It said, 'She only wanted him to look up from his paper.' He's not been right since. I don't know whose that was. I don't know if I ought to. They aren't meant to be heard by just *anybody*. You'd better go down the ladder, and let it out of there, and bring back what it's got.",
      [boss("The Pike Who's Had Every Wish", F), kill("Font Eel", 4, zone=F)],
      "If it starts to tell you something, then you'd better sing. We do a good loud evening hymn. It hates that, and so do the eels.",
      "There were eleven *thousand*. We've got all of the brothers washing them.\n\nDid it say anything to you?\n\nYou needn't tell me. I'll tell you what we're going to do. We're going to put them back. We'll go along the roofs, all nine of us, and drop one down every chimney, and we'll knock three times. I don't expect that it'll make them come true. I'd like them to know that somebody's been carrying it.",
      R),
    Q("dnc_the_christmas_things", "Something in the Box Room", BERNADETTE, "Lodger's", 56, 57,
      "It's Mrs. Henderson. She's knocking, but it isn't the usual. It's usually two, for 'your lodger snores.' It's been four all night, and I've looked it up in Agatha's book, and four's 'help.' "
      "It'll be the attic. It's the one dry room that they've got, and they never go up there, on account of it gives them the creeps. You can get in by the hatch, it's over on the clay roofs. They've got a trunk with a hat in it. It was for a wedding, two hundred years ago, and it never got worn. I'd be cross. I'd be *very* cross. She says that it's been trying itself on people. And there's a dressmaker's dummy up there as well that's started turning round. Would you see to it, dear? She's got the grandchildren staying.",
      [boss("Somebody's Best Hat", A), kill("Dressmaker's Dummy", 4, zone=A)],
      "Don't put it on. I don't care how nice it looks. It *will* look nice.",
      "It's only two knocks! She's gone back to complaining about the snoring.\n\nI had an idea about that hat. I've sent it down. I put a note on it, 'For Sunday.' And I had a look over the edge, when they were all going in to church, and there she was, in the middle of the road. She'd stopped, so that everybody could walk round her.\n\nShe looked *wonderful*. She looked up. I waved, and I waved like mad.",
      R),
    Q("dnc_number_nine", "The Third Window Along", OCTAVIA, "Tallow Street", 57, 58,
      "Everybody up here's very nice about it. They lower their voices when I come in. I was a hundred and ninety years dead before I noticed, and I find that people don't know quite what to say. "
      "They want me to tell them how I did it. Agatha does, and the Provost. They think that if I could only explain it, then they could put it in a letter, and everybody'd just look up from their dinner and go, 'Oh.' I don't think that it's like that. I've not talked about it. I'd like to try it on somebody who isn't going to write it down. It's ten to seven. If you stand here, you can see right in.",
      [ask("noticed", "edwin", "back")],
      "He'll have the paper. He always has the paper.",
      "He looked up.\n\nDid you see that? He put the paper down, and he looked up at the ceiling, and he frowned. He looked straight at us.\n\nIt was probably only a noise.\n\nI'm going to come and stand here again tomorrow. I've got nothing on.",
      R),
    Q("dnc_shallow_end", "Under the Plank", ZEKORO, "Diver's", 58, 59,
      "You go off de end of dat steeple, you put your face in, an' it's a whole street, mon. It's better dan de t'eater. I go every day. I know all de windows. "
      "Only I can't go now, 'cause of de pike, an' dere's a jelly or two dat follow dem up. It used to be dey stay down deep. But de Bishop, he been knockin' down houses, an' all de mud come up, an' de pike come up wit' it. Dey lie right under de plank. You can't see dem. You jus' see a shadow, an' you t'ink, 'Dat's my shadow,' an' it ain't. One of dem had de paddle right out of my hand! An' I got to go back down. Dat little girl wit' de paper hat, she put a sign up in de window for me. I couldn't read it all. It say, 'WHEN ARE YOU.'",
      [kill("Pike in the Shallow End", 7, zone=R), kill("Jelly Like a Street Lamp", 4, zone=R)],
      "Don' dangle not'in'. Not even a little bit.",
      "I been, mon! I go right down, I t'ink my ears goin' to bust. De sign say, 'WHEN ARE YOU COMING IN?'\n\nShe t'ink I'm shy, mon. She been savin' me a slice. Two hundred years, it's still dere on de plate, wit' my name. It say 'ANGEL.'\n\nI can't go in. I'd have to breathe. But I press my hand on de glass, an' she put her hand up on de other side.",
      R, nxt="dnc_eight_umbrellas"),
    Q("dnc_eight_umbrellas", "It's Got My Umbrella", ZEKORO, "Plank-Runner's", 59, 59,
      "Now, *dis* one, I ain't goin' near. It live under de bridges at de Steeples. You walk along, it's rainin', you got your umbrella up. An' somebody take hold of de handle. "
      "It ain't rude about it. It jus' take it. It got one arm for de umbrella, an' it got seven left over, an' it put dem all round de plank, an' it *squeeze*. We lost three bridges dis week. It got a man off dere last night, an' it held him up out of de wet de whole time wit' de umbrella over him, an' den it drop him. I t'ink it's gone a bit strange. It been listenin' to dem sayin' dere prayers. It ought to be de deep water for a t'ing like dat. You go an' tell it.",
      [boss("Eight Arms and an Umbrella", R)],
      "Take an old umbrella. I'm jus' sayin'.",
      "You got it back! Dat's my good one, dat's got de duck on.\n\nYou know, I went to look. It's gone right down, past de river stairs, out to where it's black. It took one wit' it. I could see it goin', openin' an' shuttin', openin' an' shuttin'. Like a jellyfish.\n\nIt had a spare, mon. It left dat on de step for you.",
      R),
    Q("dnc_very_patient", "It Doesn't Move", PEARL, "Rat-Catcher's", 58, 58,
      "See that railing? The long gray one, at the far corner, next to the drainpipe? Well, that's not a railing. "
      "It's been there since Monday. I hung my coat on it. It's a heron, dear, it's about twelve feet tall, and it's the most patient creature that ever drew breath. It let me hang my coat on it! I went off for my tea, and I came back, and my dog was gone. It's still got the coat on. It's just stood there, waiting for me to come and fetch it, and I'm blowed if I will. I've got a grandson who comes along here of an evening to see the lights. There's an eel up every pipe along there as well, so mind your ankles. I'd do it myself, but I've only got the one good eye, and I keep on losing which of them's the drainpipe.",
      [boss("The Heron on the High Gutter", R), kill("Eel Up the Downpipe", 4, zone=R)],
      "Look at the feet. Drainpipes don't have knees.",
      "He was in the *coat*! He was asleep in the pocket! He'd got in after a biscuit.\n\nWell, I feel dreadful now. It hadn't touched him. It'd been standing there for three days with a terrier in its pocket, and I expect that it didn't like to wake him.\n\nOh, don't look like that, dear. It had a man's boot in its nest. I've seen the boot.",
      R),
    Q("dnc_captain_at_ratchet", "To Captain Amos Bell, at Ratchet", TOBIAS, "Sideways Post", 58, 59,
      "Now where'd you come by that? That's not a prayer. That's got a *stamp* on it. It's two hundred years old! It was in a climber's coat? "
      "He'll have been on his way to the post when the water came. He's had it in his pocket all that time. 'To Captain Amos Bell, the Harbor Office, Ratchet.' I don't open other people's letters. It came open. It says, 'Dear Amos, it's raining again, but the Provost says that there's no cause for alarm. The baby's got your ears. Come home when you can.' He'll be long gone, of course. But there's a harbor office at Ratchet, I've had rope off them. There's a board on the wall with all of the captains' names on. I don't know, I'd just like it to have *got* there.",
      [steps([(50, 29, "It's a wall of names, and it goes back a long way. You find him near the bottom, in faded gold. 'Amos Bell, lost while he was looking for the way home.' There's a nail under it, and nothing on the nail. You put the letter there. The clerk looks over the top of his glasses. 'That's my name,' he says. 'I'm Amos Bell. I'm the eighth.' He puts his hand up to one of his ears.")], "Take the letter to the harbor boards at Ratchet", "ratchet")],
      "Keep it dry. It's done very well so far.",
      "He's the *eighth*? Then the baby got out. Somebody carried the baby out!\n\nI've got to tell them. I've got to tell her, she's at number twenty, she's been setting two places.\n\nHe's sent one back? Give it here. It says, 'Dear Great-Great-Whatever-You-Are, we've all still got the ears.'",
      R),
    Q("dnc_a_different_lesson", "He Was Saying a Different One", CANON, "Canon's", 58, 59,
      "I'll tell you what he was saying. I had to lie down on the slates to hear it. It ought to have been, 'Wait, and I say again, wait.' And it was, 'And they said, Go to, let us build.' "
      "It's the one about the tower. He knows how that ends, he's a doctor of divinity! They're coming up on the Leads tonight, the ones who've finished their shift. He's told them that the first course is laid, and that they may go and look. They'll think they're in Heaven. They'll be standing there in the wind with water running out of their ears, and there'll be nobody to meet them but Drogath. I'd like to be there. I'd like you there as well, because some of them have been told to bring back stone, and they've got crowbars.",
      [stand("dnc_top_of_the_ladder", "Stand on the Bishop's Leads when the first of them come up")],
      "Don't tell them. I beg of you. It isn't ours to tell them, not like that, not on a roof in the dark.",
      "Did you hear him? 'It wants a bit of flashing round that chimney.' He was a roofer. He stood on the edge of eternity, and he looked at the *flashing*.\n\nI've been ashamed of us, you know. All of these years. I've thought that it was a lie, and that we were cowards.\n\nI think he knew. I think that he had a jolly good look round, and he knew exactly, and he was too polite to mention it.",
      R, nxt="dnc_until_somebody_comes"),
    Q("dnc_until_somebody_comes", "Until Somebody Comes", CANON, "Bell-Answerer's", 58, 59,
      "You'll have to go down. I can't, I've tried it, I get as far as the third rung. It's the tower, and there's a ladder on the inside. You'll find that you can breathe. I'd say that it was a miracle, only I think it's just that they've all been doing it for so long. "
      "The ringer's first. He was told to ring until somebody came, on the night, and nobody did. He's still ringing. I've heard that bell every evening of my life, and I'd never thought what it was *for*. Then there's the choir, they'll be in the stalls, and they're about to start the last verse. They won't let you by in the middle of a hymn. Get them to finish it. And then come back up and tell me what it's like in there. I've got a drawing. I'd so like to know if I've got the windows right.",
      [boss("The Ringer Who Can't Let Go", V), boss("The Choir, All Breathing In", V)],
      "When you get to him, say, 'I've come.' I think that you ought to say that before you do anything else.",
      "He let go?\n\nI heard it stop. I was standing here with the book, and it stopped, and I thought that I'd gone deaf. I sat down on the ridge. Then there was that verse. They sang it right to the end, and I'd never heard the end, none of us have, there's an *amen* on it that goes on for about a week.\n\nAnd the windows are red, and gold, and blue? And they're *lit*? I'd got them all gray.",
      V, nxt="dnc_only_which_way"),
    Q("dnc_only_which_way", "Go to, Let Us Build", PROVOST, "Stair-Breaker's", 59, 59,
      "Miriam's just come running, and it's *through*. There's a stone come up through the lead, over the altar, as neat as you like, with the mortar still wet on it. He's got as far as the roof. "
      "He's used Tallow Street. He's used the school. There's ninety families sitting in the road with their furniture, and they aren't complaining, because he's told them that it's nearly done. And it's going to *hold*, that's what frightens me. He'll come up out of there with four thousand people behind him, singing, and they'll look round, and there'll be me. There's an organ in your way, and it's got half the river in it. There's a sexton, and he's cutting the stone. And then there's the Bishop. Don't be rough with him, if it can be helped. He's the best man that they've got. He got tired of waiting, and I don't know that I'd have lasted as long.",
      [boss("The Organ With the River in It", V), boss("The Sexton Who Dug Up", V), boss("The Bishop Who's Building a Stair", V)],
      "Tell him that we've been getting his letters. Tell him we're sorry about the bread.",
      "I took his hand, when you'd brought him up as far as the hatch. It was like holding a fish. He looked at me for a long time. He looked at my waistcoat.\n\n'Are you in charge?' he said, and I said that I did the drains.\n\nHe laughed until he'd got to hold on to the ladder. He said, 'Then you'd better write to them, my son. I don't believe that I've got the nerve.'\n\nAnd he went back down.",
      V, nxt="dnc_what_to_say"),
    Q("dnc_what_to_say", "Not Today", AGATHA, "Letter-Writer's", 59, 59,
      "We've been at it since eleven. There's forty of us in there, and there's a pot of ink gone. The Provost wants to put, 'It has come to our attention.' Luca wants to put in a pie. Octavia hasn't said anything, she's just sitting there with her gloves on. "
      "It's got to go in the bucket at six. We've told ourselves 'Not today' for two hundred years. My mother said it, and she died saying it, and I've got the pen in my hand and I don't know how it *starts*. You've been down there. You've seen them. I'm not asking you to write it, that wouldn't be right. I'm only asking you what you'd want somebody to say.",
      [ask("truth", "kind", "ask")],
      "I've put you a chair. Mind the cat.",
      "I've got it. It isn't very long.\n\nI read it to them, and nobody said a word. And then Octavia put her hand out, and she took the pen. She's got lovely writing.\n\nThere's one more line at the bottom now. It says, 'And, Edwin, will you please look at the forks?'",
      R, nxt="dnc_six_o_clock"),
    Q("dnc_six_o_clock", "Six O'Clock", AGATHA, "Bucket-Winder's", 59, 59,
      "It's in the bucket, and it's on the hook. I've tied it, and I've untied it, and I've tied it again. "
      "The crows know. Look at them, along that ridge, they've been coming in since noon. They've read every letter that ever went up or down this rope, and they know what this one is. There's things in the water that know, too. They've had a nice quiet city down there with nobody in it who'd ever ask what the shadows were. I'm going to let it go now. I want you here until the answer comes. It might be a minute. It might be another two hundred years. I've brought a flask.",
      [stand("dnc_six_o_clock", "Stand by the bucket until the answer comes up")],
      "I'd like you to hold my hand, if you don't mind. It's only until it touches the bottom.",
      "I'll read it to you. I've got my voice back.\n\n'Dear Upstairs, thank you for your letter. We had wondered. There was a good deal of talk about it, and Mrs. Alderton had to sit down. We've decided that we'd like to stay as we are, if it's all the same to you, as we've only just got the curtains right.'\n\n'We'd be obliged if you'd go on writing. There's no need to send the bread. But we'd like to hear about the weather.'\n\nAnd it's signed. They've *all* signed it, and it goes on and on.\n\nAnd there's one here for Octavia. It's got a fork in it.",
      R),
]
