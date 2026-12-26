"""The Wishing Well's quests, talks and scripted fights (docs/wishing_well_brief.md). Read by tools/wishing_well_data.py; half of them have something to kill or gather in them."""
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss, carry, deliver, gather

T, U, DN, BK, CK = "sunken_queen", "falling_star", "unanswered", "frogs_well", "birthday_table"
(SILAS, HAGGLE, GRUFF, PHILIPPA, BERTRAM, WILMOT, POSY, FLORA, CRUMB, DOT, NORA) = ("wsh_innkeeper", "wsh_shop", "wsh_smith", "wsh_warden", "wsh_clerk", "wsh_sorter", "wsh_young", "wsh_cook", "wsh_small", "wsh_bell", "wsh_no")
JEM, ADA, NUMIS, LINUS, MABEL = "wsh_rope", "wsh_nose", "wsh_date", "wsh_crown", "wsh_letters"
LULL, HARRIET, DOMINIC, KWABENA, ENID = "wsh_keeper", "wsh_nurse", "wsh_sorry", "wsh_astro", "wsh_cake"

STARTER_DROPS = {"Wants His Penny Back": [("wshq_iou", "Very Old Penny, With a Hole in It", "Somebody's made the hole with a nail. There's a bit of blue wool still through it.", 0.25)]}
STARTER_IDS = {"wshq_iou": "wsh_blue_wool"}
FETCH_DROPS = {
    "Wants His Penny Back": [("wshq_sack", "Sack of Other People's Pennies", "They've all been wished on. You can feel them, all pulling in different directions.")],
    "Nearly a Pony": [("wshq_ribbon", "Ribbon Meant for a Pony", "It's pink, and it's been tied in the best bow that anybody could manage.")],
    "Hired to Fetch It Back": [("wshq_bill", "Bill for One Wish, Returned", "It's got a stamp on it, and the stamp says 'UNSATISFACTORY'.")],
    "Said It in Anger": [("wshq_word", "Word That Somebody Didn't Mean", "It's still hot. You'd better not read it out.")],
}
CALLED = {"Nearly a Pony": "ponies", "Wish That It'd Stop Raining": "rain", "Wish to Be a Bit Taller": "tall ones", "Wants His Penny Back": "take-backs", "Green on the Copper": "green", "The Wish for a Million Gold": "Million", "Longshanks Grubb": "Grubb",
          "Said It in Anger": "angry ones", "Wish That Nobody Heard": "quiet ones", "Spark Off the Tail": "sparks", "Moth, Following a Star": "moths", "Hired to Fetch It Back": "fetchers", "The Wish That Everybody'd Be Quiet": "Quiet", "The First Star Tonight": "First Star",
          "Lamp-Moth": "moths", "Dust of an Old Wish": "dust", "Half a Wish": "half", "Second Thought": "second thoughts", "Wish That Wants to Go": "wishes", "The Pony That Got Too Big": "pony", "The Small Print": "Small Print", "The Wish to Be Left Alone": "Left Alone",
          "The Wish With No Penny": "no penny", "Tadpole With Prospects": "tadpoles", "Rust on the Hoop": "rust", "The Frog, Not a Prince": "frog", "Crumb, Getting Ideas": "crumbs", "Candle, Sulking": "candles", "The Candle That Won't Go Out": "candle"}

FIGHTS = {
    "wsh_a_turn_each": dict(zone="The Sunken Queen", at=[120, 112], radius=5, level=24, waves=[["Wants His Penny Back", "Wants His Penny Back"], ["Wants His Penny Back", "Wish to Be a Bit Taller", "Wish to Be a Bit Taller"], ["Wants His Penny Back", "Wants His Penny Back", "Longshanks Grubb"]], where="the middle of Ha'penny",
                            intro="They've made a line. It goes twice round the well. They're all holding a penny, and most of them have never held one that was theirs. There are ladders coming down out of the dark behind them.", between=["Philippa's gone first, because nobody else would. She shuts her eyes. There's a plink. \"Who's next, then?\" she says, and her voice goes.", "It's Bertram, and he's got it written down. He looks at it, and he folds it up, and he says something else. There's a man coming over the rim with a sack."],
                            won="The last one in the line's Auntie No. She stands there for so long that somebody goes to get her a chair. She holds the penny up to her mouth, and she whispers something to it, and she lets go.\n\nThere's a plink. She looks at all of them. \"Well,\" she says. \"I've said yes.\""),
}

TOPICS = {
    "wsh_who_was_it": {
        "clerk": ("\"Was it Bertram?\"", "Him? I asked him. He went red, and he said that he'd once thought about wishing for a stapler. He's thought about it for eleven years. He's never said it."),
        "outside": ("\"It's come from outside. Somebody up there forgot the penny.\"", "You can't forget it. It's the penny that makes it fall. If you say it with no penny, then it stays where it's said.\n\nSo it was said down here."),
        "all": ("\"It's the same few words in every one of them. I think that it was all of you.\"", "All of us?\n\nI'll show you something. I've got a book here. I put down everything that I say no to. I've got a page for each of us, in the back, for the things that we've nearly said. There's 'I'd like to see the sea.' There's 'I'd like to be asked.' I never told them that I'd heard.\n\nIt was the night that the bell was broken. There wasn't a plink from dusk until dawn. It was so quiet. I expect that we all lay there, and we all thought it.\n\nWe'd thought, 'I wish it was my turn.'"),
        "you": ("\"Was it you?\"", "Do you know, I've never been asked that. It's always me who does the asking.\n\nNo. I don't think so. I'd have said no."),
    },
    "wsh_dear_mrs_pike": {
        "sorry": ("\"Dear Mrs. Pike, I'm sorry, but no.\"", "That's what I've got. I've had that for a fortnight. It's true, and it's short, and it's horrible."),
        "can": ("\"Tell her what you can do, and not what you can't.\"", "I can't give her him back. Nobody can.\n\nBut there's his coat. It's in the hall, where he hung it. She says so. She says that it's stopped smelling of him. I could do that! That's only a small one. I could make it so that it smells of pipe, and rain, and dog, and it'll never wear off.\n\n'Dear Mrs. Pike. Go and stand in the hall.'\n\nOh, that's very good. That isn't a no at all."),
        "nothing": ("\"Don't write back.\"", "I've got a drawer of those. I can hear it at night."),
        "lie": ("\"Tell her yes, and hope.\"", "We did that once. It's why there's a rule."),
    },
    "wsh_his_penny": {
        "keep": ("\"It's yours. Take it home.\"", "And do what with it? It'd be a penny. I'd buy a bun."),
        "again": ("\"What did you wish for, when you threw it?\"", "I was nine. I wished that my dad would stop shouting. And he did. He stopped that same night. He'd gone.\n\nI've been angry with that penny for thirty years. I've come all of this way to get it back, so that it never happened.\n\nHe wasn't shouting, though, was he? In the end? He'd gone off, and it was quiet, and my mum sang in the kitchen. I'd forgotten that. She'd never used to sing.\n\nI think that I got what I asked for. I don't think I'd ever looked at it."),
        "hit": ("\"You ought to be ashamed of yourself.\"", "I've got that one already, thanks."),
        "spend": ("\"Sell it to Haggle.\"", "He'd give me half."),
    },
}

QUESTS = [
    # ================================================================ nothing's coming out
    Q("wsh_mind_your_head", "Mind Your Head", JEM, "Rope-Hand's", 20, 22,
      "Did you come down on the rope, or did you come down off it? It doesn't matter, you're here now. This is the bottom of the well, and I don't mean of *a* well. It's all of them. Wherever there's somebody leaning over with a penny and their eyes shut, it lands here, and we do what we can. There's about four hundred a day. At any rate, there was. I send them along in a basket, and nobody's sent the basket back. "
      "It's been a month. There's a heap of them there now, and they've started moving about. Would you take this lot up to the Wishwarden, and ask her where my basket is?",
      [deliver("wshq_basket", "Take the morning's wishes to Wishwarden Philippa Groat, in Ha'penny")],
      "Don't read them on the way. It isn't rude, it's only that it's very hard to stop.",
      "It's another basket. Put it with the others. That's yesterday's, that you're standing on.\n\nWe aren't granting, because we can't. You go through it all, just the same as always, and you say the words, and nothing comes out at the end. It's like turning a tap. It's the same for the big ones and the little ones. There's a man in Tirisfal who only wanted a dry sock.\n\nWe've never been stopped before. There's been a well for as long as there's been anybody to be thirsty.",
      T, turn_in_npc_id=PHILIPPA, nxt="wsh_nearly_a_pony", grant_items=carry("wshq_basket", "Basket of This Morning's Wishes", "They rustle. One of them giggles.")),
    Q("wsh_nearly_a_pony", "Nearly a Pony", PHILIPPA, "Pony-Catcher's", 21, 23,
      "It's mostly ponies. I don't know what we'd do without them, it's six in ten. We make it up out of what we've got, and it goes back up the rope, and somebody finds it in the garden. Well, they're half made, and they're stuck here. We were a bit short of legs. They've got out, and they're all over the good grass, and they peck. And there's a cloud for every person who ever wanted the rain to stop. "
      "It's got to go somewhere, you see, and it's come here. I can't hear myself think. If you'd clear the ponies and some of that rain, then we can get to the door, and we can see what's wrong.",
      [kill("Nearly a Pony", 6, zone=T), kill("Wish That It'd Stop Raining", 4, zone=T)],
      "Don't say that they aren't ponies. They've been told that they are, and they're trying very hard.",
      "That's much better. I've found the floor.\n\nI've had a look in the pipes. It isn't blocked with rubbish. It's a wish. It's come down in the night, and it's gone straight past us, and it's lodged itself up on the star, and it's bigger than all of the others put together.\n\nHere's the thing, though. I've been through every penny that's come in since the spring, and I've matched them up. There isn't one for it.",
      T, nxt="wsh_no_penny"),
    Q("wsh_no_penny", "No Penny", DOT, "Plink-Listener's", 20, 23,
      "I'm the listener! I sit up here, and I've got the best ears in the well, and when there's a plink I shout 'Got one!' I've not missed a penny in eleven years. So when she says that there's a wish that hasn't got one, then I know what she's thinking. She's thinking that I nodded off. Well, I never did! I wrote it all down. There was one night that the bell was broken, and there wasn't a plink all night, and I thought, 'That's odd.' "
      "I'd like you to go round my listening posts. There's four of them. You put your ear on the metal, and it remembers things. You tell me if there's a plink that I missed.",
      [steps([(110, 28, "You put your ear down on the pennies. There's a plink, and another plink, and somebody's voice says '...and a pony.' They're all very faint, and they're all there."), (196, 106, "There's a plink. It's a big one, that's a gold piece. There's a man's voice, and he says '...only this once.'"), (110, 184, "There's nothing for a long time. It must be that night. It's so quiet that you can hear people turning over in bed."), (24, 106, "It's still that night. There's no plink. There's something, though. It's a whisper, and it isn't coming down from the top. It's coming from the town.")],
             "Put your ear on the rim of the penny, at the north, the east, the south and the west", T, wrong="Dot said that you've got to go round it the same way as a clock, from the top, or it all comes out backward.")],
      "It's got to be your left ear. I can't tell you why. It's just better.",
      "It came from the town?\n\nI didn't miss one! There wasn't one! I told her!\n\nOh, but that's a lot worse. There's only the one rule. It's up over the door, and it's on all the mugs. 'You don't get one.' If somebody down here's gone and made a wish, then they'll be, well, I don't know. Nobody ever has.\n\nYou'd better see Auntie No. She'll know, because she always does.",
      T, nxt="wsh_who_was_it"),
    Q("wsh_who_was_it", "Who Was It?", NORA, "Refuser's", 20, 23,
      "Come and sit down. It's Nora, but they call me Auntie No. I do the noes. There are some that you can't grant, and there are some that you mustn't, and it's got to be somebody's job to write back. I've done it for forty-one years. I've got no friends to speak of. So, somebody's made a wish, have they, down here? I've been round and I've asked every single one of them. They looked me in the eye, and they said, 'Not me, Auntie.' And I'd know. I can always tell. "
      "None of them's lying. That's what's kept me up. You've been out there, and you've had your ear on it, and you've not got a favorite. Who do you think it was?",
      [ask("all")],
      "Think about it. There's a cup of tea in that, and I've not made one for anybody in years.",
      "We've all got to go to work in the morning, you see, and it's somebody else's birthday. It's always somebody else's birthday. You'd have to be made of wood.\n\nIt isn't anybody's fault, then. I'll have to write that down. I've not got a column for it.\n\nIt's gone up on the star. That's where they put the ones that can't be done. They'll have to be told what it is. They think it's just a big one.",
      T, nxt="wsh_up_to_the_star"),
    Q("wsh_up_to_the_star", "Where They Put Them", PHILIPPA, "Wishwarden's", 21, 23,
      "So it was us. I've been stood here for ten minutes with the kettle in my hand. I'd thought that it was only me. There's a star, and it fell in after somebody, a long time ago. They'd wished on it, and it'd taken it personally. We use it for the ones that we can't do anything with. There's a man called Josiah Lull who looks after it. He's very gentle. I've not been up there in years, because I don't like to see them. "
      "You go out by the Penny Shore, at the top of the island, and you'll come out at the end of the tail. Take him this. It's only a note. It says what it is, and it says that we're sorry.",
      [deliver("wshq_note", "Take Philippa's note to Keeper Josiah Lull, at Last Resort on the Falling Star")],
      "Follow the tail all the way down to the star. It'll be warm under your feet. Don't mind that.",
      "It's from her? She's got lovely handwriting. She's never written before.\n\nSo it was all of them.\n\nI did wonder. I sit with them, you know, all of the ones that didn't come true. I read them a story. They're mostly all right. And this one came down over the top of us, like a barn with its lights on, and I said, 'Who do you belong to?' It said, 'I don't know. Nobody would tell me.'",
      T, turn_in_npc_id=LULL, nxt="wsh_said_in_anger", grant_items=carry("wshq_note", "Philippa's Note", "She's started it five times. The first four say 'Dear Mr. Lull', and then there's a blot.")),
    Q("wsh_said_in_anger", "Said in Anger", LULL, "Story-Reader's", 22, 24,
      "They're not bad, any of them. You've got to know that, before you go hitting them. They're only what somebody wanted. But there's a kind that's said with the teeth shut. 'I wish you'd never been born.' 'I wish that you'd choke on it.' They never meant it, and they'd have it back if they could, and we'd never do one. They all came here, the angry ones, and I kept them in the high end, with a fence round. "
      "The big one's frightened them. They've come over the fence, and they're setting light to the quiet ones. I don't have it in me. I pick up the stick, and I end up asking them what's wrong.",
      [kill("Said It in Anger", 6, zone=U), fetch("wshq_word", 4)],
      "If one of them says something to you, it isn't about you. You've got to try and remember that.",
      "They've gone out. They go out like a match, don't they? It's always so quick, and then there's only the smell.\n\nThese are the words? I'll put them in the tin. I bury them, when there's a few. I say, 'He didn't mean it, love.' I don't know who I'm saying it to.\n\nThe others are coming back out. Look, there's one behind your leg.",
      U, nxt="wsh_fetchers"),
    Q("wsh_fetchers", "Unsatisfactory", LULL, "Fence-Mender's", 22, 25,
      "There's men here. I've been hoping that if I didn't look then they'd go away. They came down on ladders, from the top of a well in Booty Bay. There's a company, and it sends its fetchers. If you've made a wish, and you didn't care for how it came out, then you can pay these people and they'll fetch it back. Only they aren't fussy whose they fetch. They've got sacks. "
      "They go along the Low Tail, and they put the quiet ones in, and there's a machine up at the top that turns them back into pennies. They cry when you shake the sack. I can hear it from here.",
      [kill("Hired to Fetch It Back", 7, zone=U), fetch("wshq_bill", 4)],
      "You can hit those as hard as you like. I've had a think about it, and I don't mind at all.",
      "You've let them out. They've all come back, and they've got under my coat, the lot of them. Feel how warm that is!\n\nThey're saying something. They've been up there, by the big one, before they were taken. They say that it's got into the Unanswered. It's sat down right in the middle of it, and it's pulled all of the lamps in round itself.\n\nIt isn't a monster. It's only hiding. It thinks that it's done something wrong.",
      U, nxt="wsh_blown"),
    Q("wsh_blown", "The Unanswered", LULL, "Lamp-Reader's", 23, 25,
      "It's up on the north side of the crater. It's where we put the ones that can't be granted. It's a big stone hall, and there's a lamp for every one of them, and I used to go up and read them out. I can't get in now. There's things got loose since the big one did. There's a pony that we sent to somebody, and that was a mistake, and we've still got him. "
      "And there's the Small Print. That's a nasty piece of work. It got into a wish for a long life, and it's never been got out of it. There's one more, and it only wants to be Left Alone. It's put itself across the way up. I'd be obliged if you could manage all three.",
      [boss("The Pony That Got Too Big", DN), boss("The Small Print", DN), boss("The Wish to Be Left Alone", DN)],
      "You'll have to go carefully with the pony. He's got no idea how big he is.",
      "You got him to lie down? I've been trying to do that since I was a young man. There's a bow on him still. She'd have been so pleased, if he'd fitted in the garden.\n\nIt's quiet over there. I think that it knows you're coming. I think it's holding its breath.\n\nI can't tell you to be kind to it. I don't know if it'll let you. But I'd like it if you were the one who went, and not somebody with a sack.",
      U, nxt="wsh_the_middle"),
    Q("wsh_the_middle", "Right in the Middle", LULL, "Lamp-Parter's", 23, 25,
      "It's in the very middle, with the lamps all pulled in. That's four hundred people, that is, all wanting the one thing, on the one night, and not one of them brave enough to say it. It's got no penny, so it's never been let fall properly. It doesn't weigh anything, and it's the heaviest thing in the well. Nothing's ever going to get past it until it's been got out of there. "
      "It'll fight you. You would, if you'd been told since before you were born that there wasn't to be one of you. You get it to come out. I'll put the kettle on for the both of you.",
      [boss("The Wish With No Penny", DN)],
      "If you get the chance, then say 'It's all right.' I don't know if it helps. It's what I say.",
      "It came out on its own, at the end? It just let go?\n\nIt's here now. Did you not see? It's sat by the fire. It's got very small. It's about as big as a cat.\n\nI've asked it what it is, and it says the same thing, over and over. 'I wish it was my turn.' It's got everybody's voices in it. I can hear Philippa. I can hear that girl with the ears.\n\nI'm in there, too. I hadn't known.",
      U, nxt="wsh_whose_turn"),
    # ================================================================ the choice
    Q("wsh_whose_turn", "Whose Turn?", LULL, "Peacemaker's", 23, 25,
      "You'll have to go and tell them that it's safe. It's not going to block anything now. But you can't put it back. It's been wished, and somebody'll have to do something about it, that's the one thing that we're for. Philippa knows what she thinks. She sent word. And there's a young one down there, Posy, she's only been doing it a year, and she's got a different idea, and I think it's rather a good one. "
      "I'd not like to choose. I'm no good at it, I end up giving everybody a biscuit. You go and hear them both. Take it with you. It'd like to see the town.",
      [deliver("wshq_wish", "Carry the wish down to Posy Threepenny, in Ha'penny")],
      "It likes to be held against your chest. It's so that it can feel somebody walking.",
      "Is that it? Oh, it's *little*!\n\nIt's looking at me. It's got my nan's voice. She did this for sixty years, and she used to stand at that window on her birthday, and she never said a word, and I thought she was looking at the weather.\n\nEverybody's come out. Nobody's saying anything. Bertram's taken his glasses off.\n\nWe've got to do it properly. We've got to get it right. It's the only one that's ever been ours.",
      U, turn_in_npc_id=POSY, grant_items=carry("wshq_wish", "The Wish With No Penny", "It's warm, and it's about as big as a cat. It's gone to sleep.")),
    Q("wsh_a_turn_each_quest", "A Turn Each", PHILIPPA, "Ha'penny Bright", 23, 25,
      "I've been Wishwarden for thirty years, and I've said it every morning, over the door. 'You don't get one.' My mother said it before me. I never asked her why. I took it down last night. I got up on a chair, and I took it down, and there wasn't anything written on the back. There wasn't a reason. So we'll shut the well for one day. There's a sign up at the top. And everybody in this town's going to have a penny, and a turn. "
      "It won't be easy. It'll take all that we've got, and there's no granting for anybody else until it's done. And Longshanks Grubb's heard that we'll be standing in a line with our eyes shut, and he's coming with his ladders and his take-backs. I want you to stand by the well.",
      [stand("wsh_a_turn_each", "Stand by the well in Ha'penny while everybody has a turn")],
      "You've got to be sure of it. If we do this, then we can't do it Posy's way as well. There's only the one wish.",
      "That's everybody done. I counted, and then I counted again, because I couldn't see very well.\n\nIt's gone now. It isn't gone like the others go. It went all through the line, and it got a bit smaller each time, and at the end there wasn't any of it left over at all.\n\nI wished that I could see the sea. I've opened my door, and it's right there, at the end of the garden. It's only a small one. I'm going to take my shoes off.",
      T, requires_quests=["wsh_whose_turn"], excludes_quests=["wsh_for_somebody_else"], nxt="wsh_ships"),
    Q("wsh_for_somebody_else", "For Somebody Else", POSY, "Penny-Passer's", 23, 25,
      "I've been thinking about it all night. We could have a turn each, and it'd be lovely, and it'd be the once. And then we'd put the sign back up, and there'd be another of these in a hundred years. It isn't that we never get one. It's that nobody up there knows there's anybody down here! So I want to tell them. I want to put it on the top of every well. 'If you've got one to spare, then wish for somebody else.' "
      "I only need a few of them to do it. There'd be one for us now and then, and there'd be one for everybody. I'll need good hard stone to cut it on, there's silver in the rim that'd do it. And those quiet ones on the star, there's some that have gone wild. If they're calmed, they'll carry the words up for me.",
      [gather("ore_silver", 4), kill("Wish That Nobody Heard", 6, zone=U)],
      "I know what Philippa wants, and I'd love it too. We can't do them both. You'll have to be sure.",
      "It's gone up! They took it, all of the quiet ones, and they went up past the bucket like a lot of bubbles.\n\nWe all waited. Dot had her ear on the shore, and nobody even swallowed. And there was a plink.\n\nIt was a little girl. She's in a place called Brill. She said, 'I wish that whoever does the wishes could have a nice day.'\n\nPhilippa had to go and sit on the stairs. We've had eleven more since then. I'm going to need a bigger basket.",
      T, requires_quests=["wsh_whose_turn"], excludes_quests=["wsh_a_turn_each_quest"], nxt="wsh_ships"),
    Q("wsh_ships", "Ships Don't Unload Themselves", BERTRAM, "Small Wishes", 23, 25,
      "It's working again! It's all going through. I've done two hundred since breakfast, and I've got ink up to here. There's one that I'd like to do properly, though. It was on the top of the heap when it all stopped, and I've felt bad about it ever since. He's a docker in Ratchet, and he's called Hask. He wasn't even asking. He just said it, and he happened to have a penny in his other hand. He said, 'Ships don't unload themselves. Wish they did.' "
      "So I've made him one. It isn't a ship, I couldn't get it up the rope. It's a crate. You put it down, and you say 'Off you go,' and it gets up. Would you take it to him?",
      [deliver("wshq_crate", "Take the crate to Laborer Hask, on the docks in Ratchet")],
      "Keep a hold of the string. It's got a good deal of energy, and it doesn't care for stairs.",
      "What's all this? I didn't order that. It's got feet.\n\nIt's going up the gangplank! It's got another one! It's put it down, and it's gone back for the barrels!\n\nI only said it. I was having a moan. I say it every day. I'd have said something a lot better than that, if I'd known that there was somebody listening.\n\nMy back's stopped hurting. I've just sat down. I don't know when I last sat down when it was light. Look at the color of that water.",
      T, turn_in_npc_id="ratchet_dock_laborer", grant_items=carry("wshq_crate", "Crate That's Keen to Get Going", "It's tapping one foot.")),
    # ================================================================ Ha'penny
    Q("wsh_a_joke", "She Wished That She Were Joking", BERTRAM, "Punchline", 20, 22,
      "I do the small ones. They're my favorite. Nobody puts their back into a small one, they just say it, and it's always what they want. There's a scout, up in the Northern Barrens, and she watches an oasis that's gone bad. And everybody who comes by, she says to them, 'Don't drink the water. I wish that I were joking.' She says it six or seven times a day. That's six or seven wishes. She's got no idea. "
      "I've had them all stacking up here since the winter. I can't do a thing with the water. But I can write a joke. It took me three weeks. It's in the envelope.",
      [deliver("wshq_joke", "Take the joke to Scout Mahri Dustwalker, in the Northern Barrens")],
      "Don't open it! It only works the once. I've had to make a new one twice.",
      "It's for me? There's nobody who writes to me out here.\n\nIt says, 'Why did the hound drink the water?'\n\nI turn it over, do I?\n\nOh, that's terrible. Oh, that's the worst thing I've ever, oh, I can't breathe. Who wrote this?\n\nI haven't laughed since I got posted here. The hounds have all sat up. They're looking at me. I'm going to tell it to the next person who comes along that road, whether they like it or not.",
      T, turn_in_npc_id="nb_oasis_scout", grant_items=carry("wshq_joke", "Joke, in an Envelope", "The envelope's shaking a little.")),
    Q("wsh_bit_taller", "A Bit Taller", WILMOT, "Sorter's", 20, 22,
      "I sort them. There's a drawer for each. I've got 'Taller', and I've got 'Thinner', and I've got 'As Tall as My Brother', that's a deep one. I can't reach it. I can't reach any of them now! The Tall ones got loose when it all stopped, and they've stood in front of the drawers, and they won't bend down. They've never got any manners about it. They were short for years, and it's gone to their heads. "
      "I've been putting everything in 'Miscellaneous'. It's on the floor. It *is* the floor. They're all over by Her Good Name, I expect they like the view. I want them taken down a peg.",
      [kill("Wish to Be a Bit Taller", 7, zone=T)],
      "Go for the knees. It's what I'd do. It's all that I can do.",
      "I can see the top drawer! It's still got my sandwich in it.\n\nI've wondered about that, you know. I get a hundred a week who want to be taller, and I've never had one who wanted to be shorter. I could tell them a thing or two. You never bang your head, and you always get a seat. People tell you things, because they've forgotten that you're there.\n\nI'll write that on the back of the next one. They won't read it.",
      T),
    Q("wsh_dear_mrs_pike", "Dear Mrs. Pike", NORA, "Kinder Word", 21, 24,
      "I've got one here that I can't do. I've had it for a fortnight. I don't get stuck. I've said no to kings. It's from a Mrs. Pike, in a village by a river, and she threw in a wedding ring, she'd not got a penny. She says, 'I wish that I had him back.' That's a no. It's always been a no, it's the biggest no that there is. I've written the letter, and it's a good clear letter. I can't seem to put the stamp on it. "
      "You've got a face that's been about a bit. If you'd lost somebody, and you'd asked, and the answer was no, what would you want it to say?",
      [ask("can")],
      "Don't be clever. I've had clever. I'd just like it to be a bit less like a door.",
      "I've sent it. I went down to the rope and I put it in the bucket myself.\n\nIt came back up here an hour ago. No, it wasn't the letter. It was a plink. There's a penny in it, and there isn't a wish on it at all. You can hear somebody breathing in, very slowly, and that's all.\n\nI've put that one on my own shelf.\n\nI've got forty-one years of noes in there. I might go back through them. I've got the time.",
      T),
    Q("wsh_something_blew", "Everybody Else's Birthday", FLORA, "Florin's", 20, 23,
      "It's always somebody's birthday. I do a cake for every one of them that comes down, they're wished on, so they're ours. I've made about nine hundred thousand. I've never had a slice. I'm not complaining! I like to see a thing done nicely. I need a bit of green, for the leaves on the icing. It's got to be liferoot, there's nothing else that'll set. And I've got to have it by tonight, there's a boy in Thunder Bluff who's going to be six. "
      "It used to grow right up to the door. There's a good many ponies been on it. If you go round by the trees, then you'll find some that hasn't been sat on.",
      [gather("herb_liferoot", 4)],
      "You mustn't pick the ones with a face on. They're somebody else's.",
      "That's the ticket. You just squeeze it, and there's your leaf. I'll do him a kodo. They all want a kodo.\n\nThere you are, that's gone up. He'll have blown them out by now.\n\nWhat do you mean, when's mine? I haven't got one. It'd be some time in the autumn. My mum said that the leaves were coming down.\n\nWhat are you doing with that candle?",
      T),
    Q("wsh_ribbons", "Pink, With a Bow", CRUMB, "Pony-Minder's", 20, 22,
      "I'm in charge of Ponies. I do the ribbon, and I do the brushing, and I send them up, and I never see their faces. I'd made a lovely batch before it all went wrong. They hadn't got their legs on. They'd got *some* legs on. They've run off with my ribbons, and that's the last of the pink, and I can't get any more, it's all got to be wished for. "
      "There's a little girl in Razor Hill who's been waiting for three weeks. She's got a bucket of oats by the back door. She puts fresh ones in every morning, in case. If you can catch a few of the ponies then I can start again, and I'll do it properly.",
      [kill("Nearly a Pony", 5, zone=T), fetch("wshq_ribbon", 4)],
      "They'll go for your eyes, but it's affection. It's mostly affection.",
      "They've been trodden on, but they'll iron.\n\nI've used what I had. I did the four legs first, this time. He's a bit small, and his ears don't match, and I've given him a star on his nose. I did it by hand.\n\nI went and I stood by the rope when he went up. I put my ear on it. You can't hear a thing, as a rule. I heard a bucket go over, and then I heard somebody run.",
      T),
    Q("wsh_green", "Green on the Copper", GRUFF, "Stampwell's", 20, 23,
      "I look after the Queen. Somebody has to. It's good copper, that crown, and it was beaten by a fellow who knew his business, and she's been lying in the wet since the year dot. I've got a cloth, and I've got a tin. I go round her once a year. That was all right when it was only going green. It's gone green, and it's got up! It's this hold-up. There are bits of wishes dripping on it, and it's got into the metal. "
      "There's lumps of it coming down off the crown, and they've got arms. If they get to her face then I'll never forgive myself. She's kept her looks for nine thousand years.",
      [kill("Green on the Copper", 7, zone=T)],
      "You'll want to wash your hands after. You'd be wearing it for a week.",
      "Look at that, she's shining! You could see your face in her chin.\n\nI've always wondered who she was. There's no name that anybody can read. Somebody thought that she was worth building as high as a hill, and somebody thought that she was worth giving a penny to, and she's had us living in her ear ever since.\n\nI talk to her while I'm doing it. She's a very good listener. Well, she would be, wouldn't she?",
      T),
    Q("wsh_half_price", "Slightly Used", HAGGLE, "Tenpence", 21, 23,
      "I'm the shop. You'd think that a town full of pennies would be good for a shop. It isn't at all! They won't spend them! They say, 'That's not ours, Haggle.' I've been here for twelve years, and I've sold a hat. So I was very pleased to see all of these customers come down the ladders. They're called take-backs. They want their pennies back. I said, 'Which one was yours?' They said, 'We'll have them all.' They've been round the back of my shop with sacks. "
      "It's one thing to have pennies that nobody'll spend. It's another to have none. I've got my principles! I'd have charged them.",
      [kill("Wants His Penny Back", 6, zone=T), fetch("wshq_sack", 4)],
      "If they offer to split it with you, then you come and tell me how much. I'd only be curious.",
      "That's four sacks! That's near enough nine thousand wishes. You can feel them wriggle.\n\nI had one out. I had a listen to it. It's an old fellow, and he says, 'I wish I'd bought her that hat.'\n\nI've only ever sold the one hat. He came all of the way down the rope for it. He'd got no shoes. I gave him change.\n\nI've been standing here for an hour. Do you want a hat? You can have it for nothing. Don't tell anybody.",
      T, nxt="wsh_longshanks"),
    Q("wsh_longshanks", "A Very Long Ladder", JEM, "Ladder-Kicker's", 22, 23,
      "I know who's bringing them. He's called Longshanks Grubb. He's got the longest ladder in the world, he's had it made. He goes round the wells, up top, and he waits until somebody's wished, and they've gone off home feeling a bit better. Then he goes down after it. He's had whole villages. You wouldn't notice. You'd only think, 'Oh well, it was silly of me to hope.' That's him, that is. "
      "That's what that feeling is. I've had four hundred people a day come through my hands, hoping, and I'll not have it. He's in the south-west, by the Date, with a few of his take-backs.",
      [kill("Longshanks Grubb", 1, zone=T), kill("Wants His Penny Back", 3, zone=T)],
      "He'll go up it if he can. You want to get between him and the bottom rung.",
      "You got the ladder as well? That's four hundred feet of good ash!\n\nI've put it to use. I've tied it on to the side of the rope, all of the way up. There's always been the one way down here, and that's to fall. I thought that it'd be nice if there was a way to pop in.\n\nWe had somebody within the hour. She was an old dear from Camp Taurajo. She said that she didn't want anything. She'd only come to say 'Thanks for the rain.'",
      T),
    Q("wsh_kiss_it", "Nobody's Kissing It", ADA, "Frog-Handler's", 20, 22,
      "I polish the nose, because it's lucky. They all come and rub it, and then I've got to do it again. I had a good look at the bucket this morning, because it had stopped coming up straight, and there's a frog in it. He's as big as a cow. He says that he's a prince. He says that somebody's wished him into a frog, and that one of us has got to kiss him. I've been here for thirty years, and I know every prince who ever came down that rope. "
      "He's a frog. He wished himself in to being a prince, and we said no, and he's been sulking. He's got a gang of tadpoles, and he's promised them all a dukedom. He's got to come out of there.",
      [boss("The Frog, Not a Prince", BK), kill("Tadpole With Prospects", 5, zone=BK)],
      "Don't let him get you talking. He's very charming. Two of the girls have had to have a sit down.",
      "Did anybody kiss it? You can tell me. I won't say anything.\n\nHe's gone off in a huff? He'll be all right. He's gone to the pond at the back of the inn. He's told them that he's traveling incognito.\n\nI went and had a word. I said, 'What do you want to be a prince for? You've got a lovely voice.' He'd never thought of it. He's doing two songs on Saturday.",
      T),
    Q("wsh_year_dot", "The Year Dot", NUMIS, "Date-Reader's", 21, 23,
      "I'm a numismatist, and you mustn't laugh. I've been trying to read the date on this statue for twenty-six years. It's down here, on the foot of the plinth, where they always put it, and it's worn almost flat. If I knew the year, then I'd know who made her, and if I knew who made her, then I might find out what they wanted her for. She was here before the wells. Everything that's ever been wished, it came after her. "
      "It's four numbers. I can't see it when I'm standing on it. I need somebody to walk the lines of them for me, one after another, and tell me what shape their feet make.",
      [steps([(44, 146, "You put one foot after another. It goes round, and round, and it comes back to where it started. It's a nought."), (56, 158, "This one goes round as well. It's another nought."), (70, 168, "You're getting quicker at it. It's a nought. You can hear him breathing, over there."), (86, 176, "It's a nought. It isn't quite closed, though, there's a gap in it, right at the top. It's as if whoever was cutting it had stopped, and looked up.")],
             "Walk the four numbers of the date, along the broken plinth in the south-west", T, wrong="He says that you've got to start from the left, or it's a different year.")],
      "Take your time. I've got until I die. I don't mean that to sound sad.",
      "It's nought, nought, nought, nought. It's the year dot! I'd always thought that it was just something that people say!\n\nThere wasn't a year before it. Somebody carved a queen, and there wasn't anybody for her to be queen of. There weren't any towns. So what did they want with her?\n\nI suppose that they'd wanted somebody to ask. And they'd stood there, and they'd thought about how nice it'd be if there were other people.\n\nI believe that I know what the first wish was. I think that we're all living in it.",
      T),
    Q("wsh_million", "Careful What You Count", LINUS, "Crown-Sweeper's", 22, 23,
      "I sweep the crown. It's gold, so it shows everything. There's a wish that comes in all day long, from everywhere, it's got no imagination. 'I wish I had a million gold.' We never do those. You'd ruin the economy. So they pile up in the points up here, and I sweep them into a corner. Well, they've stuck together. There's a great big one, and it's made of bricks and money, and it's got a front door in it. "
      "I don't know if it's meant to be the house that they'd buy. It's stamping up and down on her head, and it's counting out loud. It's stamped so hard that it's shaken the green off the copper, and that's up here as well. I want that Million off my crown.",
      [kill("The Wish for a Million Gold", 1, zone=T), kill("Green on the Copper", 4, zone=T)],
      "If it asks you what you'd spend it on, don't tell it. It only makes it bigger.",
      "It's all come apart! There's nothing in it! There was the one gold piece, right in the middle, and all the rest of it was just people saying it.\n\nI've been sweeping them up, and I had a listen to a few. Do you know what they say, after the 'million gold'? They nearly all go on a bit. It's 'so that she could stop working.' It's 'so that I could sleep.'\n\nI've sorted those out. I've put them in Bertram's tray. We can do those.",
      T),
    Q("wsh_letter_by_letter", "What It Says Round the Edge", MABEL, "Letter-Cutter's", 21, 23,
      "There's writing all round the plinth. It'll be her name, and what she's queen of, and something in a dead language about how it's by the grace of somebody. I cut letters. I've been going round it with a chisel, very gently, and I'm freshening them up. I can't read a word, but I know an 'S' when I see one. It's been peaceful work. Only the rain ones have come over here, a whole crowd of them, and it's getting into the cuts. "
      "It freezes at night, and it lifts the letters clean off. I've lost a 'Q'. You can't get those. If you'd see off that rain, I could get the last few done before the frost.",
      [kill("Wish That It'd Stop Raining", 7, zone=T)],
      "I know that you can't stop rain by hitting it. You try it, though. I've had some luck.",
      "It's dry as a bone! I got the last one done. It was an 'E'.\n\nPhilippa came by, and she'd brought the old professor. He walked the whole way round with a lamp, and he went white, and then he laughed. It isn't her name. It doesn't say anything about a queen.\n\nIt says, 'MIND THE EDGE. MAKE IT A GOOD ONE.' It just says that, and then it goes round again.",
      T),
    # ================================================================ the Falling Star
    Q("wsh_poorly", "A Bit Poorly", HARRIET, "Wish-Nurse's", 22, 24,
      "I'm the nurse. You wouldn't think they'd need one. But they get chilly, if nobody's thinking about them. They're the quiet ones, the sort that nobody heard. Somebody was too shy, and they said it with their mouth shut, or they said it into a pillow. They came down here, and they never even got a 'no'. They've gone thin. I sit up with them, and I say it out loud for them, whatever it is, and they pick up wonderfully. "
      "It's the ones that I haven't got to. They've been at it so long that they've gone sour. They'll take the warmth right out of you. There's seven or so out on the tail, and I can't have them near the little ones.",
      [kill("Wish That Nobody Heard", 7, zone=U)],
      "When you've done it, then listen. They usually say it, right at the end. Somebody should hear.",
      "Did you listen? What did they say?\n\n'I wish he'd look up.' 'I wish that I'd gone with them.' 'I wish somebody would sit here.'\n\nWell, that's them heard. That's all that they needed. I've got a book, and I'll put them down, and I'll put your name next to it.\n\nThere's room at the end of that bench, if you want it. I'm not saying anything. I'm only saying that there's room.",
      U),
    Q("wsh_his_penny", "Thirty Years of It", DOMINIC, "Penny-Finder's", 22, 25,
      "Don't hit me! I'm not with that lot. All right, I came down with that lot. I paid them, and I carried a sack. I couldn't do it. I had one in my hand, and it was purring. I've only come for my own. It took me four days to find it, there's a bit of a nick on the edge, where I bit it. I was nine. I've got it here. I could go home now. I've been sitting on this star for a week, and I can't seem to stand up. "
      "I've hated this penny since before I could shave, and I've got it, and I don't know what to do with it. You tell me.",
      [ask("again")],
      "I'm listening to you. I haven't got anywhere to be. I've sort of finished.",
      "She did sing. She'd a terrible voice. She did the one about the sailor, and she'd bang the pans.\n\nI'm going to put it back. I'm going to walk back up that tail and I'm going to drop it off the edge, and I won't wish for anything. It's done its job.\n\nI'll tell you what, though. That nurse is on her own. She's got nine hundred of those little things, and she's got one bench. I'm a joiner. I could knock up a bench.",
      U),
    Q("wsh_sparks", "Terminal Velocity", KWABENA, "Dr. Asante's", 22, 24,
      "I'm from Kumasi, and I'm an astrophysicist, and I'm standing on a meteor. I want you to know that I'm being extremely calm about it. I'd got a telescope on the roof of the department. I was tracking this. I thought, 'That one's going to be close.' I've been here since March. It's falling, you know. It's falling at about one centimeter a year. I've no idea what's holding it, and I've stopped sleeping. "
      "I need to put a gauge on the tail. The sparks come off there, and there's something alive in them, and they've eaten two of my gauges and a shoe. If you could clear me a stretch of the High Tail, I'd have my data.",
      [kill("Spark Off the Tail", 7, zone=U)],
      "Don't look straight at them, and don't make a wish. I did it without thinking. I've got a goat now.",
      "I've got it! I've got the number. It isn't falling by itself.\n\nEvery time that there's a plink, up there, it drops by the width of a hair. It's coming down to meet them. Somebody wished on it, and it couldn't do anything for them, so it fell in after the penny. It's been trying to catch up with it ever since.\n\nThat isn't physics. I'll have to publish it somewhere else.\n\nThe goat's called Isaac.",
      U),
    Q("wsh_moths", "They Followed It Down", KWABENA, "Star-Gazer's", 22, 24,
      "They came down with it. They're moths, and they thought that it was a lamp, I suppose, and they've been going round it since before there were people. You can't blame them. I'm the same. It's just that they lay their eggs in my notebooks. I had forty pages on the spectral lines, and I opened it, and it flew off. There's far too many of them, there's nothing to eat them. "
      "I've got one book left. It's got everything in it. I don't want them hurt. But if somebody took my lamp for a walk, right the way round the Star, then I think that they'd go along behind it, and I could get an hour's work done.",
      [steps([(77, 83, "You hold the lamp up on the north side of the crater. There's nothing, and then there's a sort of soft bump, and there's a moth on your sleeve."), (118, 128, "There's about forty of them now. They've made a line. They're being very good about it."), (104, 185, "It's more than you can count. It's like being followed by a curtain. One of them's asleep on your hat."), (24, 122, "This is far enough. You hang the lamp on a spike, and they all settle round it, and they fold up. You can hear them breathing.")],
             "Take the lamp round the edge of the crater, from the north side, the same way as a clock", U, wrong="They've lost you. You'll have to go back to the north side, and let them catch up.")],
      "You mustn't run. If you run then they'll think that it's a game.",
      "I can work. I've got a candle on, and there's only the one of them left, and he's sitting on my pen.\n\nI've been thinking about home. We used to lie on that roof, my brother and I, and he'd say, 'Wish on it, quick!' I'd tell him that it was only a bit of rock. I'd tell him what it was made of. I was no fun at all.\n\nI've had some of it under a lens. He was right, you know. It isn't rock. I'd give a good deal to be able to tell him.",
      U),
    Q("wsh_still_lit", "Four Out of Five", ENID, "Cake-Watcher's", 22, 24,
      "It's a birthday. It came down whole. Somebody'd put five candles on, and the birthday boy took a great big breath, and he got four. You know what that means. You don't get it, if you leave one. So it's never been granted, and it's never been finished, and that last candle's been burning in there for a hundred years. It thinks that it's won. It's got above itself. "
      "It's lit the crumbs, and it's lit the others again, and they're all in a temper. I only want to blow it out. I've been in twice, and I've not got the puff. He'd have been six. He'd have been a hundred and five.",
      [boss("The Candle That Won't Go Out", CK), kill("Crumb, Getting Ideas", 5, zone=CK)],
      "Have a slice, if you like, once it's out. It's kept very well. It's only that it's kept a bit warm.",
      "Is it out? I saw it go! It went all dark, and then there was a sort of a cheer. Did you hear a cheer?\n\nSo that's five, and it counts. It's got to be granted now. I've got it here. I've kept it in my apron. He'd wished that he could stay up late.\n\nWell, he'll have done that by now. He'll have done it for years.\n\nI've sent it on anyhow. There'll be an old man somewhere, tonight, and he'll look at the clock, and he'll think, 'Oh, go on, then.'",
      U),
    Q("wsh_everybody_quiet", "If Everybody Would Just Be Quiet", HARRIET, "Shush", 24, 25,
      "There's one here that isn't sour, and isn't sad. It's just enormous. I'd say that it was a mother. I'd say that there were about four children, and it was the end of a wet week. She said, 'I wish that everybody'd just be quiet.' She must've really leaned on it. It's got a hood, and it's got big iron gloves, and it goes about putting them over people's mouths. We've got wishes down here that only want to be heard, that's the whole of what they are. "
      "It's done forty of them. It's up where the tails cross. You've got to stop that Quiet, and there's angry ones with it, they like the company.",
      [kill("The Wish That Everybody'd Be Quiet", 1, zone=U), kill("Said It in Anger", 4, zone=U)],
      "You'll not hear it coming. That'll be how you know.",
      "Listen to them! They're all talking at once. I can't make out a word of it. It's the loveliest noise.\n\nI've been thinking about her. She'd have had it quiet, by and by. They'd have gone to bed. She'd have sat down, and she'd have listened, and I'll bet you that she went up and looked in on them.\n\nI don't think that she'd have wanted it for more than ten minutes. I've written 'ten minutes' on it. I think we could do that one.",
      U),
    Q("wsh_blue_wool", "Blue Wool", "item:wshq_iou", "Wool-Finder's", 22, 25,
      "It's a penny with a hole through it, and there's a bit of blue wool in the hole. Somebody's worn it round their neck. It'll have been a good while before they could bear to throw it in. If you hold it up to your ear then there's a woman's voice, and she's out of breath, and she says, 'I wish that somebody would look after them.' There isn't any more. "
      "There's a man on the star who sits up with the ones that didn't come true. He reads to them. He's got a blue scarf on, and it's been darned a good many times.",
      [deliver("wshq_iou", "Take the penny with the blue wool to Keeper Josiah Lull, at Last Resort on the Falling Star")],
      "You hold it by the wool. It's got a very light sort of pull to it, like a hand.",
      "Where did you get that?\n\nThat's my mum's. That's off the end of this scarf. She'd got a hole in it, and she never did find the wool to match.\n\nI was four, and there were three of us. I don't remember her. I remember that a lady came, the next morning, out of nowhere, with a bag. She stayed for eleven years. She said that somebody'd sent her.\n\nI've always thought that I was only looking after them until somebody came. All of these. I've been sat here waiting for somebody to come.",
      U, turn_in_npc_id=LULL),
]
