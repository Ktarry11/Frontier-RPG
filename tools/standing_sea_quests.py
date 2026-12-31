"""The Standing Sea's quests, talks and scripted fights (docs/standing_sea_brief.md). Read by tools/standing_sea_data.py; half of them have something to kill or gather in them."""
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss, carry, deliver, gather

T, U, B, D, X = "under_the_wave", "standing_sea", "big_one", "thunder_hole", "breathing_cave"
(DORRIT, NIBS, ANGUS, ELSPETH, BARNABY, TIKK, HORTENSE, WILMA, ALFIE, IGNATZ, MAREN) = ("wav_innkeeper", "wav_shop", "wav_smith", "wav_fiddle", "wav_squeeze", "wav_tikk", "wav_mayor", "wav_cook", "wav_window", "wav_clock", "wav_priest")
NESSA, ODO, CECILY, KIT, ISLA = "wav_gate", "wav_pier", "wav_lens", "wav_diver", "wav_bride"
BRITTA, OAKUM, AMARA, KALEO, MORAG = "wav_salvor", "wav_carpenter", "wav_doctor", "wav_surfer", "wav_angler"

STARTER_DROPS = {"Sailor With His Foot on the Rail": [("wavq_seat", "Place Card for a Wedding", "It says 'Mr. Orrin's Side'. It's been in somebody's top pocket for sixty years, and it's still got a crease down the middle.", 0.25)]}
STARTER_IDS = {"wavq_seat": "wav_his_side"}
FETCH_DROPS = {
    "Hush-Boy Wrecker": [("wavq_plug", "Pair of Nibs's Earplugs", "They've got a little gold 'N' stamped on the ends.")],
    "Hush-Boy Diver": [("wavq_wire", "Pair of Wire Cutters", "They're far too small for wire. They're about right for a string.")],
    "Tide-Hound Off the Lead": [("wavq_collar", "Gold Collar With a Wave on It", "It's got a ring on it for a lead, and the ring's been bitten through.")],
    "Sailor With His Foot on the Rail": [("wavq_button", "Brass Button, Still Shiny", "It hasn't had the time to go green.")],
}
CALLED = {"Crab in Three-Four Time": "crabs", "Gull Who Can't Stand the Tune": "gulls", "Drip Off the Wave": "drips", "Hush-Boy Wrecker": "wreckers", "Tide-Hound Off the Lead": "hounds", "Quiet Jack Tarry": "Quiet Jack", "The Ray Who Came to Listen": "ray",
          "Shark, Turning Left": "sharks", "Jelly Going Nowhere": "jellies", "Sailor With His Foot on the Rail": "sailors", "Hush-Boy Diver": "divers", "Eel in the Deep Part": "eels", "The Hammerhead Who Was Nearly Out": "hammerhead", "The Lookout Who Said It Was a Swell": "lookout",
          "Sailor, Still Bailing": "bailing", "Lantern-Fish That Got Lost": "lantern-fish", "Pocket of Cold Water": "cold water", "Siren Who's Forgotten Hers": "sirens", "Crab in the Captain's Hat": "crabs", "The Shark at the Very Front": "shark", "Captain Tull, One Arm Up": "Captain Tull",
          "The Undertow": "Undertow", "The Big One, Listening": "Big One", "Crab on the Off-Beat": "crabs", "Boom That Came Back": "booms", "Old Thump, Who Keeps Time": "Old Thump", "Jelly With a Wheeze": "jellies", "Small Flat Note": "notes", "The Eel With a Tune in Him": "eel"}

FIGHTS = {
    "wav_the_end": dict(zone="Under the Wave", at=[110, 78], radius=5, level=37, waves=[["Hush-Boy Wrecker", "Hush-Boy Wrecker", "Hush-Boy Wrecker"], ["Gull Who Can't Stand the Tune", "Gull Who Can't Stand the Tune", "Hush-Boy Wrecker"], ["Hush-Boy Wrecker", "Hush-Boy Wrecker", "Tide-Hound Off the Lead", "Tide-Hound Off the Lead"]], where="the High Green, right underneath it",
                        intro="She's walked up here by herself, and she's put her chin down on the fiddle. The whole of Friday's standing behind her, and they're holding hands. There are men coming up the beach with wax in their ears, and they're running.", between=["She's gone round it for the last time. You can hear where it usually turns back. It doesn't turn back.", "It's a bit that you've never heard, and nobody else has, either. It goes up, and it goes on going up, and the whole sea's leaning down to hear it."],
                        won="It's only one note. It's quite a small one, and she holds it, and she holds it, and she takes her bow away.\n\nThe whole beach holds its breath. Then all that water lets go of its own breath. It comes down like somebody sitting on the end of your bed. It goes round your ankles, and it's warm, and it goes back out, and it's a flat sea with the sun on it."),
}

TOPICS = {
    "wav_the_bit_you_leave_out": {
        "slow": ("\"You're playing it slower than you used to.\"", "We're playing it slower than when we were nineteen, I'll give you that. But it was listening on Tuesday, and we were slow on Tuesday."),
        "bored": ("\"It's heard it before. It's bored.\"", "It's heard it four hundred thousand times. I worked it out on the back of the squeezebox. It'd have been bored by the Sunday."),
        "end": ("\"It always goes back to the start. How does it end?\"", "It doesn't.\n\nWell, it does. There's a bit on the end. Elspeth wrote it. She's got it on a sheet of paper, in the tin with her mother's rings.\n\nShe got to the last turn, that day, and she looked up, and it was over the top of her. And she thought, 'If I stop, it'll come down.' So she went back round.\n\nWe've never played it the end. Not the once. It's been stood there with its mouth open for sixty years."),
        "tide": ("\"It's the moon. It'll be a tide.\"", "It's a wave that stopped to listen to a wedding, and you think that it's the moon?"),
    },
    "wav_what_it_wants": {
        "land": ("\"It wants to come down on you.\"", "That's what we told ourselves. It's easier to be brave at a thing if it hates you."),
        "more": ("\"It wants you to go on playing for ever.\"", "I thought so too. I've had that in my head for sixty years, every time I picked this up. 'It'll never have enough.' But you've been in there with it. Did it sound like that?"),
        "hear": ("\"It isn't angry. It wants to know how it goes.\"", "It wants to know how it goes.\n\nIt was only passing. It'd come from the other side of the world, and it'd have gone by us, a mile out. And it heard a fiddle, and it put its head round the door.\n\nAnd I've had it standing there on one leg ever since, the poor thing. It's never been going to fall on us. It's been leaning in."),
        "back": ("\"It wants to go home.\"", "Do they have one? I'd never thought of that. I should think that they just have a direction."),
    },
    "wav_late": {
        "sorry": ("\"Tell him that you're sorry.\"", "What for? I've been here! I've been here the whole time!"),
        "young": ("\"Tell him that he hasn't changed.\"", "He hasn't, has he? Not by a hair. I could look at that all day. But I've had sixty years of looking at it, and he'll have had about a minute and a half. It'd only frighten him."),
        "late": ("\"Tell him that he's late.\"", "Oh, that's very good. That's what I would have said.\n\nI'd got it all ready. I had my foot out of the door. I was going to put my hands on my hips.\n\nRight. Is my hair straight? No, don't tell me. Stand over there. He's got his boots in his hand."),
        "nothing": ("\"You don't have to say anything.\"", "I've said nothing to him for sixty years. I'm very tired of it."),
    },
}

QUESTS = [
    # ================================================================ it moved
    Q("wav_dont_stop", "Don't Stop", NESSA, "Toll-Keeper's", 34, 36,
      "You can hear that, can't you? It's a fiddle, and there's a drum under it. If you ever can't hear it, then you run. I say that to everybody, and they laugh, and then they look up. It's been sixty years. There was a wedding, and there was a tune, and that thing came in off the sea behind us, and it stopped to listen. So we haven't stopped. We do it in shifts. "
      "Elspeth does the most of it, she's the one who wrote it. She's down to her last crumb of rosin, and the bow'll start to slip. Would you run this over to her? She'll be the one who's playing.",
      [deliver("wavq_rosin", "Take the rosin to Elspeth Rook, in Friday")],
      "It's straight on up the road. Don't whistle anything else, it's got very good ears.",
      "Put it on the bench there, love, I can't stop. No, I can do this and talk. I can do it and sleep.\n\nThat's much better, that's got some bite in it. Did you see its face, just then? You wouldn't have. You get to know them.\n\nI'm glad that somebody's come. I didn't want to say anything in front of the others.",
      T, turn_in_npc_id=ELSPETH, nxt="wav_ninety_minutes", grant_items=carry("wavq_rosin", "Tin of Rosin", "It smells of pine. It says 'For Weddings' on the lid.")),
    Q("wav_ninety_minutes", "Ninety Minutes", ELSPETH, "Shift-Worker's", 34, 36,
      "We each do ninety minutes, and then the next one comes in on the turn, and you'd not hear the join. We've done that since I was nineteen. I'm seventy-nine now. I'm not complaining, I've got lovely arms. But you've got to be able to hear it, up at that end, and it's getting so that you can't. It's the gulls. They hate it. It's the only tune they've ever heard, and they've gone peculiar, and they scream all the way through the slow bit. "
      "And there's crabs on the beach that clap along, and they clap it in three. It's in four! I'd be very grateful if you'd thin them out.",
      [kill("Gull Who Can't Stand the Tune", 6, zone=T), kill("Crab in Three-Four Time", 4, zone=T)],
      "If you catch yourself humming it then don't worry. You'll do that for the rest of your life.",
      "Oh, that's lovely. I could hear the back row.\n\nCome here, and don't look up. Look at my feet. There's a drip.\n\nThere's never been a drip. It landed right there on the Tuesday, and there was another one on the Wednesday. I've kept my foot on it. Would you ask Ignatz to go and measure it? Don't let the Mayor hear you.",
      T, nxt="wav_an_inch"),
    Q("wav_an_inch", "The Wave Is Moving", IGNATZ, "Inch-Taker's", 34, 37,
      "There's a drip? No, no, that's quite impossible. I've been measuring that wave since I was forty, and it's never moved by the width of a hair. I've got brass pins. I put them in the ground, all along the High Green, exactly under the front edge of it, and I go up every spring, and I look at the pins, and then I eat a sandwich. "
      "I'm not going up there now. My hands have gone all funny. You go up, and you stand on each of the pins, and you look straight up, and you come and tell me what you see. I'm hoping that you'll tell me that you see the edge.",
      [steps([(92, 68, "You're standing on a brass pin. You look up, and you're looking at the sky, and there's a green edge to it, and it's right over your head."), (110, 72, "You look up. There isn't any sky. There's a fish, and it's about forty feet up, and it's looking down at the pin."), (126, 68, "The edge has gone past you. You have to turn round to find it. A drop of water lands on your nose, and it's cold."), (138, 80, "There's a chair here, and a crust. This is where he has his sandwich. It's in the shade, and the grass under it's still yellow from the sun.")],
             "Stand on each of Ignatz's brass pins at the High Green, going from the west to the east", T, wrong="He said that they've got to be done in order, or it isn't science. Go back to the one in the west.")],
      "Take my hat. It won't help at all, but I'd feel better.",
      "The chair was in the shade?\n\nI chose that spot for the sun. That's not an inch, then. That's more like four feet.\n\nIt's leaning in. It's been as still as a church for sixty years, and it's leaning in. You mustn't tell anybody! No, that's wrong, you must tell somebody. Tell Barnaby, he plays the squeezebox. He'll know if it's something that we've done.",
      T, nxt="wav_the_bit_you_leave_out"),
    Q("wav_the_bit_you_leave_out", "The Part They Leave Out", BARNABY, "Squeezebox", 34, 37,
      "Four feet, was it? Keep your voice down, I'm on in ten minutes. I knew it. I've been feeling it on the back of my neck. Well, it isn't me. I've not dropped a note since the winter of the big cold, and that was because my nose was running. It's the same tune. It's the same tune that it's always been, we go to the end, and we go back to the start, and off we go again. It's always liked it. "
      "So what's changed? You've got fresh ears, and I've not. I couldn't tell you what this tune sounds like. It'd be like asking me what my own tongue tastes of. You have a good listen, and you tell me what's wrong with it.",
      [ask("end")],
      "Take as long as you want. You can't say that we'll run out of it.",
      "I shouldn't have told you that. We don't talk about the end. There was a lad who whistled it, in my dad's time, he'd found the sheet, and they put him on a boat.\n\nBut it'd make sense. You'd lean in, wouldn't you? If somebody'd been telling you a story for sixty years, and they kept on stopping at 'And then'?\n\nYou'd best not say it to Elspeth yet. Let's find out for certain. There's folk who live up there on it, and they'd know if it's got a temper.",
      T, nxt="wav_up_the_side"),
    Q("wav_up_the_side", "Up the Side", BARNABY, "Pier-Walker's", 35, 38,
      "There's a crew who went up. It's perfectly solid, you see, it's only that it's wet. They go along the pier, and they step off the end of it onto the bottom of the swell, and they walk. There were forty ships out there on the day, and they're all still in it, like flies in jam. Britta Holm's got a camp in one of them. She's a salvor, and she's honest, and those are two things that you don't often get in the one coat. "
      "She takes the sheet music up for me. No, it's not the end. It's just the ordinary part, and she has it so that she can tell if we've gone wrong. Give her this, and ask her what she's seen.",
      [deliver("wavq_part", "Take the squeezebox part up to Britta Holm, at Dry Dock on the Standing Sea")],
      "It gives a bit when you walk on it. You'll feel sick, and then you'll feel marvelous.",
      "That's Barnaby's writing. He's put 'Not too fast' on it. He always does.\n\nWhat have I seen? I've seen it breathe. I was sat right here with a cup of tea, and the whole deck went up about an inch, and it came down again. I thought it was me.\n\nIt isn't the only thing that's woken up, either. You see those sharks? They've been stuck in there since before I was born, and I used to hang my washing on one.",
      T, turn_in_npc_id=BRITTA, nxt="wav_washing_line", grant_items=carry("wavq_part", "Squeezebox Part", "It says 'Repeat' at the bottom of the page. Somebody's gone over it in ink a good many times.")),
    Q("wav_washing_line", "Somewhere to Hang the Washing", BRITTA, "Dry Dock", 36, 38,
      "I'd better tell you how it works. The outside's hard, and the inside's not. The deeper you go, the more it's like water. There were sharks in the shallow part who'd been turning left for as long as I'd known them. You could walk round them. You could pat them. They finished turning, on Wednesday. They came up through the floor, and they're in a filthy mood, and I don't blame them. "
      "There's jellies, too, and they're drifting about at the height of your face. I've got six men up here, and they're frightened to go out for firewood. I want the swell cleared, as far as the first bend.",
      [kill("Shark, Turning Left", 6, zone=U), kill("Jelly Going Nowhere", 4, zone=U)],
      "Stay on their right. They're not used to it.",
      "Good, that's good. I've got my line back up. I've had to use an anchor.\n\nThere's something that I didn't tell you, because you'd only just got here. We aren't the only people on this wave. There's another lot, and they came up from the other side, and they've all got wax in their ears.\n\nI couldn't think why you'd want wax in your ears. Then I could.",
      U, nxt="wav_wire_cutters"),
    Q("wav_wire_cutters", "Too Small for Wire", BRITTA, "Hush-Breaker's", 36, 38,
      "They're called the Hush Boys, and they're wreckers. In the old days they'd put a false light on a cliff, and they'd wait for a ship to come and break itself, and then they'd come down with sacks. Well, there's forty ships in here. They only need it to come down. They'd never have to put a light on again. And it'd come down on the beach, right where the village is, and that'd be that. "
      "I caught one of their divers going down toward the pier, and I turned him upside down, and he'd got a pair of these in his pocket. They're for cutting strings. I think that they're going to go for the fiddle. You go and turn a few more of them upside down for me.",
      [kill("Hush-Boy Diver", 6, zone=U), fetch("wavq_wire", 4)],
      "You can say what you like behind them. They can't hear you. It's quite relaxing.",
      "They've all got them. That's what it is, then. They're going to cut her strings, on some dark night, and then stand well back.\n\nThey can't do it if there's nothing to come down. I've been thinking about it. We've been at the edges, all of us, picking at it. Nobody's ever gone right in and looked it in the eye.\n\nThere's a door, up near the top. It isn't a wreck. It just opened. My carpenter's been to the front step, and he came back white.",
      U, nxt="wav_one_arm_up"),
    Q("wav_one_arm_up", "One Arm Up", OAKUM, "First Step", 37, 39,
      "I got as far as the step. I'm a ship's carpenter, and I don't frighten easily, but there's a man in there in a hat, and he's got one arm up. It's Captain Tull. My grandad sailed with him. He'd seen it coming, and he put up his arm, and he shouted 'Hold fast!' And they have. They've held fast for sixty years, the lot of them, and he's never been able to put it down. There's men in there who are still bailing. "
      "They've come unstuck, and they don't know it's over. There's a great big shark who's in ahead of them all, as well. Go in and give the man an order, would you? He'll not take it from me.",
      [boss("The Shark at the Very Front", B), boss("Captain Tull, One Arm Up", B), kill("Sailor, Still Bailing", 5, zone=B)],
      "He'll fight you for it. You'd want to, wouldn't you, after all that?",
      "He put it down? You saw it come down?\n\nMy grandad was on deck with him. He'd gone below for a biscuit, and he'd got one foot in a lifeboat, and he's the only one who was ever washed up. He could never bear to see anybody put their hand up. Not in a school, not anywhere.\n\nI'll make him a box. I'll make it wide, so that he can have his elbows out.",
      U, nxt="wav_right_inside"),
    Q("wav_right_inside", "Look It in the Eye", BRITTA, "Deep-Looker's", 37, 39,
      "I've been drawing it, while you were in there. I walked all round the outside, and I marked where it's hollow. It goes in, and there's a deck, and there's a long bend that goes right up and over, and it comes down again in the middle. There's no sound in the middle. I put my hand flat on the outside of it, and I could feel it paying attention. I think that if you stood in there and whispered, then you'd be heard. "
      "There's an Undertow. It's the bit that only wants to pull you under. All seas have got one, and you'll have to get past it. And then there's the Big One, right in the middle, and I don't know what you do about that. Get its attention, I suppose.",
      [boss("The Undertow", B), boss("The Big One, Listening", B)],
      "Don't shout in there. I mean it. I'd hate to think what it'd be like if you shouted.",
      "It stopped the moment you did? It just hung there and waited?\n\nIt could've drowned you. It's got the whole sea in it. That was only a flap of the hand, like you'd do if somebody was talking through the good bit.\n\nIt's been listening. I'll say it now. It's not been waiting to fall on us at all, it's been *listening*. I think that somebody had better go and tell that old woman who she's been playing to.",
      U, nxt="wav_what_it_wants"),
    Q("wav_what_it_wants", "What It Wants", ELSPETH, "Listener's", 37, 39,
      "Barnaby told me what you said. Don't pull that face, I'm not cross with him. I'd rather have it out in the open. I was nineteen, and it was my sister's wedding, and I'd written her a tune. I was so proud of the end of it. I got to the last turn, and I looked up, and I've never been so frightened. I couldn't have stopped if you'd paid me. I just went back round. "
      "And then I was afraid that if I ever let it finish, then so would we. I've told everybody that it's waiting to kill us. I've been telling them that for sixty years. You've been in there, and you've seen it close to. What does it want?",
      [ask("hear")],
      "Tell me straight. Don't mind the drip.",
      "All of this time, and it's only a wave who likes music.\n\nI've got the last page here. It was in the tin, with Mother's rings. It's eleven bars. I've never played it out loud, but I run through it every night with my fingers, on the blanket.\n\nBarnaby's got another idea. He says that there's more than the one way to not leave somebody hanging. You'd better hear the two of us, and then you'd better help, because one of us is going to want an arm to lean on.",
      T),
    # ================================================================ the choice
    Q("wav_play_the_end", "Eleven Bars", ELSPETH, "Last Turn", 37, 39,
      "I want to finish it. I wrote it to be finished. I don't know what it'll do. I think that it'll do what anybody does, it'll have a bit of a sigh, and it'll find its hat. But it's a very big hat. I've told them all, and I said that anybody who wants to go up to the Landing should go. They've all come and stood behind me, the daft things. They're holding hands. "
      "Those Hush Boys know that something's up. They've seen us all on the beach, and they'll come running, and I can't stop halfway through. If I stop there then it really will come down. So I'll do the eleven bars, and you do the rest.",
      [stand("wav_the_end", "Stand by Elspeth at the High Green while she plays the end of the tune")],
      "It's this or Barnaby's way, and there's no taking it back. Once it's heard the end, then it's heard it.",
      "Listen to that!\n\nNo, have a proper listen. There isn't anything. I've not heard nothing since I was nineteen! There's a bird. There's somebody's shutters.\n\nIt went right round my feet, before it left. It was as warm as a bath. I said, 'You're very welcome.'\n\nAll of those ships are just sitting there on the sand. There's a rowboat, a little one, and there's a boy getting out of it. He's got flowers. Oh, somebody go and fetch my sister.",
      T, requires_quests=["wav_what_it_wants"], excludes_quests=["wav_give_it_a_part"], nxt="wav_late"),
    Q("wav_give_it_a_part", "Give It a Part", BARNABY, "Second Fiddle", 37, 39,
      "I don't want it to go. There, I've said it. I was born under that thing. I've played to it every day of my life, and I've never had an audience like it, and I don't believe that anybody has. She's right that it can't be left hanging. But if you've got a friend who comes to hear you every single night, then you don't play him the end and shut the door. You hand him something, and you say, 'Come in on the four.' "
      "It's got the lungs for it. I've got a bit of the bass that wants somebody very large. I'd need some big hollow driftwood, for it to blow across, and I'd need those jellies out of the pipes. Then it can hold itself up, and we could all get some sleep.",
      [gather("wood_driftwood_stump", 5), kill("Jelly Going Nowhere", 6, zone=U)],
      "It's this or Elspeth's way, and there's no doing the both. If it's in the band then it's in the band.",
      "Did you feel that? It came up through your boots! That was the sea, that was! It came in on the four!\n\nIt's flat, mind you. It's a good bit flat. I'm not going to be the one who tells it.\n\nElspeth's put her fiddle down. She's put it right down, in the case, and she's shut the lid, and the tune's still going. She looked at it for a while, and then she went and lay down on the grass, and she's snoring.\n\nIt's gone and put one of the boats down on the sand, look. It did it ever so gently. There's a boy getting out of it.",
      T, requires_quests=["wav_what_it_wants"], excludes_quests=["wav_play_the_end"], nxt="wav_late"),
    Q("wav_late", "Late", ISLA, "Bride's", 37, 39,
      "Is it true? Don't tell me if it isn't. I can see a boat from here, and I can see somebody's got his trousers rolled up. I was to be married at noon. He'd gone across to the point, to get me some flowers, because I'd said that I didn't want any, and he knew me better than that. He was rowing back when it came. I've sat at this window for sixty years, and I could see him up there. He was looking over his shoulder. "
      "He's still twenty-two, and I'm eighty-one. I've got a hip, and I've got a cat. I never married anybody else, I couldn't very well, with him looking. He's going to come up that path in about two minutes. What on earth do I say to him?",
      [ask("late")],
      "You'll have to be quick. He's stopped to put his boots on. He's always been so slow with his boots.",
      "He only laughed! He stood there on my step, and he'd got his mouth open, and I had my hands on my hips, and I said, 'You're late.' And he laughed until he had to hold on to the door.\n\nThen he looked at me properly. He didn't say anything about it. He held out the flowers. They were still wet.\n\nWe're not daft. He's a boy, and he's got his whole life. But we've told Elspeth to get that fiddle out again. I've got one good hip, and I was promised a dance.",
      T, nxt="wav_five_beats"),
    Q("wav_five_beats", "A Drum Part for Krug", TIKK, "Spoon-Player's", 37, 39,
      "I've been on the spoons for twenty-two years, and I'm the only goblin in the band. I've been a bit lost since it all got sorted. I keep on waking up for my shift. So I thought that I'd write it out. I've done the drum part, on some proper paper. It's a good part. It shouldn't be left in a drawer, look what happens. There's an orc in Hammerfall, over in Arathi, and he drums for the garrison. "
      "I heard him from the top of the wave, when the wind was right. He's only ever got the two tunes. He's got three beats for drill, and he's got five for a war. Somebody ought to give the man something that he can dance to.",
      [deliver("wavq_drum_part", "Take the drum part to Drummer Krug, in Hammerfall")],
      "It's easy enough, it's only that you can't stop. Tell him that. No, tell him that he's allowed to stop.",
      "This is for me? It goes 'boom', and it goes 'ticka', and then there's a gap. What do I do in the gap?\n\nYou just wait? Is that all? I've never had a gap.\n\nLet me try it, very quietly. If I get to five then the whole garrison will be over that wall with an axe.\n\nHo, did you see him? That was the quartermaster. His foot went.\n\nIt says something at the bottom, in different ink. It says, 'This one has got an end.'",
      T, turn_in_npc_id="hmf_tf_muster_drummer", grant_items=carry("wavq_drum_part", "Drum Part, With an End", "It's four pages, and the last one's got a double line at the bottom of it.")),
    # ================================================================ Friday
    Q("wav_cover_for_me", "Cover for Me", TIKK, "Relief Drummer's", 34, 37,
      "Hey, you've got hands! How are you with a spoon? I've got the spoons, and I've got the big drum, and I've got a bucket, and I've got to get from the one to the other of them before it goes round again. I've not had a sit-down since Thursday. I'm going to shut my eyes for one verse. It's only the one. "
      "You do the drum, and you do the bench, and then it's the bucket, and it finishes off on the door of the boat shed, because it's got a good knock on it. If you miss one then don't look up. If you do look up, then smile.",
      [steps([(111, 103, "You hit the drum. It's got a dent in it, just where you'd hit it. You don't look up."), (104, 110, "You go along the back of the bench with two spoons. Somebody's worn a groove in it. A woman goes past with her shopping, and she's walking in time, and she doesn't know that she is."), (92, 107, "It's a bucket. It goes 'tock'. There's a drip that lands in it, right after you, and it's on the beat."), (120, 103, "You knock on the door of the boat shed, twice, and somebody inside says 'Come in!' They must've said it every five minutes for twenty years.")],
             "Play Tikk's part: the drum, the bench, the bucket and the boat shed door, in that order", T, wrong="You've come in at the wrong place. Everybody's looking at you, and so's something else. Start again on the drum!", r=2)],
      "It goes 'boom, ticka, tock, knock-knock'. You can't go wrong. I mean that you mustn't.",
      "Is it over? Is it still up there? Oh, thank goodness.\n\nI had a dream! I haven't had one of those in years. I was on a beach, and there wasn't anything over it. There was just this big empty blue. I didn't like it at all.\n\nYou rushed the bucket a bit. It didn't mind. I think that it quite likes it when there's somebody new.",
      T),
    Q("wav_green_windows", "All the Windows Are Green", ALFIE, "Window-Cleaner's", 34, 37,
      "I do all of the windows in Friday, and I do them on a Friday, and it's always Friday, so you can see how I'm fixed. It's the light, you see. It comes down through that lot, and everything goes a bit green. People think that it's dirt. I've been up a ladder all of my life, trying to get the green off. And now there's drips! They come off the front of it, and they don't soak in like a decent drip. They get up. "
      "There was one on Mrs. Bass's kitchen window with its hands round its face, looking in. There's a lot of drips about up at the High Green. I've only got the one cloth.",
      [kill("Drip Off the Wave", 7, zone=T)],
      "You want to go in little circles, and don't forget the corners. It works on glass, anyhow.",
      "That's a proper job. Do you know what one of them had in it? It had a little tiny shrimp. I've put him in a jam jar. He's looking at the green, and he thinks it's great.\n\nI had a thought, when I was up there. I've never seen one of these windows clean. I wouldn't know if I had.\n\nI might leave it for a week. I'll just let them all be green. I'll see if anybody says anything.",
      T),
    Q("wav_off_the_lead", "Off the Lead", HORTENSE, "Mayoral", 35, 37,
      "I'm the Mayor of Friday, and I'm perfectly aware that there's a drip. I've known since the Tuesday. Everybody's been so careful not to tell me, and I didn't like to spoil it. What I don't know is what to do about the dogs. They're coming in along the Low Green in packs. They're half fish, and they've got gold collars on, so they're somebody's. I had one sit down on my foot. It weighed as much as a pony, and then it ate my hat. "
      "I think that they run along in front of a big sea, as they do with a coach. They've got tired of waiting. I need those hounds off the beach, and I'd like the collars, so that we can write to the owner.",
      [kill("Tide-Hound Off the Lead", 6, zone=T), fetch("wavq_collar", 4)],
      "They don't sit. I've tried it in my mayoral voice.",
      "There's an address on it. It only says 'The Sea'. Well, that isn't a great deal of help.\n\nI'm going to hang them up on the pier, all in a row, where it can see them. If somebody had found my dogs then I'd want to know that they'd been looked after.\n\nThere's one that you missed. It's a very small one. It's under my desk. I haven't told anybody, and I'd be obliged if you wouldn't.",
      T),
    Q("wav_sixty_years_of_soup", "Something With a Bit of Green", WILMA, "Bass's", 34, 37,
      "I do a dinner for the band. There's always somebody coming on, and there's always somebody going off, so it's got to be one pot, and it's got to be there. I've not let it go cold since I took it over from my mother. It wants kelp in it, or they get cramp in the fingers. We used to just pick it up off the beach. There's no tide now, so nothing comes in, and it's all got to be fetched. "
      "There's strangle kelp growing, along the shallow edge, and there's more up in the wave. I'd need about five good handfuls. You'll know it because it holds your hand back.",
      [gather("herb_stranglekelp", 5)],
      "Shake it out before you bring it in the house. There's always somebody living in it.",
      "That's the stuff. You give it a good twist, and in it goes. Do you see how they come over? They don't stop playing, they just sort of lean.\n\nI put a bowl out, every night, at the end of the pier. I know it's silly. It's been stood out there for sixty years, and nobody's ever offered it so much as a biscuit.\n\nIt was empty this morning. It'll have been a gull. The bowl had been washed.",
      T),
    Q("wav_plugs", "I Didn't Ask What They Were For", NIBS, "Fathom's", 35, 37,
      "I've got something to say, and I'd like you not to shout. I sell earplugs. It's a fair trade! There's one tune, and it's been on for sixty years, and people get a baby off to sleep with them. So a man came in, and he bought two hundred pairs, and he paid in gold. I didn't ask. I was so pleased. I bought myself a coat. And then there were these wreckers all along the Low Green, and they can't hear a thing you say to them. "
      "I've got a horrible feeling that I've gone and killed everybody. I've got the gold here, and I can't spend it. Would you get them back? You'll have to hit them. They won't hear you ask.",
      [kill("Hush-Boy Wrecker", 7, zone=T), fetch("wavq_plug", 4)],
      "They've got a little 'N' on. I was so proud of that.",
      "Those are mine. I made them by hand, with real wax. They're the best that I ever did.\n\nI'm going to melt them all down. I'm going to make candles, and there'll be one in every window. I'll do it for nothing. You can tell that I'm upset.\n\nI went and stood outside, last night. I took my own pair out. I've had them in since I got here. I'd never heard it, you know. It's really pretty.",
      T, nxt="wav_quiet_jack"),
    Q("wav_quiet_jack", "Quiet Jack", ODO, "Pier-Master's", 36, 37,
      "I saw who bought them. I was sat on this bollard. He's called Quiet Jack Tarry, and he's the head of the Hush Boys, and he's never raised his voice in his life. He came down here one night and he stood next to me, and he looked up at it, and he said, 'There's a hundred thousand gold in that.' He said it like you'd say that it was a nice evening. I said, 'There's four hundred people under it.' He said, 'Yes.' "
      "He's in the Low Green, with a few of his wreckers round him. He's waiting for it to get dark. I'm sixty-eight, and I've got a boathook. I was going to go myself.",
      [kill("Quiet Jack Tarry", 1, zone=T), kill("Hush-Boy Wrecker", 3, zone=T)],
      "He'll talk to you very nicely. You're not to listen to him.",
      "Did he say anything, at the end? No, I don't suppose so. It isn't his way.\n\nI'll tell you what I keep on thinking about. He'd taken his plugs out. He'd come down here without them in, that night, and he stood here for a good twenty minutes. I thought, 'He's working something out.' But he was tapping his foot.\n\nYou'd think that it'd be enough, wouldn't you? You'd think that you'd only have to hear it.",
      T),
    Q("wav_old_thump", "In Four", TIKK, "Drumskin", 34, 36,
      "There's somebody else on the drums. I'm not being funny. There's a cave over in the west of the Low Green, and the sea gets in under the floor of it and goes 'boom', and there's a big old crab in there who's called Old Thump. He was a good lad. He kept time for us. I'd be flagging, about four in the morning, and I'd hear him, 'boom, boom', under the floor, and I'd pick it up again. He's gone wrong. It'll be all the leaning. "
      "He's got faster, and he's got louder, and he's got a whole gang of crabs on the off-beat, and the band's all over the place. If he's got it going at that speed then somebody's going to drop a note.",
      [boss("Old Thump, Who Keeps Time", D), kill("Crab on the Off-Beat", 5, zone=D)],
      "Go in on the beat, and I'm being serious. He'll get you if you come in between.",
      "Can you hear that? It's lovely and slow. We're all back together. Barnaby's got his eyes shut.\n\nYou found what? You found two sticks, and they're as long as a boat, and they're lying across the floor of it? He never used those. He couldn't have picked them up.\n\nThen whose are they?\n\nI wish that you hadn't told me that. I was going to have a nap.",
      T),
    Q("wav_front_row", "The Front Row", KIT, "Diver's", 35, 37,
      "I go under for clams, off the Low Green. It's all nice and shallow. There's an old ray who comes in. He's gold, and he's as big as a mainsail, and he's come in every evening for as long as I've been diving. He lies down on the bottom, right by the pier, and he puts his wings flat, and he listens. He's got the best seat in the house. I've gone and lain down next to him, before now. But he's felt the big one move. "
      "He's trying to keep us all out from under it, I think. He's taken the bottom out of four boats, and he's got the crabs worked up. I had to swim for it. I've known him for thirty years.",
      [kill("The Ray Who Came to Listen", 1, zone=T), kill("Crab in Three-Four Time", 5, zone=T)],
      "Watch his tail. I'm sorry to ask you. I'd rather that it was quick.",
      "He's gone, then. I'll take him out to the deep part myself.\n\nThere's a place on the bottom there where the sand's all smooth. It's the shape of him. It's thirty years deep.\n\nI had a word with the band. They're going to do the slow bit twice tonight. That was the bit where he'd put his wings down.",
      T),
    Q("wav_ask_it_nicely", "Has Anybody Asked It?", MAREN, "Sister Maren's", 35, 38,
      "I'm sent here from Southshore. I was only to stay for a month, and see if it was a miracle. That's eleven years ago. I write to them every spring, and I say 'I'm still looking into it.' I pray for the people, and I pray for the sailors. Last night I thought, 'Nobody's ever prayed for the wave.' So I've written it a letter. I don't suppose that it can read. "
      "There's a lady on the Shoulder, up near the top, and she's a doctor of fish. She's come from Earth, and she's got some way of putting a noise in the water. She could read it out. I've kept it short.",
      [deliver("wavq_letter", "Take the letter to Dr. Amara Diallo, on the Shoulder of the Standing Sea")],
      "It isn't sealed. You can look, if you want to. It's nothing that I'm ashamed of.",
      "Someone's written it a letter? I've been here for eight months, and I've measured its salt, and I've measured its temperature, and I never thought to introduce myself.\n\nIt says, 'Dear friend, are you all right?' That's all that it says.\n\nI'll put it through the hydrophone. It'll go out very low, so you won't hear it. It'll take about an hour to say.\n\nI've been doing this job for twenty years. I think that's the best question I've ever been handed.",
      T, turn_in_npc_id=AMARA, grant_items=carry("wavq_letter", "Letter to a Wave", "It's got a small cross at the bottom of it, and a drawing of a fish.")),
    Q("wav_looking_back", "Looking Over His Shoulder", ISLA, "Miss Rook's", 35, 38,
      "I'm the sister. You'll have heard about the wedding, they tell everybody. It was mine. Nobody ever says that, they all go a bit quiet. You see up there, where it curls over? You look along my finger. There's a rowboat, and there's a boy in it, and he's looking over his shoulder, and that's my Tam. I've got a telescope, but it's no good, my eyes have gone. I can't see his face any more. "
      "I can only see that there's somebody there. Would you go up to him? You'd have to go right along the top, to the Fingers, that's what we call the end of it. I'd just like to know that he's still all right.",
      [steps([(84, 38, "You can see right down through it from here. There's the pier, and there's the village, and there's a very small house by itself, and somebody's in the window."), (66, 46, "There's something in the ice-green in front of you. It's a flower. It's a yellow one. There's another a bit further on, as though he'd dropped them."), (58, 62, "He's about a foot down. He's got his sleeves rolled up, and he's got freckles, and he's looking back at the shore. He isn't frightened. He's got a great big smile on. He's seen somebody come out of her door.")],
             "Go along the top of the Standing Sea to the Fingers, and find Tam", U, wrong="You can't see him from here. Go back to where the Curl begins, and follow the edge along.")],
      "He'll have a blue shirt on. It wants ironing. I'd told him.",
      "He was smiling?\n\nI came out, you see. I'd heard the band start up, and I thought that I'd missed it. I ran out with one shoe on. I've always wondered if he saw me.\n\nSixty years, I've thought that he was looking at the wave.\n\nThank you. I'm going to sit here for a little while, if you don't mind. You can help yourself to a biscuit.",
      T),
    Q("wav_through_the_glass", "Through the Big Glass", CECILY, "Lens-Grinder's", 34, 37,
      "I grind lenses. I've got the best glass on the coast, and it's pointed up at that, and I've been counting what's in it. There's forty ships, and there's nine hundred and four herring. There's a piano. I had it all in a ledger, and I'd check it off, every night, like somebody counting the spoons. It all came out wrong on the Wednesday. I got nine hundred and three. I counted four times. "
      "If there's one herring that's got loose then it's started to melt. Britta won't believe me unless she's got the numbers. Here's the ledger. Ask her to look at row nineteen.",
      [deliver("wavq_ledger", "Take the herring ledger up to Britta Holm, at Dry Dock on the Standing Sea")],
      "Don't get it wet. I know what I've just said, but try.",
      "Did she say row nineteen? That'd be about here. I've got a barrel standing on row nineteen.\n\nAh, well, now you mention it. There was a herring, on Wednesday, and he was lying on my deck, flapping. I thought that he'd been dropped by a gull. I had him for my breakfast.\n\nI'll have to write to her, won't I? 'Dear Cecily, it's nine hundred and three.' I feel terrible.\n\nHe was very fresh, for sixty years old.",
      T, turn_in_npc_id=BRITTA, grant_items=carry("wavq_ledger", "Ledger of Everything in It", "There's a tick next to every herring. She's given the most of them names.")),
    Q("wav_wood_that_floats", "Wood That's Been Somewhere", ANGUS, "Kell's", 34, 37,
      "I mend the instruments. It isn't what I was trained for, I was a netsmith, but you'll not find a dwarf who can't glue. There's been nine fiddles. They wear through. That one that she's got has had four new necks and five new fronts, and she still says that it's the same one. I need some wood for the next. It can't be any old wood, it's got to be driftwood, it's got to have been in the salt, and been knocked about. "
      "New timber hasn't got anything to say. There's some on the shore, and there's a good deal more frozen in up there. Bring me five decent pieces, and I'll see what sings.",
      [gather("wood_driftwood_stump", 5)],
      "Knock on it first. If it sounds like a door then it's no good to me.",
      "Hold that one up to your ear. No, tap it. There, that's a G.\n\nThis bit's off a ship. It's got a name on it, look, it's got half of a name. I'll have that on the inside, where she can't see it. They've all got something on the inside. The last one had a letter in.\n\nShe thinks that she's got me fooled. She plays the last eleven bars on it, at night, with no bow. I can tell by the wear.",
      T),
    # ================================================================ the Standing Sea
    Q("wav_turning_left", "What Woke Up First", AMARA, "Dr. Diallo's", 37, 39,
      "I'm a marine biologist. I'm from Dakar, and I was on a boat, and I'd put a camera in the water, and I looked up and the boat had gone and I had the camera. So I kept on working. I didn't know what else to do. This is the most extraordinary sample that anybody's ever had. It's a whole sea, and you can walk about in it. And it's waking up from the bottom. Everything in the deep part went first. "
      "There are eels down the middle of it, where it's nearly black, and they've bitten through two of my cables. I need the deep part cleared before I can put another one down. I want to know what it's listening to when we're not playing.",
      [kill("Eel in the Deep Part", 7, zone=U)],
      "They come at you from underneath. You'll see the blue first, so look at your feet.",
      "The cable's down! Put this against your ear. You have to wait.\n\nDo you hear it? That's the band. That's them, from half a mile down. It's so faint, and it's so low, and under that there's something else, it's going along with it. It's half a beat behind.\n\nIt isn't only listening. It's been humming.\n\nI'm sorry about this. I'll be all right in a minute. I've just been a very long way from home, and I think that's the friendliest thing I've ever heard.",
      U),
    Q("wav_got_a_tune_in_him", "Got a Tune in Him", OAKUM, "Bellows-Mender's", 36, 38,
      "There was a ship's band on the *Merry Widow*. I've found the drum, and I've found the trumpet. I've not found the squeezebox. I know where it is, because I can hear it. There's a cave on the Back of It, and there's an eel in there, and he's swallowed it. He can't breathe in without it playing. The poor devil's been doing one long chord since Wednesday, and he's gone off his head with it, and I don't wonder. "
      "There's a lot of jellies in there who've picked it up from him, and they're all wheezing. Barnaby's been on the same box for forty years, and it's more patch than box. He'd give his teeth for that one.",
      [boss("The Eel With a Tune in Him", X), kill("Jelly With a Wheeze", 5, zone=X)],
      "If he goes quiet then he's breathing in. That'd be the time to duck.",
      "It isn't even scratched. It's got mother of pearl on the buttons. You can still get a tune out of it, only you've got to not mind the smell.\n\nIt's got a strap with a name on, and it says 'Tull'. The Captain must have played it himself.\n\nThat's a thing to know about a man, isn't it? I've only ever thought about him with his arm up. I'd never thought about what he did with it on a Sunday.",
      U),
    Q("wav_best_one", "The Best One There's Ever Been", KALEO, "Wave-Rider's", 36, 39,
      "Hey, come and look at this! No, stand here, stand where I'm standing. I'm from Makaha, on Oahu, and I've been out there in the dark, before anybody, every day since I was nine. You wait for one. You wait for your whole life. And I walked out of some trees over there, with my board under my arm, and there it was. It's got to be two hundred feet. It's glass, it's perfect, there's nobody on it. "
      "And it isn't moving! I've been up here for five months, man. I just sit in the pocket. I've worked out the line, though. Walk it with me. If it ever goes, I want somebody to know how it should've been done.",
      [steps([(150, 42, "This is the takeoff. You're looking straight down it. He says that you'd have about a second, and that you mustn't think."), (182, 62, "You'd be here before you knew it. He says to get low, and put your hand out, and just touch the wall. You put your hand out. It's cold, and it's humming."), (196, 98, "This is the bottom turn. He's stopped talking. He's got his eyes shut, and he's leaning."), (180, 146, "It opens out here. There's nothing to do but stand up, he says, and look back at it. So you do. It goes up, and up, and there's a green light coming through.")],
             "Walk Kaleo's line down the face, from the top of the Curl to the Long Swell", U, wrong="You've dropped in too late! You've got to start it from the top.")],
      "Knees bent, eyes up. And you don't turn your back on her, even when she's standing still.",
      "You felt it at the turn, didn't you? I saw your shoulders go.\n\nMy grandmother used to say that you don't ride it. You ask if you can go along. I never got that, I was a kid, I only wanted to go fast. I've been sitting up here for five months with one that's stopped, and I've been asking.\n\nI don't think that I'm going to ride her. I had the best one there's ever been, and I got to know her instead. Nobody at home's going to believe that.",
      U),
    Q("wav_nearly_out", "Nearly Out", MORAG, "Sill's", 38, 39,
      "I'm over from the Arathi side. I was told that there was a sea here with nine hundred herring in it, and none of them could swim off. I thought, 'Well, that's the job for me.' They don't bite! Of course they don't bite. I've been sat here for a week, with a worm on a string. There's a hammerhead, just there. He'd got his nose right out of the front of it when it stopped. It was one more flick and he'd have been away. "
      "He's had sixty years to think about that. He's out now, and he's got a grudge, and he's got all of the sharks behind him. He had my stool. I was on it.",
      [kill("The Hammerhead Who Was Nearly Out", 1, zone=U), kill("Shark, Turning Left", 4, zone=U)],
      "He's got a hook in him already, and it isn't one of mine. I wouldn't bother with a rod.",
      "He's a fine big lad. I'll not eat him. It doesn't seem right, when he was so close.\n\nI took him along to the edge, with a rope. It's a long way down, and there's proper sea at the bottom of it. I gave him a shove. I thought, 'There you go, that's the last flick.'\n\nI've had a bite, by the way! It was a herring. I threw him back. Then I felt daft, because he only bounced.",
      U),
    Q("wav_only_a_swell", "It's Only a Swell", OAKUM, "Crow's Nest", 37, 39,
      "I've got a list of the men who were on those ships, and I'm trying to get them all home. The sailors have come loose. They've got one foot up on the rail, ready to jump, and the rail's gone, and they'll take a swing at anybody who tries to help. I need their buttons, there's a different one for each ship. And there's one man that I want in particular. He was the lookout. He was up the mast of the *Merry Widow* with a glass. "
      "They called up to him, 'What's that?' and he said, 'It's only a swell.' He's been saying it ever since. You can hear him, up round the Back of It. He's very angry with anybody who looks behind him.",
      [kill("The Lookout Who Said It Was a Swell", 1, zone=U), kill("Sailor With His Foot on the Rail", 6, zone=U), fetch("wavq_button", 4)],
      "You'll want to tell him that it wasn't his fault. He won't have it. I'd still say it.",
      "That's four ships that I can cross off. I'll send the buttons on. Somebody will know them, there'll be a granddaughter somewhere with one in a box.\n\nI've been thinking about that lookout. I'd have said the same. You see something like that, and you say, 'It's only a swell,' because the other thing's too big to fit in your mouth.\n\nI've put him down as 'Lost at Sea'. I nearly put 'Asleep on Watch'. I'm glad that I thought about it.",
      U),
    Q("wav_his_side", "Mr. Orrin's Side", "item:wavq_seat", "Wedding Guest's", 36, 39,
      "It's a place card, and it's for a wedding. It's been folded once and it's been put away carefully, by somebody who'd been invited, and who'd put on a clean shirt, and who was going to be late. It says 'Mr. Orrin's Side' on it. There's a ring on the back where he'd stood his mug. "
      "There's an old woman who lives by herself, on the High Green, in the shade. It was her wedding. She'd want to know that they were on their way, and she'd want to know that they hadn't forgotten.",
      [deliver("wavq_seat", "Take the place card to Isla Rook, at the High Green under the wave")],
      "You put it in your own top pocket. It's still a bit damp.",
      "That's my writing! I did forty of those. I did them at that table, and I got ink on the cat.\n\nI thought that nobody'd come from his side. I'd looked down the aisle, before I went to put my dress on, and there were twenty empty chairs. I was so cross with him. I thought, 'He's not told them.'\n\nThey were coming. They were all on the boat. Of course they were, he'd have gone round every one of them and knocked.\n\nI'll put this back where it goes. I kept the chairs.",
      U, turn_in_npc_id=ISLA),
]
