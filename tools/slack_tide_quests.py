"""The Slack Tide's quests, talks and scripted fights (docs/slack_tide_brief.md). Read by tools/slack_tide_data.py; half of them have something to kill or gather in them."""
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss, carry, deliver, gather

TIDE, HEAD = "The Slack Tide", "The Thunderhead"
T, U, O, P, M = "slack_tide", "thunderhead", "office_of_tomorrows_weather", "puddle", "still_middle"
(CORLA, BARRETT, HADDA, SIOBHAN, GALE, OSRIC, ISAURA, BRAM, TAM, WEN, ADAIR, LINUS) = ("slk_innkeeper", "slk_shop", "slk_smith", "slk_radio", "slk_gale", "slk_reeve", "slk_net", "slk_cook", "slk_boats", "slk_kite", "slk_well", "slk_teacher")
PETRA, IONE, JOSS, TACITUS, PIPPA = "slk_point", "slk_shepherd", "slk_farmer", "slk_bells", "slk_hem"
RUFUS, EZRA, TEMPEST, PIM, GRICE, REEL = "slk_soggy", "slk_rod", "slk_sulk", "slk_clerk", "slk_porter", "slk_pilot"

STARTER_DROPS = {"Fair-Weather Warden": [("slkq_card", "Card, Half Burned", "You can still read the end of it. It says '...ight Spells, Turning to Rain Later'.", 0.25)]}
STARTER_IDS = {"slkq_card": "slk_turning_to_rain"}
FETCH_DROPS = {
    "Stranded Sky Crab": [("slkq_crab", "Sky Crab Claw", "It's still got a bit of cloud in it. You can hear it, if you shake it.")],
    "Dry-Throated Gull": [("slkq_flask", "Somebody's Water Flask", "There's a beak-hole in the lid. It's still about half full.")],
    "Tide-Line Scavenger": [("slkq_line", "Coil of Mooring Line", "It's good line. Somebody's cut it, and they were in a hurry.")],
    "Billow Wolf": [("slkq_pelt", "Handful of Billow", "You can't really call it fur. It's cold, and it won't stay in your hand.")],
    "Hail, by the Sack": [("slkq_ice", "Hailstone, Fist-Sized", "It isn't melting. It's been told not to.")],
    "Fork, Looking for a Tree": [("slkq_spark", "Spark in a Jar", "It keeps looking at your hat.")],
    "Clerk With Good News": [("slkq_ink", "Bottle of Yellow Ink", "They've only got the one color.")],
}
CALLED = {"Stranded Sky Crab": "crabs", "Dry-Throated Gull": "gulls", "Beached Ray": "rays", "Tide-Line Scavenger": "scavengers", "Cloud Sheep, Shrinking": "sheep", "Walking Topsoil": "dust devil", "Unfiled Squall": "squalls", "Rumble": "thunder", "Billow Wolf": "wolves", "Fork, Looking for a Tree": "lightning", "Fair-Weather Warden": "wardens",
          "Hail, by the Sack": "hail", "Clerk With Good News": "clerks", "Puddle-Jumper": "toads", "Last Wisp of the Tide": "wisps", "The Last Bit of the Tide": "last of the tide", "Scattered Showers": "showers", "The Cold Front": "cold front", "The Man Who Said It Wouldn't Rain": "forecaster", "Director Fayre, Who Only Does Fine": "Director",
          "Eyewall Rider": "riders", "Outer Wind": "wind", "Perfectly Calm": "calm", "Old Barnacle-Back": "Barnacle-Back", "The Fish That Stayed Out": "fish", "The Drizzle That Never Got Its Chance": "drizzle", "Warden-Captain Solace Bright": "Solace", "Thunder, Filed": "thunder"}

FIGHTS = {
    "slk_ring_it_in": dict(zone=TIDE, at=[126, 110], radius=5, level=43, waves=[["Tide-Line Scavenger", "Tide-Line Scavenger"], ["Tide-Line Scavenger", "Tide-Line Scavenger", "Dry-Throated Gull"], ["Tide-Line Scavenger", "Tide-Line Scavenger", "Tide-Line Scavenger"]], where="the fog bells on the Bell Sands",
                           intro="Tacitus rings the first one. It goes right through you, and out over the edge, and you can hear it going for a long time. Along the beach, somebody drops a sack.", between=["\"They think that it's a boat coming in,\" shouts Tacitus. \"They want to be here first!\"", "The next lot have brought a handcart. They look past you, at the sky, and they look so hopeful that you nearly feel sorry for them."],
                           won="He rings the last one. Everybody's stopped to listen, even the ones on the ground. There isn't a boat. But a very long way down, so far that you aren't sure, there's a bell, and it's ringing back."),
    "slk_let_her_out": dict(zone=HEAD, at=[166, 162], radius=5, level=45, waves=[["Fair-Weather Warden", "Fair-Weather Warden"], ["Fair-Weather Warden", "Fair-Weather Warden", "Fair-Weather Warden"]], where="the edge of the Sulk",
                            intro="Tempest stands up. It gets dark, quite quickly. A man with a parasol comes round the corner and says, \"Now, what did we say about this?\"", between=["\"She's upset,\" says one of the wardens. \"She'll feel much better after a sit-down.\" His hat's just blown off."],
                            won="She's taller than she was. She looks at what's left of the parasols, and she starts to laugh, and it goes on for a good while, and it's coming from everywhere. \"Oh, that's better,\" she says."),
    "slk_pull_the_lever": dict(zone=HEAD, at=[112, 172], radius=5, level=46, waves=[["Fair-Weather Warden", "Rumble"], ["Hail, by the Sack", "Hail, by the Sack", "Rumble"], ["Fork, Looking for a Tree", "Fork, Looking for a Tree", "Hail, by the Sack"]], where="the drawers in the Filing",
                               intro="Auntie Gale spits on her hands. She takes hold of the big brass handle, and she says something to it that you wouldn't say in front of a Tide-Reeve.", between=["All of the drawers have started to rattle. The labels are peeling off.", "\"It's stuck, no, it isn't, it's only shy!\" Gale's got both feet against the drawers. \"Come on, my love, out you get!\""],
                               won="It goes all at once, every drawer, the whole nine days of it. It goes over you, and round you, and it's gone out over the edge with a noise like everybody that you've ever met getting up to dance."),
}
TOPICS = {
    "slk_sixty_years": {
        "doctor": ("\"Perhaps it just got better.\"", "It's a knee, love. They don't."),
        "drought": ("\"Then it's going to be a drought.\"", "I've had droughts. They ache. It's a dry sort of an ache, up the side. This is nothing at all."),
        "made": ("\"If it isn't going to rain and it isn't going to be dry, then there isn't any weather. Somebody's stopped it.\"", "There isn't any weather.\n\nThat's it. That's what's wrong with it. I've been lying awake, and I couldn't put a name to it. It isn't good weather out there. There's nobody driving.\n\nIt always blew in from the one side, you know, from that big cloud past the end of the string. My mother told me that there was an office in it. I thought that she was having me on."),
        "age": ("\"You're getting on a bit.\"", "I'm seventy-eight, and I've got a stick, and you're standing within reach of it."),
    },
    "slk_warnings_of_nothing": {
        "lie": ("\"Tell them that it'll rain tomorrow.\"", "And if it doesn't? I did that once. It was sea area Rockall, and I'd misread it. There was a boat called the Mary Ellen. She was all right, thank God. I've never made one up since."),
        "stop": ("\"Don't read it. There's no point.\"", "There's a fella on the third doorstep, and he's ninety, and he comes out every night in his slippers. If I'm not there then that's the end of the world."),
        "true": ("\"Read them what you can see. Just say that it's gone, and you don't know when it's coming back.\"", "Just say it.\n\nNine days I've stood there and said 'fine', because it was on the card. It is fine! There's not a cloud. And I could see their faces, and they were waiting for me to say the other thing.\n\nThere are warnings of nothing in all areas. God, that's awful. That's what it is, though. I'll read them that. I think that they'll thank me for it."),
        "sing": ("\"Sing them something.\"", "I will not. I've a voice for the shipping forecast, and that's all it's for."),
    },
    "slk_bad_news": {
        "kind": ("\"She's only being kind.\"", "She is! That's what makes it so hard. I've got a card here from her. It was my birthday. She remembered the name of my cat."),
        "sack": ("\"Tell her that she's fired.\"", "I'm a junior clerk. I don't think that I can sack anybody. I'm not sure that I'm allowed to use the good stairs."),
        "farmer": ("\"Show her somebody who needed the rain.\"", "She's only ever had the letters from the ones that got wet.\n\nNobody writes in to say thank you for the rain, do they? They just get on with it. It grows, and they eat it. There's nobody who'd ever sit down and write, 'Dear Sir, it poured on Thursday, and I'd like you to know that I was glad.'\n\nShe's never seen one. She doesn't know that there's anybody on the other side of it. If I had some letters, then I could put them on her desk."),
        "threat": ("\"Tell her that it'll all burst.\"", "I did. I put it in a memo. She drew a little sun on it, and she sent it back."),
    },
}

QUESTS = [
    # ================================================================ the tide's out
    Q("slk_gone_out", "It's Gone Out", PETRA, "Bridgeward", 42, 44,
      "You haven't come to fix it, have you? You've got the look of somebody who's only just noticed. The tide up here's cloud. It comes in over that sand twice a day, white as milk, and the boats go up on it, and it leaves you a bit of rain on its way out. It went out nine days ago. We all stood on the beach and we waved to it. We thought that it was being dramatic. "
      "There's a man in town with his hand on a bell-rope, and he won't let go. Would you go and see him? He's my brother, and he's stopped listening to me.",
      [deliver("slkq_sandwich", "Take a sandwich to Tide-Reeve Osric Vane, in Slackwater")],
      "It's crab, and it's always crab now. You'd better not tell him what's in it.",
      "Is that from Petra? It's crab, isn't it?\n\nI can't put this down, you'll have to hold it for me. I've rung this bell for the tide since I was sixteen, in and out, and in and out. I've done the 'out'. You see how it is. If I go home now, then it was the last one.",
      T, turn_in_npc_id=OSRIC, nxt="slk_down_the_beach", grant_items=carry("slkq_sandwich", "Crab Sandwich", "It's been cut into triangles. There's a note in it, and it says, 'Let go, you daft lump.'")),
    Q("slk_down_the_beach", "Down the Beach", OSRIC, "Reeve's", 42, 44,
      "I can see most of it from here. I've had time to look. It's everything that lives in the tide, and it all got left. The crabs came up first, and they've been trying to dig down to some water, and it's an island, so they'll come out of the bottom. And there are rays lying all along the Hem. They'll have your leg. They're only frightened, but it'll still be your leg. "
      "People have got to be able to walk on that beach. I can't go. I'm holding this. Would you clear me a way along it, down as far as the string?",
      [kill("Stranded Sky Crab", 7, zone=T), kill("Beached Ray", 4, zone=T)],
      "If you see any white, anywhere, even if it's only a scrap of it, then you'll shout, won't you?",
      "I saw you go all the way round. You looked over the edge at the bottom, and so does everybody.\n\nMy arm's gone to sleep. I've thought about it, and what I'd like is for somebody to tell me if it's coming back. There's one person on this island who's never been wrong about it. She's over there with her leg up. I've been afraid to ask her.",
      T, nxt="slk_sixty_years"),
    Q("slk_sixty_years", "Sixty Years", GALE, "Weather-Knee", 42, 44,
      "It's not just rain, you know. It does fog, and it does sleet, and it did a hurricane when I was twenty, and I got everybody in off the beach with an hour to spare. They used to laugh at me, until that. I've had this ache for longer than I've had my teeth. It went off a week last Tuesday, like somebody shutting a door. "
      "I don't know what it means. I've got no practice at it not hurting. You've been about a bit. What do you think that it's telling me?",
      [ask("made")],
      "You can prod it, if you like. Everybody else has, so I shan't mind.",
      "Somebody's stopped it. Well, I'd like to know who, and I'd like a word with them.\n\nBefore we go off shouting at any clouds, there's a thing you could do for me. There's one bit of the tide that never left. I've heard it at night, up past the ponds. I thought that it was me, whimpering.",
      T, nxt="slk_what_it_left"),
    Q("slk_what_it_left", "What It Left Behind", GALE, "Puddle-Finder", 42, 44,
      "There's a cave past the ponds, and it goes in under the rock, and there's a piece of the tide in there. It must've been round the back when the rest of it went. It'll be scared out of its wits. It's got wisps coming off it, and there are toads in there drinking the edges. I wish that I could tell you to just open the door and call it. "
      "It'll fight you. It thinks that it's all that there is. You'll have to calm the last of the tide down the hard way, and then bring me whatever it's holding. It always brings you something.",
      [boss("The Last Bit of the Tide", P), kill("Last Wisp of the Tide", 4, zone=P), kill("Puddle-Jumper", 4, zone=P)],
      "Go in slowly, and don't wear a hat. It doesn't like hats.",
      "It had all this in its arms? There's a boot, and there's a bell, and that's Tam's good oar.\n\nIt was going to put them on the beach for us. That's what it does. It's been stuck in that hole for nine days, and it was still trying to do its job. You go and see Pippa Dunne on the Hem. She walks the string, and she's the only one of us who's ever looked at that cloud up close.",
      T, turn_in_npc_id=GALE, nxt="slk_four_bows"),
    Q("slk_four_bows", "Four Bows", PIPPA, "Knot-Checker's", 43, 45,
      "I check the knots. There's four bows on the tail, and if one of them goes then the rest of it's off down to the Undercity. I've not been out there since it stopped, and I'll be honest with you, it's because of the cloud at the end. It used to go past. They do, that's what they're for. That one's come up to the end of the string, and it's sat down. "
      "Would you walk it for me? Start from the first bow, and give each knot a good pull. When you've got to the last one, look up, and tell me what it's doing.",
      [steps([(126, 180, "It's a big old knot, as thick as your waist, and it's bone dry. It creaks when you pull it. It's meant to be wet."), (158, 188, "The second one's sound. Somebody's left a lunchbox here. There's a pencil in it, and a very good drawing of a cloud."),
              (190, 174, "It's holding, but it's humming. You put your hand flat on it, and it's like touching the side of a cat."), (210, 148, "The last knot's tight. You look up. The cloud goes up, and up, and it's flat on the top, and it's as black as a boot in the middle. It isn't doing anything. It's holding its breath.")],
             "Walk the string from the first bow to the last, and test each of the knots", T, wrong="You've missed one. She'll ask, so you'd better go back to the first bow.")],
      "If your hair stands up, then lie down flat, and don't think about metal.",
      "It's holding its breath? Oh, I don't like that. I've got two brothers who used to do that.\n\nThere's a rope bridge over from the last bow. I put it up myself, and I've never used it. If there's an office in there then somebody ought to go and knock. There's a deckhand of ours who went in with the tide, and he's not come home. He's called Rufus. He'll be the wet one.",
      T, nxt="slk_the_wet_one"),
    Q("slk_the_wet_one", "The Wet One", RUFUS, "Wrung-Out", 44, 46,
      "Did Pippa send you? Tell her that it was a lovely bridge. I went off the side of it. I've been up here for nine days, and I'll tell you what's in here: all of it! Everything that we haven't had. There are squalls walking about with nobody to rain on. And there are wolves made out of the stuff, and they've been following me, because I'm the only thing up here that drips. "
      "I can't get back over while they're about. If you'd see to them then I could sit down. I haven't sat down since the Tuesday.",
      [kill("Unfiled Squall", 6, zone=U), kill("Billow Wolf", 5, zone=U)],
      "Don't stand still for too long. You sink a bit, and then they think that you're one of them.",
      "I sat down! It went right up my back, and I didn't care.\n\nI know where it's coming from. There's a road, up the middle, and at the top there's a very smart front door with statues. I went and asked them for a towel. There was a young lad on the desk, and he said that it was a lovely day. He looked as if he was going to cry.",
      U, nxt="slk_isnt_it_lovely"),
    Q("slk_isnt_it_lovely", "Isn't It Lovely", PIM, "Clerkly", 44, 46,
      "Good morning, and isn't it... they're behind you, so would you smile? It's an office. We do the weather. We don't guess it, we do it! Whatever's on the card is what happens. The new Director came a fortnight ago, and she only does the one card. She won't hear of anything else. And all the rest of it still keeps coming up from downstairs, you see, it doesn't know, so we've been putting it in drawers. "
      "I can't talk with the wardens here. They're not bad people. They've just been told that everybody's got to have a nice time. Would you make them go away?",
      [kill("Fair-Weather Warden", 8, zone=U)],
      "If one of them offers you a deckchair, then you mustn't sit in it. I'll explain later.",
      "I can hear myself think. Thank you. It isn't a lovely morning. There, I've said it!\n\nThere's nine days of it in the Filing. It was only meant to hold one. The hail's got out, and the thunder's going off in the drawers at night. If it goes up all at once, then there won't be an island. I've told her that. I don't know how to make her listen.",
      U, nxt="slk_bad_news"),
    Q("slk_bad_news", "Bad News", PIM, "Honest", 44, 46,
      "She isn't wicked, you know. I'd find it easier. She opened the complaints on her first day, all forty years of them, and there was one from a girl whose wedding had been rained off. She sat on the floor and she cried. Then she got up, and she said, 'Never again', and we all clapped, and so did I. I've had hold of that for a fortnight. "
      "If I just go in there and I tell her that she's wrong, then she'll give me a biscuit. What would make her see it?",
      [ask("farmer")],
      "You can lean on the desk. Nobody's allowed to, but I think that we're past all that.",
      "Letters from the other side. There can't ever have been one.\n\nYou've got to know a farmer, coming from down there. Get one out of him, a real one, and don't let him be polite. I'll go and find a nice clean envelope. She does like a nice envelope.",
      U, nxt="slk_dear_sir"),
    Q("slk_dear_sir", "Dear Sir", JOSS, "Rain-Prayer", 43, 46,
      "You want me to write to the weather? I've been writing to it. I've got a whole field that I've been writing to it in. I asked for this! I was down on my knees in the barley, and I said, 'Just give me a few dry days.' And I got them, and I thought, well, that's me in credit. Look at it, it's dust. It gets up in the afternoon and it walks about. "
      "I can't hold a pen with those things going round my ears. You get rid of the dust devils, and I'll write you a letter that'd make a stone cry.",
      [kill("Walking Topsoil", 7, zone=T)],
      "They're my topsoil, so if you could knock them down over the field then I'd be obliged.",
      "That's it done, and I'm no hand at it. It says:\n\n'Dear Sir. It rained on my mother's funeral, and I was glad, because then nobody could see. It rained on the day that my boy was born, and I ran out in it. I never said thank you. I didn't know that there was anybody. Yours faithfully, Joss Kettering.'\n\nIs that all right? I've put in a bit of barley, so that she'll know what it's for.",
      T, nxt="slk_showers_and_fronts"),
    Q("slk_showers_and_fronts", "Showers and Fronts", PIM, "Filing-Room", 44, 46,
      "This is beautiful. I've got something in my eye. Right, I'll need you to get me as far as her desk, and there's a good deal of weather in the way. There's a waiting room on each side of the front hall. The left-hand one's full of scattered showers. They were only meant to be in there for an hour, and they've gone off, like milk. And in the right one there's a cold front. He's got his coat on, and he's been told 'tomorrow' nine times. "
      "They won't let anybody by until they've been seen to. I don't think that either of them's going to be reasonable about it.",
      [boss("Scattered Showers", O), boss("The Cold Front", O), fetch("slkq_ink", 3)],
      "And bring me some of that yellow ink off the clerks, if you can. I'm going to pour it down the sink.",
      "It's snowing on the stairs! It's only a little bit. Old Grice came out to look at it, and he had to sit down.\n\nThere's just the forecaster now, and then it's her. He used to be so good. He got it wrong all the time! He'd come in soaked, laughing, with his hat in his hand. I haven't seen him laugh since he started being right.",
      U, nxt="slk_never_wrong"),
    Q("slk_never_wrong", "Never Wrong", GRICE, "Card-Carrier's", 45, 46,
      "So somebody's going up there, then. I've known Alder Finch for thirty years. He's the one in the Forecast Room, with the pointer, the forecaster, the man who said that it wouldn't rain. He'd look at the sky, and he'd lick his finger, and he'd have a guess. It was a sort of conversation, he said, and the sky generally won. Then she told him that he could just say it, and it'd be so. You try that for a week. You try having nobody answer you back. "
      "He'll not let you past. He can't be wrong, so he can't be stopped, and he hates it. I'd like you to go in there and win an argument with him.",
      [boss("The Man Who Said It Wouldn't Rain", O)],
      "I've got his old hat here. He'd better have it back, after.",
      "What did he do?\n\nHe looked up, did he? And there was a bit of wet coming in at the window, and it wasn't on the card, and it got him right in the eye. And he laughed.\n\nThat'll do me. I've been carrying cards for forty years, and I never knew that you could miss being wrong.",
      U, nxt="slk_only_fine"),
    Q("slk_only_fine", "Only Fine", PIM, "Letter-Bearer's", 45, 46,
      "She's in the sun, at the end. It's not a figure of speech. I've got the envelope, and I've got the letter in it, and I've got as far as the door three times. I heard her in there. She's writing out tomorrow. She's got lovely handwriting. She won't look at it while she's got that pen in her hand, and she's holding on to it as if it was the side of a boat, and there's an awful lot of sunshine in there with her. "
      "You'll have to get the pen off the Director. I'm so sorry. I'll be right behind you with the letter, I promise.",
      [boss("Director Fayre, Who Only Does Fine", O)],
      "Please don't be too hard on her. I know that you'll have to be.",
      "She's read it. She read it twice. She's still got the bit of barley in her hand.\n\nShe said, 'I didn't know that there was anybody who wanted it.' Then she put her head down on the desk, and it rained. It was only on the desk. I think that it was her.\n\nSo there's no Director now, and somebody's got to do tomorrow. There are two ladies out by the statues, and they've come all the way up that rope bridge, and they're not agreeing.",
      U),
    # ================================================================ the choice
    Q("slk_somebody_honest", "Somebody Honest", SIOBHAN, "Forecast-Reader's", 45, 46,
      "I'll do it. I'll tell you why. There's got to be somebody who says it out loud, so that a fella can look at his boat and think, 'Not tonight.' That's all a forecast is. It isn't a promise. I read them out for eleven years, and I never once wished that it was better than it was, I only wanted them to have heard it. If it's going to blow, then I'll write 'blow'. And I'll put a bit of rain on Joss's barley every Thursday. "
      "Gale thinks that there shouldn't be a card at all. She might be right. But if you want me at that desk then I'll need some proper weather to put on it. There's hail loose all over the Filing, and the thunder's got into the drawers. Get it in order for me.",
      [kill("Hail, by the Sack", 6, zone=U), kill("Rumble", 6, zone=U)],
      "If you do that, then it's me, and it stays me. I'd want you to be sure.",
      "That's a grand big desk, isn't it?\n\nHere is the forecast for Slackwater. The tide's coming in, with rain later. Good, and occasionally poor.\n\nWould you listen to that? You can hear them, all the way down the string. There's ninety people standing on a beach and cheering at the word 'poor'.",
      U, requires_quests=["slk_only_fine"], excludes_quests=["slk_nobodys_business"], nxt="slk_the_other_bell"),
    Q("slk_nobodys_business", "Nobody's Business", GALE, "Drawer-Breaker's", 45, 46,
      "I like Siobhan. She'd make a lovely job of it. And then she'd get tired, and there'd be somebody after her, and he'd have a cousin who was getting married. It's not a job that wants doing better. It's a job that doesn't want doing! It ought to come over that hill when it feels like it, and I'll tell people by my knee, and I'll get it wrong now and then, and that's nobody's business but the sky's. "
      "There's a big brass handle in the Filing. It opens every drawer at once. I can't pull it by myself, and I don't suppose that they'll stand there and let me. Are you coming?",
      [stand("slk_pull_the_lever", "Hold the Filing while Auntie Gale opens all of the drawers")],
      "If it opens, then it doesn't shut. So don't come if you're only being nice.",
      "Oh, ow, it's my knee! Oh, that's wonderful. It's going right down into my foot!\n\nThere's fog coming. There's a bit of snow, that'll be Sunday. And there's something else, round the back, that I've never felt before. I don't know what that is. Isn't that marvellous? I haven't got the faintest idea.",
      U, requires_quests=["slk_only_fine"], excludes_quests=["slk_somebody_honest"], nxt="slk_the_other_bell"),
    Q("slk_the_other_bell", "The Other Bell", OSRIC, "Tide-Bell", 45, 46,
      "I let go. I didn't decide to. I was looking at the sand, and there was a bit of white on it, about as big as a handkerchief, and then it was over my boots. I've still got the shape of the rope in my hand. It isn't all the way in, it'll be a week or two before it's got its nerve back. But I've rung it! I've rung it 'in'! "
      "It brought me something. It put it right down in front of me. It's a bell, and it's got a name on it, and it isn't one of ours. It says 'Ribhold'. That's a ship. They laid the keel of her forty years ago, over in the Drydock Reach, and she's never sailed. They live in her now. There's an old fella called Elias who built her. Would you take it to him, and tell him that it comes from the tide?",
      [deliver("slkq_bell", "Take the bell to Elias Mortlake, in Ribhold")],
      "Carry it by the clapper, or it'll tell everybody where you are.",
      "Where did you get this?\n\nI poured it myself. We'd hung it on the bow the night before, and there was a wind, and in the morning there was only the hook. They said that it was bad luck. They said that you don't launch a ship with no bell. That's when they stopped paying for her.\n\nForty years, and it's come back on the tide. I'm going to need a ladder. I'm going to need somebody to hold the ladder.",
      T, turn_in_npc_id="rb_old_wright", grant_items=carry("slkq_bell", "Bell With a Name on It", "It's cold, and it's wet, and it's got a bit of cloud caught in the top of it.")),
    # ================================================================ Slackwater
    Q("slk_warnings_of_nothing", "Warnings of Nothing", SIOBHAN, "Sea-Area", 42, 44,
      "There are thirty-one sea areas at home, and I could say them in my sleep, and my husband says that I do. It isn't about the words. It's one in the morning, and you're on your own in a small boat, and there's a woman reading out the place where you are. That's all it's ever been. I do it here off the step. They bring a card over every night, and it says 'fine', and I read it. "
      "They've stopped looking at me when I do it. I don't know what to say to them tonight. What would you do?",
      [ask("true")],
      "I go on at ten. You've time for a think, and I've time for a biscuit.",
      "I read it. I said that it's gone, and that we don't know where, and we don't know for how long.\n\nNobody said a word. Then your man in the slippers said, 'Thank you, Siobhan,' and he went in. And they all did it, one after another. It was the first time that anybody's said good night to me in a week.",
      T),
    Q("slk_half_a_cup", "Half a Cup", ADAIR, "Well-Keeper's", 42, 44,
      "I had it worked out. It's a cup each in the morning, and it's half a cup at night, and that gives us until the end of the month. Then the gulls found out. They're as dry as we are, poor things, but they've stopped asking. They'll have the flask right out of your hand. I had old Mr. Penhallow in here this morning with a peck on his nose, and he'd been carrying his wife's as well. "
      "I need those flasks back. Whatever's left in them, I'll put it down against the right name.",
      [kill("Dry-Throated Gull", 7, zone=T), fetch("slkq_flask", 5)],
      "I'd give you a drink for the walk, but I'd have to write it down.",
      "That's Penhallow, and that's Mrs. Penhallow, and this one's got a bit of ribbon on it, that's the Orrel girl's. There's nearly a quart here!\n\nYou've gone a funny color. Sit down, and drink that. No, it isn't anybody's, it's mine. I've been saving it for something, and I couldn't think what.",
      T),
    Q("slk_biscuits", "It's Biscuits", BRAM, "Radish", 42, 44,
      "I trained in Stormwind. I did a swan once, out of butter. I've got forty people out there, and I've got flour, and I've got no water to put in it, so it's biscuits, and I'd like you to know that I heard what you said about them. There's only one thing on this island with any juice in it, and it's walking about on the beach sideways. "
      "The claws have still got a bit of cloud in. You crack them over a pan, and you get about a spoonful of rain. If you got me six, then I could do a soup. I could do a soup!",
      [fetch("slkq_crab", 6)],
      "Mind your fingers. I've been trying to get the smell of plaster out of this apron all week.",
      "Listen to that. That's a simmer. I haven't heard a simmer in nine days.\n\nThe whole street's come in to stand round it. Nobody's even asked when it'll be ready. Osric won't leave his bell, so I'm sending him a bowl with a straw.",
      T),
    Q("slk_forty_anchors", "Forty Anchors", HADDA, "Anchor-Forged", 42, 44,
      "There's an anchor for each boat, and there's nine miles of rope on each anchor. It's supposed to go down into the cloud and catch. There's no cloud, so they just swing. You get forty of those swinging in the same direction, and you've got an island that's started to nod. Have you felt it? I've been winding them up, but the scavengers have been at the lines. They cut them, and they sell the rope, and there goes one of my anchors into somebody's roof. "
      "I need the line back, and I need some mithril to mend the cleats with. It's got to be mithril. I'm not having it said that Hadda Roan dropped an anchor on Orgrimmar.",
      [fetch("slkq_line", 5), gather("ore_mithril", 4)],
      "If you hear a whistling noise from above, then it's one of mine, and I'm very sorry.",
      "That's five of them back up, and they're lashed. She's stopped nodding. You'll notice it when you put your cup down.\n\nThere's two that I'll never see again. I've written to the Undercity to say sorry. They wrote back, and they said that it had killed a rat, and could they have another one.",
      T),
    Q("slk_curtains", "I've Started on the Curtains", ISAURA, "Fine-Mesh", 42, 44,
      "My mother made this net, and her mother made that one. You can't see it, but if you put your hand through it you'll feel a bit of a chill. It takes a year. You spin it out of what the sheep leave on the fence. I've mended them all, and I've mended them again, and last night I unpicked one so that I'd have something to do this morning. "
      "I don't think that I can sit here with my hands empty. The kite-man's always wanted some net for that thing of his. Take him this one. It's my mother's. I want to see it go up.",
      [deliver("slkq_net", "Take the cloud-net to Kite-Master Wen Halloran, in Slackwater")],
      "You'll have to take my word for it that you're holding it.",
      "Is this Isaura's? She's never let anybody touch one of these. I went to ask her once, when I was young, and I lost my nerve and I bought a scarf.\n\nI've been trying to make a kite that'd fly with no wind. I've had everything on it but the cat. If this catches cloud, then it might catch something else. You've got to come and hold the string.",
      T, turn_in_npc_id=WEN, nxt="slk_no_wind", grant_items=carry("slkq_net", "Net You Can't See", "You're nearly sure that you've got it the right way up.")),
    Q("slk_no_wind", "No Wind", WEN, "Kite-Flier's", 42, 45,
      "Here's what I think. The island's a kite. I've said it for years, and they give me a drink and they change the subject. If it's a kite then there's a string, and there's somebody on the end of it, and they've gone slack. I want to send something up to have a look. But you can't fly a kite in a dead calm. So I've borrowed some breath. You can still find a bit, if you know where to stand. "
      "I want you to run it down the beach for me. Start from the West Point, and go up over the top, and come round to the far corner, and don't let it touch the ground.",
      [steps([(32, 82, "You hold it up over your head, and you run. It only drags, and it bumps along behind you like a dog that doesn't want to go home."), (96, 22, "You get to the very top of the island, and you're out of breath, and you turn round. It isn't on the ground. It's hanging in the air behind you, about as high as your knee, and it's looking surprised."),
              (164, 82, "It goes past your ear with a snap. It goes straight up. The string runs out through your fingers, and it burns, and there's a pull on it, and it isn't you who's pulling.")],
             "Run the kite from the West Point, over the top of the island, and round to the east corner", T, wrong="It's come down in the sand, and it's got a crab on it. You'd better go back to the West Point.")],
      "If it pulls you off the edge, then let go. It's only a kite. I've got a cousin that I've had to say that to.",
      "I saw it! It was up past the cloud. It was a dot.\n\nDid you feel it? Did it tug? It did, didn't it? It went one, two, three, and then it stopped. That's what you do, when there's a kid with you, and you want them to know that you're still there.\n\nI'm going to go and tell Isaura. I'm going to walk right up to the door this time.",
      T),
    Q("slk_tuesday", "Tuesday", LINUS, "Cloud-Drawn", 42, 44,
      "I set them all to draw clouds. I thought that it'd keep them cheerful. They're quite good, but they've started to get it wrong, and it's only been nine days. That one's got legs. I can't correct it, because I've looked at it for so long that I'm not sure. There's one of the real thing left up in the Boat Meadow, after a fashion. The sheep are made of it. "
      "They're going savage with the thirst, though, and I can't take a class up there. Would you quieten a few of them down for me, so that we can go and stand near one?",
      [kill("Cloud Sheep, Shrinking", 6, zone=T)],
      "Bring your own hat, if you're coming. We've a lot of trouble with hats.",
      "They all sat round it in a ring. One of them put her hand in, right up to the shoulder, and she shut her eyes. She said, 'That's it. That's what it smelled like.'\n\nThe lad with the blank page did another one. It's still blank. But he's drawn a very small boat at the bottom.",
      T),
    Q("slk_put_him_in_your_hat", "You Could Put Him in Your Hat", IONE, "Farrow's", 42, 44,
      "This one's called Bernard. He was the biggest I ever had. You could've slept a family on him. They drink the tide, you see, it's what they're made of, and he's gone down to that. He still thinks he's huge. He keeps trying to push me over. I can keep him going for a bit if I wring out a wet cloth on him, but there isn't a wet cloth left on the island. "
      "There's a man at the well who'd want to help. I'm too proud to ask. Would you carry him down there? Mind the wind. I know that there isn't any. You'd better mind it anyway.",
      [deliver("slkq_bernard", "Carry Bernard down to Well-Keeper Adair Moss, in Slackwater")],
      "He likes to be under your chin. He'll go to sleep.",
      "Is that a sheep? It's a very small one, and it's got a look of... that's never Bernard! I rode on him at the fair!\n\nIt's not a man, by the way. She always says that. She's never once looked up when she's been in, she's too shy. Give him here. He can have the drips off the bucket. There's always a few drips. I can't very well write those down.",
      T, turn_in_npc_id=ADAIR, grant_items=carry("slkq_bernard", "Bernard", "He's about as big as a loaf. He's trying to knock you over.")),
    Q("slk_ring_them_in", "Ring Them In", TACITUS, "Fog-Bell", 42, 45,
      "I've got six bells, and I ring each of them on the hour. That's the rule. If you can't see the land, then you've got to be able to hear it. There were four boats out when it went. They'll have gone down with it. They're all right, I should think, it's soft, but they'll be sitting on the bottom of the sky somewhere with no idea which way is up. I've been ringing for nine days. "
      "And there's a pack of scavengers who come running whenever I do it. They think that it's cargo. I can't ring and hit them at the same time. I've tried it, and I hit the bell. Would you stand with me while I do the noon ones?",
      [stand("slk_ring_it_in", "Stand on the Bell Sands while Tacitus rings the fog bells")],
      "You'll want to put something in your ears. I beg your pardon? You'll want to put something in your ears.",
      "You heard it as well? You're not just saying that?\n\nThat was the Marigold. She's got a crack in hers, it goes 'donk'. They're down there, and they can hear me, and they know which way it is.\n\nI'm not going to bed tonight. I'll do it on the half-hour.",
      T),
    Q("slk_barnacle_back", "Barnacle-Back", TAM, "Orrel's", 43, 45,
      "I had one boat ready to go. She's the Second Helping, and she's the best thing I ever built, and I'd put her right down on the edge for when it came back. I wanted to be first out. There's a crab sat on her. It isn't one of the little ones. Folk call him Barnacle-Back. He's older than the town, and he's got another boat growing on him already, and he's decided that she's his. "
      "I shouted at him. He looked at me, and he put a claw round the mast like you'd put your arm round a girl. He's on the Bell Sands. I'd like my boat back, please.",
      [kill("Old Barnacle-Back", 1, zone=T), kill("Tide-Line Scavenger", 5, zone=T)],
      "And if there's any scavengers with a saw, then you could see to them while you're there.",
      "She's only got a bit of a dent. I'm going to leave it in.\n\nI went through what was stuck to him. There's an anchor off my grandad's boat on there. There's a bit of every boat that ever went out from here and didn't come home. He wasn't stealing them, was he? He was keeping them.",
      T),
    Q("slk_eleven_umbrellas", "Eleven Umbrellas", BARRETT, "Umbrella-Seller's", 42, 44,
      "I've sold him eleven. It's always the same man, and he always wants a black one. He takes it down to the beach, and he puts it up, and he stands there under it in the sunshine for an hour. Then he leaves it stuck in the sand and he goes home. I've been going down after dark, and I've been bringing them back in, and selling them to him again. I'm not proud of that. "
      "I've got eleven silver here that isn't mine. He sits by Corla's stove. She'll know who I mean. Would you give it to her, and say that it's for his slate?",
      [deliver("slkq_silver", "Take the eleven silver to Innkeeper Corla Venn, in Slackwater")],
      "You could take him an umbrella as well. I've got one here somewhere.",
      "That'll be Mr. Ashby. He's sat over there. No, don't stare.\n\nHe met his wife under an umbrella. It was coming down in sheets, and she'd got one, and he hadn't. She's been gone for three years. He goes out and he stands in it whenever it rains.\n\nHe's been trying to do it without. I'll put this on his slate. You can tell Barrett that he's a soft old fool, and that I said it nicely.",
      T, turn_in_npc_id=CORLA, grant_items=carry("slkq_silver", "Eleven Silver", "It's in a sock, and the sock's got a small umbrella embroidered on it.")),
    Q("slk_no_bathing", "Please Don't Bathe", CORLA, "Venn's", 42, 44,
      "I've a rule in this house, and it's boots off at the door. I've had sand in the beds for thirty years, and I never minded, because the rain would come through on a Thursday and it'd all go down the step. I've swept up eleven buckets today. And now that field's got up and started walking about, and it's coming in at the windows. I had a dust devil in the snug last night. It drank a pint and it knocked over the piano. "
      "They come from the farm. I'd be ever so grateful if there were fewer of them.",
      [kill("Walking Topsoil", 6, zone=T), kill("Dry-Throated Gull", 4, zone=T)],
      "And if there's any gulls on my roof, then you can have those with my compliments.",
      "I've done the floors, and they've stayed done. I sat on the stairs, and I looked at them.\n\nIt's a funny thing. I've been cross about the wet for thirty years. I had a mop by the door, and I'd stand there and curse it. If it came in now, and it went right through the house, and it ruined the lot, I think that I'd kiss it.",
      T),
    # ================================================================ the Thunderhead
    Q("slk_excuse_me", "Excuse Me", EZRA, "Four-Times-Struck", 44, 46,
      "It isn't a hobby. People ask me that. I just seem to be where it's going. The first time, I was on a church, and I woke up in a tree. And I'll tell you something, I've never felt so noticed in my life. There's a lot of lightning in here now, and it's got nowhere to land. It just wanders around with its hands in its pockets. Give it something tall, and it'd cry. "
      "I've got some jars. I had an idea that I could take a few of them home, and let them go somewhere with a good view. They'll put up a fight. It's kind of what they do.",
      [kill("Fork, Looking for a Tree", 6, zone=U), fetch("slkq_spark", 4)],
      "Take your watch off. And your belt. And I'd leave the sword, but I can see that you won't.",
      "Look at them in there. They're all pointing at you.\n\nI'm going to walk them over to that island, and up to the top of it, and I'm going to take the lids off, and I'll stand well back. I might not stand all that far back.",
      U),
    Q("slk_cheer_up", "When You've Cheered Up", TEMPEST, "Storm-Hearted", 44, 46,
      "I'm perfectly fine, and everybody keeps asking me that. I'm supposed to be a storm. I came up over the edge, and I was so ready, and I'd got a noise all saved up. And this nice lady came out, and she held my hands, and she said, 'What's the matter?' Nothing's the matter! I'm meant to be like this! And they put me in here with a mirror, and I've got to stay until I can do a smile. "
      "I've done one. It cracked the mirror. If I walk out, then they'll only bring me back again. Unless there was somebody standing next to me who was also a bit cross.",
      [stand("slk_let_her_out", "Walk Tempest out of the Sulk, and see off the wardens")],
      "I'm going to stand up now. You might want to hold on to your hat.",
      "Did you see his face? Did you see the parasol?\n\nI feel enormous. I'm not even angry. I was never angry. I'm just loud.\n\nI'm going to go round the block a few times. I won't take any roofs. I might take one, if it's a really ugly one.",
      U),
    Q("slk_solace_bright", "Solace Bright", REEL, "Skiff-Pilot's", 45, 46,
      "I'd go home, and I'd take a few of those poor clerks with me. I've got the room. But it's a no-fly day. It's always a no-fly day! There's a Warden-Captain on the Leading Edge called Solace Bright, and he's got teeth like a piano, and he tells me that it's far too nice out to go anywhere. He took my keys. He gave me an ice cream. "
      "I've got a mother in Aurelion who thinks that I'm dead. Would you get me my keys? Solace won't be out there on his own. Those wardens go about in bunches.",
      [kill("Warden-Captain Solace Bright", 1, zone=U), kill("Fair-Weather Warden", 5, zone=U)],
      "He'll put a hand on your shoulder. Don't let him steer you.",
      "Those are mine. There's my mother's key, look, and there's my own front door.\n\nI had the first four of them on board, and I'd got the engine warm. Then it started to spit. It was only a drop. They all got off again, and they're standing there on the edge with their mouths open. I suppose that we could go tomorrow.",
      U),
    Q("slk_long_shelf", "Hail and Wolves", RUFUS, "Oakum's", 44, 46,
      "There's a way along the top, and you can see the whole of the Slack Tide from it. I go and I look at my house. My wife's hung a sheet out of the window, and she's painted 'IDIOT' on it, so I know that she's all right. But the hail's got out up there, and it comes down in sacks, and there are wolves on the Long Shelf that'd have the boots off you. "
      "I'd like to go and wave. She'll be cross that I haven't. Clear them off it for me, and bring me a bit of that wolf, and I'll wring it out. I've got used to being damp.",
      [kill("Hail, by the Sack", 4, zone=U), kill("Billow Wolf", 5, zone=U), fetch("slkq_pelt", 4)],
      "If you get to the edge, then give her a wave from me. You'll want to use both arms.",
      "She saw me! I jumped up and down for a quarter of an hour, and then she came out, and she stood there with her hands on her hips.\n\nShe went in, and she came out with another sheet. It's taken me a while to read it. It says, 'BRING MILK'.",
      U),
    Q("slk_have_a_seat", "Have a Seat", EZRA, "Eye-Sitter's", 44, 46,
      "You know how there's a middle? In a big storm? There was a twister went over my uncle's place, and he said it stopped, dead, and he stood in his own kitchen with no roof on and looked straight up at the stars. There's one of those in here. It's halfway up, and there's a gate. She's in there, sat in the calm with a cup of tea, and all of that wind goes round her on a string. And there are riders in it, and they won't stop whooping. "
      "I went and I looked in. She patted the chair. I've been hit by lightning four times, and I'll tell you, I ran.",
      [boss("Perfectly Calm", M), kill("Outer Wind", 4, zone=M), kill("Eyewall Rider", 4, zone=M)],
      "Don't drink the tea. I'm not saying that there's anything wrong with it. I'm saying that you'd never leave.",
      "You feel that? It's a breeze. That's just an ordinary little breeze, and it's got nowhere special to be.\n\nWhat did she say to you? Did she say to have a seat? I've been thinking about that chair. I think about it more than I think about the lightning. The lightning only ever wanted me for a second.",
      U),
    Q("slk_turning_to_rain", "Turning to Rain Later", "item:slkq_card", "Half-Burned", 44, 46,
      "It's a card, about as big as a tea tray. It's been in a fire, and somebody's pulled it out again. You can read the last bit of it: '...ight Spells, Turning to Rain Later'. It's been written with a proper brush, in blue, and whoever did it had taken a lot of trouble over the 'R'. "
      "There's an old man in a porter's cap by the front of the Office, and he's carried up every card that they've ever hung. He'd want to know that there was one left.",
      [deliver("slkq_card", "Take the half-burned card to Old Porter Grice, in the Forecourt")],
      "You blow the ash off it. It's still a bit damp, and that's what saved it.",
      "That's 'Bright Spells'. That's my one.\n\nI thought that she'd done the lot. I stood there and I watched them go up, and I held the bucket. It was 'Bright Spells' that I had on the day that I met Mrs. Grice. We'd gone out in the sun, and it turned, and we were under a tree for three hours.\n\nI'll put this in my locker. Somebody might want it. You never know. It might be tomorrow.",
      U, turn_in_npc_id=GRICE),
]
