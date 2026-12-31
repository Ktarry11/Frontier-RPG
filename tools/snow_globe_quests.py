"""The Glass Vale's quests, talks and scripted fights (docs/snow_globe_brief.md). Read by tools/snow_globe_data.py; half of them have something to kill or gather in them."""
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss, carry, deliver, gather

T, U, C, N, R = "glass_vale", "giants_hall", "great_cats_den", "walnut", "midwinter_chest"
(MERRY, TINSEL, FERRIS, DRIFT, NUTMEG, TOBY, ANSELM, IVY, WENDELL, NOELLA) = ("sgl_innkeeper", "sgl_shop", "sgl_smith", "sgl_mayor", "sgl_baker", "sgl_broom", "sgl_toys", "sgl_post", "sgl_glass", "sgl_choir")
YULIA, OLAF, GRETA, SILAS = "sgl_gate", "sgl_fisher", "sgl_sledge", "sgl_plate"
HALBERD, TOCK, WICKS, COLE, BESS = "sgl_tin", "sgl_clock", "sgl_candle", "sgl_ash", "sgl_china"

STARTER_DROPS = {"Mouse With a List": [("sgsq_list", "List, in Very Small Writing", "It's got nine things on it, and eight of them are cheese.", 0.25)]}
STARTER_IDS = {"sgsq_list": "sgl_the_ninth_thing"}
FETCH_DROPS = {
    "Snowman With Ideas": [("sgsq_button", "Coal Button", "It's still warm on the one side.")],
    "Squirrel With a Grudge": [("sgsq_bauble", "Glass Bauble, Bitten", "It's got a small round face in it, and it's yours.")],
    "Dust Bunny": [("sgsq_fluff", "Handful of Good Grey Fluff", "It's years and years of it, and it's ever so soft.")],
    "Tin Soldier, Wound Up": [("sgsq_key", "Winding Key", "It's about as long as your hand. It's still turning.")],
}
CALLED = {"Loose Snowflake": "snowflakes", "Snowman With Ideas": "snowmen", "Robin Off a Card": "robins", "Squirrel With a Grudge": "squirrels", "Draft Through the Crack": "drafts", "The Snowman Who Ate the Carrot": "Carrot", "The Fairy Off the Top of the Tree": "fairy",
          "Dust Bunny": "bunnies", "Tin Soldier, Wound Up": "tin soldiers", "Ember That Hopped Out": "embers", "Moth at the Candle": "moths", "Mouse With a List": "mice", "The Spider in the Clock": "spider", "The Cuckoo Who's Never Been Let Out": "cuckoo",
          "Cat Flea": "fleas", "Hooked Burr": "burrs", "Wall Rat": "rats", "Cold Draft": "drafts", "The Old Flea": "flea", "The Bell She Lost": "bell", "The Burr in Her Side": "burr",
          "Weevil in Residence": "weevils", "Bit of Shell": "shell", "The Nutcracker, Off Duty": "Nutcracker", "Paper Hat, Torn": "hats", "Snap That Didn't Go Off": "snaps", "The Joke That Nobody Got": "joke"}

FIGHTS = {
    "sgl_strike_twelve": dict(zone="The Giant's Hall", at=[112, 44], radius=5, level=10, waves=[["Dust Bunny", "Dust Bunny", "Dust Bunny"], ["Tin Soldier, Wound Up", "Tin Soldier, Wound Up"], ["Mouse With a List", "Mouse With a List", "Dust Bunny"]], where="the foot of the clock",
                              intro="Tock gets both hands on the key. It's as long as she is. \"It'll make a bit of a noise,\" she says, \"and they won't like it.\" The clock gives a great big click, and all along the shelf, things look up.", between=["The long hand moves. You feel it in your feet. There's something small and grey coming out from behind the clock, and there's a lot of it.", "She's hanging off the key. \"Two more minutes!\" You can hear marching."],
                              won="It strikes twelve. It goes right through you, and it goes right through the house, and there are twelve of them, and they take their time.\n\nThen there's a creak, from a very long way up, and it's a chair. Somebody enormous clears his throat. \"Is it really?\" says a voice. \"Good heavens, so it is.\""),
}

TOPICS = {
    "sgl_who_does_the_shaking": {
        "giant": ("\"It's a giant.\"", "It'd have to be. Only we've had a giant. He used to do it once a year, and he'd do it ever so gently, and he'd smile. You could see his teeth."),
        "weather": ("\"It's the weather.\"", "We are the weather, my dear."),
        "paw": ("\"There are four round marks on the outside of the glass, and a big one. It's a paw.\"", "A paw?\n\nIt's got fur on it, then. It's orange. I've seen it go by, and I'd thought that it was the sun coming up.\n\nIt's the cat! Of course it is. There's always been a cat. She'd go to sleep next to us, and it'd be lovely and warm down that side, and people would hang their washing out.\n\nWhat's she cross about?"),
        "earth": ("\"It's an earthquake.\"", "Every four hours? With a sort of a 'mrrp'?"),
    },
    "sgl_why_isnt_he_up": {
        "ill": ("\"He's ill.\"", "He's snoring. I can feel it in the tin. That's a healthy man."),
        "forgot": ("\"He's forgotten about you all.\"", "He put a new ribbon round me last year. You don't forget somebody that you've put a ribbon on."),
        "clock": ("\"It says a quarter to twelve. It's always said a quarter to twelve. He's waiting for midnight.\"", "He gets up at midnight! He does! He sits down after his supper, and he shuts his eyes, and he says, 'Wake me when it strikes.' And it strikes, and up he gets. He winds the clock, and he gives the cat her fish, and he takes hold of the chains, and he gives us the one tip.\n\nAnd it's stopped. It stopped at a quarter to.\n\nSo it's never been midnight. He's not late. He's been having a nap for a quarter of an hour, and it's been three weeks."),
        "cat": ("\"The cat's sitting on him.\"", "She's on the furs. I wish that she would sit on him. That'd do it."),
    },
}

QUESTS = [
    # ================================================================ who's shaking it?
    Q("sgl_hold_on_to_something", "Hold On to Something", YULIA, "Door-Warden's", 6, 8,
      "You've come in at the side. That's all right, everybody does. Have you got hold of something? You'll want to have. There's a glass over the top of us, and there's an old giant who made it, and he hung the whole valley up on chains so that he could tip it. He'd do it once a year, and there'd be a big face, and it'd smile, and we'd have some snow. It was lovely. We're getting it four times a day now. It's hard enough to have the doors off. We've got folk nailed to their own chairs. "
      "I've just had the all clear, so you've got a bit of time. Would you take this up to the Mayor for me? It's his hat. It came by at about head height.",
      [deliver("sgsq_hat", "Take the hat to Mayor Percival Drift, in Little Flurry")],
      "It's straight in, to the middle. If you hear a noise like a very big 'mrrp', then lie down flat.",
      "That's my hat! I've had the vicar's on for a week. It's too big, and it's got a mouse in it.\n\nWell, you find us in a state. The church has gone round to face the wrong way. We've got snow going *up*, on the east side, it's not had the time to turn over.\n\nI'm the Mayor. I'm meant to know what's going on. I've been telling everybody that it's perfectly normal.",
      T, turn_in_npc_id=DRIFT, nxt="sgl_loose_snow", grant_items=carry("sgsq_hat", "Mayor's Hat", "It's been round the valley about four hundred times. It's got snow in it, and a robin's feather.")),
    Q("sgl_loose_snow", "Loose Snow", DRIFT, "Mayor's", 6, 8,
      "It's the snowflakes. When you've only got the one shake, then they come down nicely, and they lie where they're put, and we sweep it up. They've been thrown about so much that they've gone wild. They've got points on, you know. There's six on each of them. They're coming down the chimneys, and they're going for people. I had one in my soup. "
      "Then there's snowmen. We only made the four. They've been knocked to bits and put back together so often that they've started to do it for themselves, and they've started to have ideas. If you'd see to a few of each, then I can call a meeting.",
      [kill("Loose Snowflake", 5, zone=T), kill("Snowman With Ideas", 3, zone=T)],
      "Go for the points on the one lot, and go for the scarf on the other. It's all that's holding them together.",
      "Well done, that's a good deal calmer. I've had the meeting. Everybody came, and everybody shouted, and then we got shaken, and we had it again on the ceiling.\n\nNobody knows what's doing it. We can't see out, you see, not with the snow up.\n\nThere's Wendell, he does the glass. He's been out on the rim with a cloth. He says that there are marks. I don't like the sound of 'marks'.",
      T, nxt="sgl_marks_on_the_glass"),
    Q("sgl_marks_on_the_glass", "Marks on the Glass", WENDELL, "Glass-Cleaner's", 6, 9,
      "I do the inside. There's nobody to do the outside, so there's always been a bit of dust. It's got marks in it now. They're as big as a barn. I've seen four or five of them, going round, and I've stood and I've looked at them, and I can't make head nor tail of it. I'm too close. That's the trouble with being the one who cleans it. "
      "You're new here, so you go round, and you have a look at each of them, and you see if it makes a shape. There's one at the top, and there's one at the east, and there's two low down. Don't breathe on it. I've only just done it.",
      [steps([(104, 20, "It's a round smudge in the dust, on the other side of the glass. It's as big as a barn. There's another one next to it."), (166, 60, "There are four of these, in a sort of a row, like toes. There's a scratch at the end of each of them, and it's gone right into the glass."), (160, 134, "This one's bigger than the others. It's three round bits, all joined up. It's the middle of something."), (48, 134, "There's a hair here. It's stuck to the outside. It's as long as a street, and it's orange.")],
             "Look at the marks on the glass, from the top, going round the same way as a clock", T, wrong="You've lost your place. Wendell said that you've got to go round from the top, the way that a clock goes.")],
      "Take my cloth, you'll want it. If you do breathe on it, then you do it in small circles.",
      "It was round, and there were four little ones, and a big one, and there was a *hair*?\n\nI've been polishing the other side of that for three weeks. I'd been saying 'Morning' to it.\n\nYou'd better go and tell him. I'm not going to do it. I'm only the glass.",
      T, nxt="sgl_who_does_the_shaking"),
    Q("sgl_who_does_the_shaking", "Who Does the Shaking?", DRIFT, "Little Flurry", 6, 9,
      "You've been all of the way round? Then you've seen more of it than I have. I've got forty people out there who think that I've got a plan. I've told them that it's a passing cold front. I'd like to know what it is, before I've got to tell them anything else. You go ahead and say it. I've got my hat on, and I'm sitting down. "
      "What is it that's got hold of us?",
      [ask("paw")],
      "Say it slowly. I've not got much of an imagination. They like that, in a mayor.",
      "I don't mind telling you that I'm relieved. I'd got it into my head that we were being thrown away.\n\nA cat's not wicked. She's only bored, or she's hungry, or she wants something, and she can't say it. I've got an aunt like that.\n\nSomebody'll have to go out there and ask her. There's a stair in the south that he cut for himself, and there's a door at the bottom of it. It goes out into his hall. None of us have ever been. We've only ever looked at it.",
      T, nxt="sgl_out_of_the_bottom"),
    Q("sgl_out_of_the_bottom", "Out of the Bottom", DRIFT, "Stand-Walker's", 7, 9,
      "There's an outpost out there. I say an outpost, I mean Halberd. He's made of tin. He was on guard outside, when I was a boy, and he'd salute if you waved. He'll know what she's up to. He'll have been looking at her for thirty years. I've written it all down for him, and I've put it very well, I think. "
      "You go down the south road until you get to the big steps, and there's a door at the bottom of them. If he's asleep, then he's got a key in his back. You give it a couple of turns.",
      [deliver("sgsq_letter", "Take the Mayor's letter to Captain Tin Halberd, at Quarter To on the Giant's Hall")],
      "It'll be very big out there. I shouldn't look up, if I were you. I shouldn't look down, either.",
      "Halt, who goes, tick, who goes, tick, thank you! That's a lot better. You're not from the box, are you? You bend in the middle.\n\nIt's from the Mayor? He's put 'Dear Sir or Madam'. I pulled that lad out of a snowdrift.\n\nIt's the cat, all right. I've watched her do it. She gets up here, about every four hours, and she looks at the clock, and then she looks at the glass, and she gives it a wallop. Then she goes and looks at the chair.",
      T, turn_in_npc_id=HALBERD, nxt="sgl_what_hopped_out", grant_items=carry("sgsq_letter", "Letter From the Mayor", "It's nine pages. The word 'cat' is on the last one.")),
    Q("sgl_what_hopped_out", "What's Hopped Out", HALBERD, "Fender's", 8, 10,
      "There's something that wants doing first, and it won't keep. You see the fire? There's meant to be somebody to mind it. It's been burning for three weeks, and it's spitting. There's embers come out, over the fender, and they're up and walking about on the hearth. It's stone, so it's no harm yet. But there's a rug. She's lying on it. If one of them gets as far as the furs, then there'll be no cat, and no valley, and no hall. "
      "I can't go down there, I'm tin. I had a friend who got too near. He's a sort of a spoon now.",
      [kill("Ember That Hopped Out", 6, zone=U), kill("Dust Bunny", 3, zone=U)],
      "Get the bunnies as well, if you can. They're only dust, and they go up like nothing on earth.",
      "That's seen to the worst. I could see you from up here. You looked like you were stamping on stars.\n\nThat's the whole trouble, isn't it? There ought to be a man. He banks that fire up every night, and he sweeps, and he puts the guard across. He's in that chair. You can see his slippers. He's got a hole in the left one.\n\nHe's been in it for three weeks. He hasn't moved.",
      U, nxt="sgl_why_isnt_he_up"),
    Q("sgl_why_isnt_he_up", "Why Isn't He Up?", HALBERD, "Night-Watchman's", 8, 10,
      "I've been turning it over, and I've only got the one cog for it. He's a good old boy. He's lived here by himself since the children went. He's never missed a midwinter. He has his supper, and he sits down by the fire, and then he gets up, and it all happens. The clock, and the cat, and the valley. I've stood here for thirty of them. This year he had his supper, and he sat down. "
      "That's as far as it's got. She's been trying to tell him. She's hit everything on this shelf. You've got a proper head, with things in it. You take a good look round, and you tell me why he isn't up.",
      [ask("clock")],
      "Have a look at what I'm guarding. It's behind you. It's the big round thing.",
      "I've been standing with my back to it for three weeks! I'm on *guard*! I thought that it was only being quiet!\n\nThat poor cat. She knows that there's a fish at midnight, and she's been sat there, looking at that clock, and it won't be midnight. She's been hitting the glass because that's the thing that comes after. She thinks that if she does that bit, then the rest of it'll follow.\n\nThat's not a bad idea, for a cat. I've known generals with worse.",
      U, nxt="sgl_out_of_the_works"),
    Q("sgl_out_of_the_works", "Out of the Works", TOCK, "Clock-Winder's", 8, 10,
      "I'm Tock, and there was a Tick, but he retired. I live in the clock, and I keep it going, and I'd like to say that this wasn't my fault. I was winding it. I'd got it as far as a quarter to, and there was a bang, and the winding keys were gone! It was the tin soldiers. They'd run down, the whole box of them, and somebody told them that there were keys in the clock. Well, they've wound each other up, and they've gone on winding, and they can't stop. "
      "They're marching up and down the East Aisle, and they're marching off the end of it. I need my keys back, and somebody ought to let those boys have a rest.",
      [kill("Tin Soldier, Wound Up", 5, zone=U), fetch("sgsq_key", 4)],
      "Give the key a turn the other way, once you've knocked them down. They go out like a light. They look ever so grateful.",
      "That's my big one, and that's my little one, and that's the one for the cuckoo. I'd got a dent in this one. I'm so pleased to see that dent.\n\nIt'll go, now. It'd strike, if I were to wind it. But I can't do it while she's hitting things. She had the whole clock over, on Tuesday, I was in it.\n\nShe isn't only bored. I've been watching her. She's got something the matter with her, up between the shoulders. She keeps on trying to get at it.",
      U, nxt="sgl_dont_wake_her"),
    Q("sgl_dont_wake_her", "Don't Wake Her", BESS, "Tiptoe", 9, 11,
      "Shh, she's gone off! I'm Bess, I'm a shepherdess, I'm china, I've got a sheep somewhere. I've been down here on the furs for a fortnight, because she knocked me off the shelf. I landed on her. That's the only reason that I'm in one piece. So I feel that I owe her something. There's fleas on her, and they're as big as your boot, and there's an old one that's as big as a dog. "
      "And she's lost her bell. It came off, and it rolled in with the scraps at the back, and it rings every time that she nods off, and she wakes up and hits something. I'm no good at climbing, I'd chip. You'll have to go up there yourself.",
      [boss("The Old Flea", C), boss("The Bell She Lost", C), kill("Cat Flea", 5, zone=C)],
      "You'll go in by the cat's door, next to the woodpile. Take your boots off, if you can bear to. And don't, whatever you do, step on her tail.",
      "She's stopped twitching. Did you see that? She put her chin down, and it stayed down.\n\nIs that her bell? It's got a face. It's cross with me.\n\nThere's still the one thing. It's right between her shoulders, where you can't get at it, however you try. I've seen her roll on it, and I've seen her rub it on the chair, and then she goes and looks at him. He'd have got it out for her. He's got very good hands.",
      U, nxt="sgl_cant_reach"),
    Q("sgl_cant_reach", "The Bit She Can't Reach", BESS, "Back-Scratcher's", 9, 11,
      "It's a burr. I had a proper look at it with my crook. She'll have been out in the garden, before the snow came, and it's got its hooks in, and it's grown. It's taken root, if you want to know. It thinks that she's a lawn. It's been digging in a little bit further every night for three weeks, and she's never made a fuss about it. She only hits things. "
      "I think that if somebody had only got that out, on the first night, then there wouldn't have been any trouble at all. It'll fight you. It's very happy where it is. You go and get that burr off my cat.",
      [boss("The Burr in Her Side", C)],
      "When it's out, give her a scratch there. You'll need both arms. You might have to run up and down.",
      "Did you feel that? The whole floor went! That's a purr! I've not heard that since the summer!\n\nShe's had a stretch! She's put all four of her feet out, and she's turned over, and she's got her tummy up. You won't get her to hit anything now. She'd have to get up.\n\nSo that's the cat. There's still him, though. He's still sat there. There's Tock got an idea, and there's Anselm got an idea, up in the valley, he's the toymaker. I think you ought to hear the two of them.",
      U),
    # ================================================================ the choice
    Q("sgl_strike_twelve_quest", "Strike Twelve", TOCK, "Midnight's", 9, 11,
      "I say that we wake him. It's what a clock's for. He asked to be told when it was midnight, and it's my job to tell him. I've got all of my keys. I've oiled the bell, and I've had a word with the cuckoo. It only wants a quarter of an hour putting on it, and then it'll strike, and up he'll get, and he'll do the lot. He'll do the fish, and the fire, and the one shake. "
      "I'll tell you what worries me. There's a good deal on this shelf that's had the run of the place for three weeks. It likes it being a quarter to. It doesn't want him up, with a duster. They'll hear me start to wind, and they'll come. Would you stand by the clock with me?",
      [stand("sgl_strike_twelve", "Stand at the foot of the clock while Tock winds it up to midnight")],
      "It's this, or it's Anselm's way. If I strike it, then it's struck, and there's no un-striking it.",
      "That was twelve! That was a good twelve! I felt every one of them in my teeth!\n\nHe's got up! He said, 'Good heavens.' He's got his slippers on the wrong feet. He's put the guard across, and he's got the fish out, it's a kipper. She's walking round and round his legs.\n\nHere he comes. Look at the size of him. He's got such a nice face.\n\nHe's got hold of the chains. He's looking at them all in there, waving. He's only going to do it the once. Oh, it's coming down beautifully.",
      U, requires_quests=["sgl_cant_reach"], excludes_quests=["sgl_let_him_sleep"], nxt="sgl_never_melts"),
    Q("sgl_let_him_sleep", "Let Him Have His Sleep", ANSELM, "Toymaker's", 9, 11,
      "He's six hundred and four, and I've been looking at that man's face for fifty winters. He carved us, did you know that? He did me last, and he'd got a bit of a shake in his hands by then, so I've got a wonky nose. I'm very fond of it. He's not had a proper night's sleep since his wife went. He sits up. This is the first time that I've ever seen him with his mouth open. I don't think that he wants waking. "
      "It's only the cat who does. So we'll do his jobs for him. Wicks has got the fire. I'll make the cat something to hit that isn't us. It'll be a mouse, on a string, and it wants to be as soft as you like. I'd need plenty of good fluff, and I'd need a few of the bunnies out of the way so that we can hang it.",
      [kill("Dust Bunny", 5, zone=U), fetch("sgsq_fluff", 5)],
      "It's this, or it's Tock's way. You can't let a man sleep and wake him up as well.",
      "Look at her go! She's got it. She's lost it. She's got it! She's all feet!\n\nWe've got a rota. The choir do the first watch, they sing her off, and the tin lads bring her the kipper, it takes eleven of them. And Wicks has got the fire down to a glow.\n\nHe turned over, about an hour ago, and he smiled. He's got a blanket on, now. I don't know who did that. We'd none of us be big enough.\n\nHe'll be up in the spring. We'll tell him that it was a lovely midwinter.",
      T, requires_quests=["sgl_cant_reach"], excludes_quests=["sgl_strike_twelve_quest"], nxt="sgl_never_melts"),
    Q("sgl_never_melts", "One That Never Melts", IVY, "Snowflake's", 9, 11,
      "I'm the postmistress. I've got a lot of post. It's all been going round and round. There's one here that isn't a letter, it's a question. It was on a bit of paper, it'd blown in at the west gate. It's from a man called Wilf Tansley. He's in Orgrimmar, and it's all red there, and he wants to know if it's always this hot. I thought, 'Well, that's a man who's never been told about snow.' "
      "So I've picked him one out. We've got a sort in here that doesn't melt, it's to do with what they made it from. It's in the envelope. It's quite safe, it's one of the ones that's calmed down. Would you give it to him, and tell him, 'No, it isn't'?",
      [deliver("sgsq_flake", "Take the snowflake to Wilf Tansley, in Orgrimmar")],
      "You can hold it in your hand. It'll only tickle. It's got six points, and it's proud of every one.",
      "Is that for me? What is it? Is it glass? Why's it cold? How's it *still* cold?\n\nIs that what comes down? What, all of it? Out of the sky? Does it hurt? Are they all like this? What do you mean, there aren't two the same? Who's been round and checked?\n\nI'm going to put it in the window. Then I can look at it when it's hot.\n\nI've got one more. Who sent it? How did she know that I'd asked?",
      T, turn_in_npc_id="ub_asker", grant_items=carry("sgsq_flake", "Snowflake That Won't Melt", "It's sitting very still, with all of its points in, being good.")),
    # ================================================================ Little Flurry
    Q("sgl_off_a_card", "Off a Card", NUTMEG, "Pie-Guard's", 6, 8,
      "I put my pies on the windowsill to cool, it's traditional. I've done it for thirty years, and there's a robin comes and sits next to them, and it's as pretty as a picture. It *is* a picture. It's what he's for. Well, he's been shaken off his twig, him and all of the others, and they're not pretty now. They're as big as a pig. They've had eleven pies. I went out there with a rolling pin and one of the robins took it off me. "
      "They're all over the Pines. I don't want to see a robin again until next year. I'm not joking. You can have a pie.",
      [kill("Robin Off a Card", 6, zone=T)],
      "They'll put their chests out, and they'll look at you sideways. Don't you fall for it.",
      "That's a dozen on the sill, and there's not a beak in sight. Here's yours, it's nutmeg. They're all nutmeg.\n\nThere's just the one sat out there. He's only little. He's got his feathers up. He's not looking at the pies, he's looking at me.\n\nI've put him out a bit of crust. It doesn't mean anything. It'd only have gone to waste.",
      T),
    Q("sgl_up_the_wrong_tree", "Baubles", MERRY, "Tree-Trimmer's", 6, 8,
      "It's the Holly and Ivy, and I'm Merry, and I'd like to say that I am. We've got a tree. You'll have seen it, it's in the middle. It takes the whole village to do it, we've got ladders. I'd only just got the last one on, and it all went over, and there were baubles from here to the glass. That's nobody's fault. But there are squirrels, and they've gone off with them! They think that they're nuts. They've cracked their teeth on them, and now they've got a grudge. "
      "It doesn't look right with nothing on it. It just looks like a tree. If you can get a few of them back off the squirrels, then I'll do the ladders.",
      [kill("Squirrel With a Grudge", 4, zone=T), fetch("sgsq_bauble", 4)],
      "They bite, and they throw things. It's mostly baubles, so you might want to catch it.",
      "That's my red one, and the gold, and there's the one with the crack in. That was my mother's.\n\nI've hung them low down, this time. If we get turned over again, then they've not got so far to go.\n\nCome and stand here a minute. No, right here, where I'm standing. You see it in the window, and you see it in the snow, and you can see it in every single one of them, the whole village, all very small, and the right way up.",
      T),
    Q("sgl_somebody_dig", "Somebody Dig", TOBY, "Shovel's", 6, 8,
      "I'm the sweep. I do the snow. I've got a shovel. It used to be that I'd have one good day a year, and I'd have a sit down for the rest of it. I've not sat down since the first of the month! I clear it, and I get to the end of the road, and I turn round, and I hear 'mrrp'. There's only the one thing that'd get me through it, and that's a proper cup of tea, with peacebloom in, the way my mum did it. "
      "It'll be growing under the snow, along by the trees, it doesn't mind the cold. I'd go myself, but I don't dare to stop. Would you find me a few sprigs?",
      [gather("herb_peacebloom", 4)],
      "It's a white one. I know that's not a great deal of help. You look for the snow that's got leaves on.",
      "That's the stuff. You smell that. That's my mum's kitchen, that is.\n\nI'm going to sit on this wall, and I'm going to drink it all of the way down, and if it goes 'mrrp' then it can go 'mrrp'.\n\nIt's quite nice, isn't it, the snow? You don't see it when you've got a shovel. I've been doing this for thirty years, and I'd only ever looked at the bit that was in the way.",
      T),
    Q("sgl_a_bit_of_a_draft", "Bit of a Draft", FERRIS, "Putty-Man's", 7, 9,
      "I'm the smith, but there's not a lot of call for it, so I'm the glazier as well. She's cracked us. It isn't a big one. It's over on the south-east side, by the Deep Drifts. It's no wider than your arm, but there's a draft coming in at it, and it's a draft from *outside*. It's got a smell of dinner on it. It's getting in, and it's getting up, and it's pushing the houses about. "
      "I can't putty it with that lot blowing in my face. If you'd knock a few of the drafts down then I'd only need five minutes. I've got the putty in my pocket. I've got it in all of my pockets, as it turns out.",
      [kill("Draft Through the Crack", 6, zone=T)],
      "Put something heavy in your boots. It took my cousin, and he was a big lad. He's fine, he's on a roof.",
      "There we are. You'd never know. You can only see it if you get the light behind you.\n\nI put my eye to it before I did it. I couldn't not. It goes on for miles, out there. It's all brown, and it's gold, and there's a light a long way down. There was an ear.\n\nI've left a little hole. It's only as big as a pin. I'll say that I missed it.",
      T),
    Q("sgl_carrot", "He's Eaten His Own Nose", GRETA, "Slope-Keeper's", 8, 9,
      "It's my hill. I do the sledges. It's one go for a penny, and you've got to pull it back up yourself. There was a snowman at the top, we built him in my gran's time. He'd got a carrot. He'd been looking at that carrot for sixty years, it was right there on the front of his face. Then we got turned over, and it came off, and he found out that he'd got a mouth. He's eaten it. He liked it! Now he wants another. "
      "He's had the ones out of the allotment, and he's had all of the others' noses, and he's started to look at mine. I want that Carrot stopped, and there's a couple of snowmen who go about with him.",
      [kill("The Snowman Who Ate the Carrot", 1, zone=T), kill("Snowman With Ideas", 3, zone=T)],
      "If you've got an orange scarf on then I'd take it off.",
      "He's come apart? He'll go back together, they always do. I'll see to it that he's got a stick, this time.\n\nI've saved you a go. It's on the house. You sit at the front. No, you've got to tuck your feet in.\n\nThere, you screamed! It's all right, everybody screams! My gran screamed, and she'd been down it every day for eighty years. She said that it was the only bit of the day when she knew what she was doing.",
      T),
    Q("sgl_off_the_top", "Off the Top of the Tree", NOELLA, "Top Note's", 8, 9,
      "I'm the choirmistress. I've got nine sopranos, and I've got one bass, and he's shy. We do the same four songs. We do them under the tree, and we all look up, and there's the fairy on the top, with her wand out, and it just lifts you. She was thrown off on the first night. She'd stood on one leg up there, on a pine needle, for fifty years, with a smile on, and nobody'd ever asked her if she was comfortable. "
      "Well, she wasn't. She's got quite a lot to say about it. She's up at the Top of the Glass, and she's got that wand, and she's turned my bass into a pudding. That fairy's got to be brought down, and there's a lot of loose snowflakes gone up there to clap.",
      [kill("The Fairy Off the Top of the Tree", 1, zone=T), kill("Loose Snowflake", 4, zone=T)],
      "Duck when it glitters. He's a perfectly nice pudding, but he can't hold a tune.",
      "She's calmed down? What did she want?\n\nShe wanted a *cushion*?\n\nWell, for heaven's sake. I've got one. I've got a velvet one. She can have a chair, if she likes. She could have a week off. We'll put a star up there. A star doesn't mind.\n\nShe's asked if she can sing. It turns out that she knows all four. Well, she would. She's been listening to us from the best seat in the house. She's a contralto! I've been looking for one of those for years.",
      T),
    Q("sgl_a_present_from", "Read the Great Stone", SILAS, "Plate-Reader's", 6, 9,
      "There's a great flat stone in the middle of the stair. I keep it swept. It's got writing on it, and it says where we are. It's got to, that's what you'd put on a step. I've been rubbing at it for years. I got as far as 'FOR'. Then there's a crack. I've always wanted to know. You ask anybody here, 'Where are we?' and they'll say 'Little Flurry'. But where's that? "
      "It was the west end that had the name on. You walk along it. It's cut in deep, so you'll feel it with your feet. You call out the letters to me, and I'll write them down.",
      [steps([(86, 190, "It goes down, and it goes across, and there's a foot on it. It's an 'E'. There's a 'Y' after it, and that's a 'D'."), (98, 190, "This one's 'I'. It's only a stroke. Then it goes round one way, and it goes round the other, and that's an 'S'."), (112, 190, "There's a heart. It isn't a letter. It's been done with a penknife, and it's a bit crooked."), (122, 190, "It's a 'T', and it's an 'O', and it's an 'R', and it's an 'M'. That's the end of it. There isn't a place on it at all.")],
             "Walk along the great stone from the west to the east, and read it with your feet", T, wrong="That doesn't spell anything. You'd better go back to the west end, and start from there.")],
      "Take it slowly. I've waited for forty years. I can wait while you do up your boot.",
      "'EYDIS', and then 'TORM'? It isn't where we are. It's *who* we're for.\n\nI'd thought that we were only a village.\n\nHe'll have made it for her. He'll have sat there in the evenings, with a bit of wood, and he made her a whole village. He'll have thought, 'She'd like a church. She'd like a hill with a sledge on it.' And he's done the forty of us to go in it, so that she'd never look at it and think that it was empty.\n\nI'm going to polish it again. I've got something in my eye.",
      T),
    Q("sgl_a_hole_in_the_ice", "Something Bit", OLAF, "Ice-Hole's", 6, 8,
      "Sit down, and don't talk, you'll frighten them. I've got a hole, and I've got a string, and I've been sitting here for thirty years. There's never been a fish in it. I know that it's painted. It's a mirror, if you want to know. It isn't about the fish. But I had a bite on Thursday! There was something on the end of it, and it pulled! "
      "I had it nearly out. It'd got a small brown face, and it was holding a hammer. It came up out of the other side of the ice. It said, 'Are you the way to the Walnut?' There's a big nut, on top of the hill, it rolled in here when we were tipped. I'd like to know who's in it. There's a wooden Nutcracker standing outside, and he won't let anybody by.",
      [boss("The Nutcracker, Off Duty", N)],
      "He's got a jaw on him like a gate. Don't put your fingers anywhere near, and don't offer him a nut.",
      "He was only guarding it? He's off a shelf, then. He'll have come in with the nut.\n\nThere's mice, you say, a whole family of them? They've got little coats, on little pegs? They've had it off the weevils, and they've been too frightened to come out, because of him.\n\nI've told them that they can use the pond. There's one who's come and sat next to me. He's got his own string. He hasn't said a word.\n\nI've never been so happy in my life.",
      T),
    Q("sgl_wrong_way_up", "Which Way Up", TINSEL, "Tinsel's", 6, 8,
      "It's all sale or return! That's what I told them. I'm a goblin, I came in here to do business, and I thought, 'It's a closed market. There's nobody else can get in.' I've got a barrel of nails, and a barrel of string. I'm making a fortune. The trouble is that it's all over the place. I'd got four crates in the back, and we went over, and they came down on people's roofs. "
      "I need them ticked off. I don't need them brought back, they weigh a ton. You just go and see which way up they are. If it's the right way, then it's 'sold as seen'. If it's the wrong way, then it's 'damaged by customer'.",
      [steps([(120, 62, "It's upside down. It says 'THIS WAY UP', and the arrow's pointing at the ground. It's making a ticking noise."), (152, 88, "It's on its side. There's a family of robins in it. They've got a little fire going."), (124, 134, "It's the right way up, and it's empty! There's a note, and it says, 'Thank you for the string.'"), (70, 72, "You can't tell which way up it is. It's all legs. It says 'SELF-ASSEMBLY' on the side, and it's having a try.")],
             "Check on Tinsel's four crates: the north, the east, the south and the west", T, wrong="That isn't the one that's next on the list. He's very particular about his list. Go back to the one in the north.")],
      "If anybody comes out and complains, you don't know me.",
      "So there's one that's ticking, and there's one with tenants. There's one that's paid for, and there's one that's a chair?\n\nI can work with that. I'll charge the robins rent.\n\nWhat do they mean, 'Thank you for the string'? Who was that? That's the widow, at the end. I didn't give her any string. It fell on her. She's used it to tie the houses on. She's done the whole street.\n\nI'll put it down as 'goodwill'. I've never had any of that before. I don't know where it goes.",
      T),
    # ================================================================ the Giant's Hall
    Q("sgl_moths", "At Both Ends", WICKS, "Candle-Warden's", 8, 10,
      "There's one at each end of the shelf, and I've got the both of them to mind. It's a two-minute job, or it was. You trim it in the evening, and you put it out at midnight. It's been a quarter to twelve for three weeks! They ought to have burned right down. I've been propping them up with bits of the last one. And the moths have found out. There's never been a light on for this long, and they've come from all over the house. "
      "They're putting themselves in it, the silly things, and then they fall down all lit up. I had one land on the holly. If you'd clear the moths off my candles, then I could shut my eyes.",
      [kill("Moth at the Candle", 6, zone=U)],
      "Mind the wax. It's soft at the top, and I lost a boot in it. It's still there, if you see it.",
      "That's a lot steadier. Look at that, there's not a flicker.\n\nI used to do it for the two of them, you know. She'd be in the one chair, and he'd be in the other. She'd read out bits of a letter. I'd hear her say, 'Torm, are you listening?' and he'd say, 'Every word,' and he'd be asleep.\n\nI always light both. There's nobody told me not to.",
      U),
    Q("sgl_in_the_grate", "Ashes", COLE, "Ash's", 8, 10,
      "I'm Ash, and I live in it, because somebody's got to. I rake it out in the morning, and I lay it for the night, and I've been doing it on my own for three weeks with a teaspoon. There's wood by the hearth, but it's great big logs, I can't shift them. I want some small stuff. There's a good dry bit of ashwood lying about, where he's been whittling, all along the pillars, and it'd just do nicely. "
      "If I let it go out then it's cold, and she'll go and find somewhere else to sleep. If I let it get up, then it spits. It's a very narrow sort of a job.",
      [gather("wood_ashwood", 4)],
      "I'd like the thin bits, about as long as you are. Don't bring me a chair leg. I did a chair leg, once. There was talk.",
      "That's lovely, that is. That'll burn slow, and it won't jump.\n\nThis bit's got a face on it. He'd started somebody. That's a bonnet. He's only got as far as the smile.\n\nI can't burn that. I'll put it to one side. I've got a few. I've got a whole row of people who he never finished, down the back of the grate, where it's warm. They're very good company. They're all just about to say something.",
      U),
    Q("sgl_in_the_clock", "In the Clock", TOCK, "Pendulum's", 9, 10,
      "It isn't only the keys. I went up to the top, to see to the bell, and there's a spider in there as big as a dinner plate. She's been there for years. We'd an understanding. She didn't get in the wheels, and I didn't mention her to anybody. She's got all of this time on her hands now. She's gone and webbed up the chimes. She's got the big wheel, and she's got the little wheel, and she's sat in the middle of it, and every time that it tries to go 'tick' she grabs it. "
      "I've asked her nicely. She threw me out of a hatch. I need that spider moved on, and there's mice in the works, too. They only came in for the warm.",
      [kill("The Spider in the Clock", 1, zone=U), kill("Mouse With a List", 4, zone=U)],
      "She's very quick on the wheel, but she can't abide the bell. If you can get her to ring it herself, then she'll jump.",
      "It went 'tick'! Did you hear that? It only did the one, but it did it all by itself.\n\nShe's gone to live behind the picture. It's a nice big one, it's a ship. She'll like that.\n\nI've been going through what she'd got wrapped up in there. There's eleven teeth, and there's a note, and there's a ring! It's gold, it's got 'T and E' on the inside. He's been looking for that for years. I'm going to hang it on the hand. He'll see it when it gets round to twelve.",
      U),
    Q("sgl_let_him_out", "Never Been Let Out", WICKS, "Little Door's", 9, 10,
      "There's a cuckoo in that clock. Did you know that? Nobody ever does. There's a little door over the twelve, and it's stuck. He's been in there since it was made. He comes up to it, every hour, and he puts his head down, and he goes 'bonk'. I've heard him, from here. I'd always thought that it was part of the works. When the clock stopped, he got out through the back. Fifty years, he's been saving that up. "
      "He's going 'cuckoo' at everybody. He did it at the soldiers, and they fell off the shelf, and he's got the moths all worked up. He's as mad as a spoon, poor love, and he'll do himself an injury.",
      [kill("The Cuckoo Who's Never Been Let Out", 1, zone=U), kill("Moth at the Candle", 4, zone=U)],
      "Put some wax in your ears. Here, I've got plenty. He's got a very big 'cuckoo' for the size of him.",
      "Is he all right? He's only stunned. I'll have him on a bit of wool, by the candle, until he comes round.\n\nTock's been up there with a chisel, and she's got that little door open. It was only paint. Somebody'd painted it shut. It was the one bit of blue paint, and fifty years.\n\nWe've shown him. He put his head out, and he put it back in. He put it out again. He looked at the whole room.\n\nHe said it ever so quietly. I don't think that he wanted anybody to hear.",
      U),
    Q("sgl_nobody_got_it", "Nobody Got It", HALBERD, "Straight Face", 8, 10,
      "There's a chest, down in the East Aisle. It was for the two of them. There's a handle at each end of the lid, and you've got to lift them both together, and it goes 'bang', and there's a hat. There was only him to lift it, so he never did. He puts it out every year, and he puts it away again. She had a good wallop at it, and it's come open. There's paper hats blowing about, and there's snaps that go off when you walk by. I lost a man. "
      "And there's a joke. It's been folded up in there for eleven years, and nobody's read it, and it's gone bad. It's going round telling itself to people. It never gets a laugh, and it's got very nasty about it.",
      [boss("The Joke That Nobody Got", R)],
      "Whatever it says to you, you don't ask 'Why?' That's how it gets you.",
      "What was it, in the end? Go on, I can take it, I'm tin.\n\n'What do you get if you cross a snowman with a cat?'\n\nI don't know. What do you get?\n\n'You get frostbite.'\n\nThat's, tick, that's quite good. That's rather, tick, ha! Because of the *cat*!\n\nI'll fold it up, and I'll put it back in for him. I'll shut the lid. It'd open all right. He'd only need somebody to take hold of the other end.",
      U),
    Q("sgl_the_ninth_thing", "The Ninth Thing", "item:sgsq_list", "Ninth", 8, 10,
      "It's a shopping list, and it's been written by somebody with very small hands. It says 'cheese', and it says 'the other cheese', and it goes on like that for a good while. Then there's a line under it, and it says 'something for Mum', and that's all. It hasn't got any more on it, but there's been a lot of rubbing out. "
      "There's an old sweetheart of a baker in Little Flurry who's never let anybody go home with nothing. She'd know what to put.",
      [deliver("sgsq_list", "Take the list to Mrs. Nutmeg Pye, in Little Flurry")],
      "You'd better hold it by the corner. It's not a great deal bigger than your thumb.",
      "It's a mouse's? Well, I never. He's got lovely manners. He's put 'please' next to the Stilton.\n\nSomething for Mum.\n\nI had one of those. I never knew, either. I gave her a scarf every year. She'd eleven, when she went, and they were all folded up in the drawer with the tissue still on. She'd only ever wanted me to stop for my tea.\n\nI'm going to do him a very small pie. And I'll write that on the bottom. 'Stop for your tea.'",
      U, turn_in_npc_id=NUTMEG),
]
