"""The Backwater's quests, talks and scripted fights (docs/backwater_brief.md). Read by tools/backwater_data.py; half of them have something to kill or gather in them."""
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss, carry, deliver, gather

VALLEY, HEAD = "The Backwater", "The Headwaters"
V, U, C, P, M = "backwater", "headwaters", "first_spring", "pump_house", "old_mouth"
(NELL, QUIMBY, GRETA, CRANK, ABSALOM, REEVE, DORRIT, ISOLDE, TABITHA, GIDEON, UNA) = ("bkw_innkeeper", "bkw_shop", "bkw_smith", "bkw_miller", "bkw_ferry", "bkw_mayor", "bkw_cook", "bkw_herbs", "bkw_teacher", "bkw_fisher", "bkw_old")
STOOK, MARTHA, EDWIN, ROSAMUND, SILAS, JORY = "bkw_road", "bkw_bank", "bkw_harbor", "bkw_cider", "bkw_salt", "bkw_falls"
ALDITH, IFEOMA, SKIZZ, ANGUS, VOSS, MIRABEL, LUNN = "bkw_keeper", "bkw_scout", "bkw_smuggler", "bkw_shepherd", "bkw_captain", "bkw_engineer", "bkw_hillsroad"
REED, ILSA, MOURNER = "tarren_mill_miller", "hbw_purgation_castaway", "sepulcher_mourner"

STARTER_DROPS = {"Barrel Rustler": [("bkwq_bottle", "Bottle Going the Wrong Way", "There's a letter in it. It was thrown into the sea off Southshore, and it's addressed to 'Whoever's Downstream'.", 0.25)]}
STARTER_IDS = {"bkwq_bottle": "bkw_message_in_a_bottle"}
FETCH_DROPS = {
    "Uphill Eel": [("bkwq_eel", "Uphill Eel, Coiled", "It's coiled the other way to the ones that you're used to.")],
    "Barrel Rustler": [("bkwq_barrel", "Barrel With a Name on It", "It says 'Halfsack, Millward, This Way Up'.")],
    "Salted Scarecrow": [("bkwq_straw", "Salt-Stiff Straw", "It rings a bit, if you flick it.")],
    "Crag Ram": [("bkwq_wool", "Tuft of Crag Wool", "It's caught on the horn. It smells of ram, and a bit of thyme.")],
    "Haulage Toll-Man": [("bkwq_receipt", "Haulage Receipt", "It's for a hundred weight of iron. In the box for 'Cost', somebody's drawn a smile.")],
    "Deckhand Who Stayed On": [("bkwq_button", "Company Button", "It's got three stars on it, and it's still got a bit of thread.")],
    "Mudflat Murloc": [("bkwq_cleat", "Brass Cleat", "It's been polished, and then somebody's worn it as a hat.")],
}
CALLED = {"Homesick Crab": "crabs", "Uphill Eel": "eels", "Barrel Rustler": "rustlers", "Mudflat Murloc": "murlocs", "Salted Scarecrow": "scarecrows", "Cider-Drunk Boar": "boars", "Wayward Wave": "waves", "Crag Ram": "rams", "Haulage Toll-Man": "goblins", "Haulage Ganger": "gangers",
          "Bank-Side Stone": "stones", "Deckhand Who Stayed On": "deckhands", "Pump Fitter": "goblins", "Grit in the Works": "grit", "Paying Tenant": "tenants", "Pool Shrimp": "shrimp", "Mags Rustbucket, in the Big Suit": "diving suit", "The Shoal, All Together": "shoal", "Captain Oakes, Still Going Down": "captain",
          "Old Mother Tarn, Who Wants It Back": "Old Mother Tarn", "The Landlord of the Low Tide": "Landlord", "The Gull That Owns the Bridge": "gull", "The Convenience": "Convenience", "Ganger Brakk, Paid by the Ton": "Brakk", "The Ram at the Top": "ram", "Hill Herring": "fish"}

FIGHTS = {
    "bkw_hold_the_net": dict(zone=VALLEY, at=[92, 60], radius=5, level=20, waves=[["Barrel Rustler", "Barrel Rustler"], ["Barrel Rustler", "Barrel Rustler", "Uphill Eel"], ["Barrel Rustler", "Barrel Rustler", "Barrel Rustler"]], where="the west bank under the Up-Falls",
                             intro="The net's across, and the first barrel's already in it. Up in the trees, somebody whistles.", between=["\"That's our barrel, we've been stealing those for months!\" shouts one of them.", "There's a grand piano coming round the bend. Everybody stops to look at it."],
                             won="They've gone, and they've left their boathooks. There are eleven barrels in the net, and a rocking horse, and a very surprised duck."),
    "bkw_hold_the_fork": dict(zone=HEAD, at=[122, 172], radius=5, level=23, waves=[["Haulage Toll-Man", "Haulage Toll-Man"], ["Haulage Ganger", "Haulage Toll-Man", "Haulage Toll-Man"], ["Haulage Ganger", "Haulage Ganger", "Haulage Toll-Man"]], where="the bank of the Fork, by Cup's Rest",
                              intro="They've brought a new pump. It's on a cart, and it's twice as big, and it's still got the ribbon on. \"Nobody's angry,\" says the one at the front. \"It's only business.\"", between=["Aldith's shouting that it's her water. Somebody shouts back that it's a free river, and that's what he likes about it.", "The cart's stopped at the edge of the water. The river's come up over the bank to have a look at it."],
                              won="The river's got hold of the cart. It takes it gently, the way that you'd take a knife off a child, and it carries it up the hill, and round the corner, and that's the last that anybody sees of it."),
    "bkw_the_step": dict(zone=VALLEY, at=[42, 156], radius=5, level=19, waves=[["Uphill Eel", "Uphill Eel"], ["Homesick Crab", "Homesick Crab", "Uphill Eel"]], where="the bank below Old Gideon's cottage",
                         intro="It's five in the morning, and there's a noise at the door, and it's a knock, and it's coming from low down.", between=["\"It's every single day!\" shouts Gideon from the window. He's got a pan."],
                         won="There's one left. It's a very small crab, and it isn't fighting. It's got something in its claw, and it puts it down on the step, and it goes and sits next to it."),
}
TOPICS = {
    "bkw_the_rhyme_q": {
        "king": ("\"Is it about a king?\"", "It's never about a king, dear. Nobody up here's ever met one."),
        "curse": ("\"Is it a curse?\"", "It's a skipping rhyme. I suppose that it could be both, if you were bad at skipping."),
        "cup": ("\"The last line's about a cup. What was the cup for?\"", "Now you're listening.\n\nWe took it up to her. It was the first of the year, and it'd be bitter cold, and the whole street went, and we'd each dip a cup in the river down here, and we'd carry it all the way to the top. You weren't to spill it. Then we tipped it in the spring, and we said, 'Thank you for the loan.' And then there was cake.\n\nI was thirty-four when the pump came. I thought, 'Well, that's saved my knees.' None of us have been up since."),
        "teach": ("\"Can you teach it to me?\"", "I'll teach you the clapping, but you'll want somebody with younger wrists."),
    },
    "bkw_why_uphill_q": {
        "magnet": ("\"There's something at the top pulling it.\"", "I had that down on the first day. But what? There isn't a thing that pulls only on water. I tried it on my tea, and it stayed where it was."),
        "tilt": ("\"The hill's tilted.\"", "I'd love that. I've got a level, and I've got a marble, and the marble went down the hill, and I had to go and get it."),
        "taken": ("\"It isn't being pulled. It's going home.\"", "Say that again.\n\nThe springs have all turned. All six of them, on the same day. They're not sucking, I put my hand in, it's as gentle as anything. It's as if somebody's standing at the top of a playground, calling them in.\n\nI can't put that in a report. I've got nobody to send a report to. I'm going to write it down anyway, and I'm going to underline it."),
        "goblins": ("\"The goblins did it, for the haulage.\"", "They'd have sent a bill."),
    },
    "bkw_eyes_shut_q": {
        "lie": ("\"Tell him that he's at the bottom of the sea.\"", "I did think of it. He'd be so pleased. But he'd want to know why he could smell sheep."),
        "order": ("\"Give him an order.\"", "You can't. He's the captain. That's the whole trouble with captains."),
        "relieve": ("\"Relieve him. You're the first mate, so take the watch.\"", "Take the watch.\n\nOf course. You don't tell him to stop. You go up beside him, and you say, 'I have the ship, sir.' And then he's got to say, 'You have the ship.' It's the rule. It's the only thing that'd ever let him put it down.\n\nI was standing on that bank for a year, and I was thinking about how to save him. I never thought that I could just go and take my turn."),
        "leave": ("\"Leave him there. He's happy.\"", "He's got his eyes shut so tight that he's crying. I don't think that it's happy."),
    },
    "bkw_a_lesson": {
        "magic": ("\"It's magic, and that's the end of it.\"", "That's what little Tom said, and then he wanted to know if his homework could be magic as well."),
        "wrong": ("\"The book was wrong.\"", "The book's right, though! It's right everywhere else. I can't tell them that a thing's wrong only because it's got an exception living at the bottom of the garden."),
        "stop": ("\"Go back to spelling.\"", "They can't spell 'inexplicable'. I've been using it a lot."),
        "ask": ("\"Tell them that you don't know. Then take them down to the river, and ask them what they think.\"", "Tell them that I don't know?\n\nI've been a teacher for thirty years. I've never said it out loud. I've gone red.\n\nThere's nineteen of them, and they've lived next to that thing for a year, and I've never asked. I pulled the blind down. Well, it's a nice day. They'll want their boots."),
    },
}

QUESTS = [
    # ================================================================ which way is down
    Q("bkw_which_way", "Which Way Is Down", STOOK, "Streamside", 18, 20,
      "I've got a form here that says 'Upstream or Downstream', and I've got to tick one. Then there's a different price. It's a year since I've known which to tick! I've had people stood here arguing, and they've both been right. I said to my wife, 'I'll get a stranger to do it, and then nobody can say that I took sides.' "
      "Take a stick, and throw it in at the first bridge, and see where it goes. Then do it at the neck, and then up at the Falls, so that we're sure. Then you'd better tell the Reeve, because I don't want it to have been me.",
      [steps([(46, 100, "You throw your stick in off the bridge. It bobs about for a bit, and then it sets off, quite briskly, towards the hills."), (96, 172, "It's come all the way round the town, and it's still going. It goes under your feet, and you've got to trot to keep up."),
              (124, 52, "It gets to the bottom of the falls, and it waits for a moment. Then it goes up them. You find that you're waving at it.")],
             "Follow a stick from the first bridge, to the neck, and then to the Up-Falls", V, wrong="That isn't your stick. Yours will be back at the first bridge.")],
      "Pick a good one. I've had some that sank, and then it's no help to anybody.",
      "So it's up, then. All the way, and up the falls, and it waved? No, you waved.\n\nI've been hoping for a year that somebody would come in here and tell me that I'd imagined it. Sit down, will you? I'm Reeve of this valley, and I've been filing a miracle under 'Roads'. I think that I'd better start to do my job.",
      V, turn_in_npc_id=REEVE, nxt="bkw_visitors"),
    Q("bkw_visitors", "Visitors From the Sea", REEVE, "Reeve's", 18, 20,
      "Let's begin with what's in the yard. It isn't only the water that comes up here now, it's whatever was in it. There are crabs in the cellars, and there are eels in the baptismal font, and I had one in my desk. They don't want to be here any more than I want to have them. I've tried to put a few of them back, but you only see them again on the next day. "
      "I can't put a fence round the sea. If you'd thin them out along the banks, then folk could at least get to the well.",
      [kill("Homesick Crab", 7, zone=V), kill("Uphill Eel", 5, zone=V)],
      "Shake your boots out. I'll say that to you now, and you'll remember it later.",
      "I walked to the well this morning in my ordinary shoes. You've no idea.\n\nWell, that's the garden done. Now I've got to ask where it's all coming in from. There's a harbor at the bottom of this valley, or there was. I haven't had a letter from it in a year, and I've been too much of a coward to go and see.",
      V, nxt="bkw_low_harbor"),
    Q("bkw_low_harbor", "Low Harbor", REEVE, "Harbor-Road", 18, 21,
      "Low Harbor's where the river used to come out. It wasn't much of a place, but it had eleven ships in it, and a harbormaster who'd been dead since the plague, and he'd never missed a tide. He used to send me the figures every Friday. I've got a drawer of them. The last one says 'Depth at the Quay', and then there's a nought, and then there's a very small question mark. "
      "Go down and see if he's all right. Tell him that I got it. Tell him I ought to have written back.",
      [deliver("bkwq_figures", "Take the last set of figures back to Harbormaster Edwin Cold, in Low Harbor")],
      "It's straight down the river, or I suppose that it's straight up it.",
      "She got it, then. I did wonder.\n\nI've kept the book up. I've written 'nought' in it three hundred and seventy times. I ring the bell for high water, and I stand here with my hat on, and there's just mud. I didn't like to leave. It's not as if anybody's told me to stop.",
      V, turn_in_npc_id=EDWIN, nxt="bkw_paid_until_friday", grant_items=carry("bkwq_figures", "Last Friday's Figures", "The question mark's so small that you've got to tilt it to the light.")),
    Q("bkw_paid_until_friday", "Paid Until Friday", EDWIN, "Quayside", 19, 21,
      "I've got eleven ships, and I'm responsible for every plank. The crews all walked home. Then the murlocs came up over the mud, and they've been taking them to bits. They've had the bells, and they've had the brass, and one of them's got a cleat on his head, and he salutes me. I'm only one man, and one of my legs isn't mine. "
      "Get them off my ships. I'd like the cleats back as well, if you please. I've got a list.",
      [kill("Mudflat Murloc", 7, zone=V), fetch("bkwq_cleat", 5)],
      "They're paid up until Friday, you see. I couldn't look the owners in the eye.",
      "Fourteen, fifteen, sixteen. That's all of the Heron's, and it's most of the Good Intent's.\n\nThank you. I've put them back on. I know that there's nothing to tie up to. There's a cave along the strand that's just the same, it was forty feet down, and now you can walk in at the front door. There's somebody living there. He's sent me a bill.",
      V, nxt="bkw_the_landlord"),
    Q("bkw_the_landlord", "The Landlord", EDWIN, "Low-Tide", 18, 21,
      "I'll show you the bill. It's a flat stone, and there's a claw mark on it, and I think that it's a large number. There are eleven little pools left with proper sea in them, and they're all in that cave, and everything that's still alive on this shore has got to be in one of them by dinner time or it dries out. He's got the lot. He lets them out by the week, and he puts them out in the sun when they can't pay. "
      "He was only a crab, before. It's a terrible thing, what a bit of property does. Would you go and see him?",
      [boss("The Landlord of the Low Tide", M), kill("Paying Tenant", 5, zone=M)],
      "His tenants will stick up for him. They always do. They think that they'll be him one day.",
      "They've all moved in together! I went along to look. They're in one big pool, and they've taken the notices down, and there's a shrimp in there who's the size of my arm, and I believe that he's been elected.\n\nI can't do anything about the sea. I've thought about it. If you want to know where that's got to, then you'll have to go to the other end, and see where it goes in. There's a lad at the Falls who writes it all down. I like him. He's got a book.",
      V, nxt="bkw_since_breakfast"),
    Q("bkw_since_breakfast", "Since Breakfast", JORY, "Falls-Watcher's", 19, 21,
      "Edwin sent you! He writes to me, did he say? He tells me what's gone out, and I tell him what's gone past. There's a gang of rustlers in the trees up here now. They've got hooks, and they pull in whatever looks good, and it's all somebody's. I had a cradle come by last week, and I'd have liked to stop it, only there were six of them. It was empty. I checked, I ran along the bank until I could see. "
      "I've borrowed a net. If you'd stand on the bank with me while I string it over, then we could get a few things back to people for a change.",
      [stand("bkw_hold_the_net", "Hold the bank under the Up-Falls while Jory strings the net")],
      "If there's a piano, then let the piano go. I've been told that they're heavy.",
      "Look at it all! I'm going to put labels on. There's a rocking horse, and there's eleven barrels for Mr. Halfsack, and there's the duck. I don't know who I'd write to about the duck.\n\nIt all goes over the top in the end. I've never seen where. I've got forty pages of what goes up, and there isn't one line in it about what comes back. There's a lady up at the Fork who measures things. I think that she'd want this.",
      V, nxt="bkw_forty_pages"),
    Q("bkw_forty_pages", "Forty Pages", JORY, "Page-Turner's", 19, 21,
      "It's my book. I've written in it every day for a year, and I've drawn the good ones. Everybody down here thinks that I'm wasting my time. My mum says that I could've learned a trade. But if you don't write it down, then it's only a lot of things that went past! She'll know what to do with it. She came through here with a brass thing on legs, and she asked me what I was writing, and she listened to the answer. "
      "Go up by the Head of the Road, and there's a camp where the river splits. Would you give it to her, and say that it's from Jory?",
      [deliver("bkwq_book", "Take Jory's book up to Ifeoma Okonjo, at the Fork in the Headwaters")],
      "I've left some room at the back, in case she wants to put anything in.",
      "He's timed them. Look at this, he's timed every single barrel. He's barely twenty! I've worked with men who had a van and a grant, and they couldn't do this.\n\nI'm going to write to him tonight, and I'm going to call him a colleague. So if you've got legs, then I've got some questions.",
      V, turn_in_npc_id=IFEOMA, nxt="bkw_six_springs", grant_items=carry("bkwq_book", "Jory's Book", "The piano's got a page to itself.")),
    # ================================================================ up the hill
    Q("bkw_six_springs", "Six Springs", IFEOMA, "Spring-Reader's", 20, 22,
      "I've got one river, and I've got six springs, and they ought to be six taps. Water comes out of the ground, and it goes down the hill, and it meets up with the rest, and it goes to the sea. It's the first thing that you learn. I went and stood by the big one last night, and there was a whole river going into it, and there wasn't a sound. "
      "I need somebody to look at the others for me. Start with Cold Spring in the west, and then go to Lamb's, and then go right over to Bridie's. Put your hand in, and tell me what you feel. Don't tell me what you think. We'll do that after.",
      [steps([(42, 104, "It's a round pool, and it's very clear, and it's full of sea. You put your hand in. It doesn't pull at you. It goes by between your fingers like people going home from work."), (70, 38, "There's a sheep on the other side, watching you do it. The water's going down into the dark in the middle, slowly, all together, and it isn't in any hurry."),
              (160, 44, "There's a wreath here that somebody's thrown in, and it's gone round and round, and it's got to the middle, and there it stops. Then it dips under, the way that you'd go in at a low door.")],
             "Feel the water at Cold Spring, then at Lamb's Spring, then at Bridie's Spring", U, wrong="You've lost track of which is which. She'll want them in order, so you'd better go back to Cold Spring.")],
      "Take your glove off. I know that it's cold. It's got to be your hand.",
      "It isn't sucking, and you're sure? I'd bet my boots on a void. I've been drawing voids for a month.\n\nYou'd feel that. You'd feel it in your shoulder. So it's not a hole, and it's not a pump, and it's not a leak. Sit down here. I've had a thought, and I'd like you to talk me out of it.",
      U, nxt="bkw_why_uphill_q"),
    Q("bkw_why_uphill_q", "Going Home", IFEOMA, "Underlined", 20, 22,
      "My mother had a bakery, and at six o'clock she'd go out on the step and she'd say our names. She didn't shout. It was all of us, one after another, and we'd just come, from all over, wherever we'd got to. Nobody ever pulled us. That's what I keep on thinking about, and it isn't science, and it won't go away. "
      "You've had your hand in it. What do you think it's doing?",
      [ask("taken")],
      "I won't laugh. I've been asking the marble.",
      "So there's somebody at the top. I've said it now.\n\nThen I can't do this with a brass thing on legs. I need somebody who knows who she is. There's a woman in the next tent who won't talk to me. She came up to look for a gate. She's called Aldith, and her family used to keep the spring, and I think that I put my tripod on her grandmother's rose.",
      U, nxt="bkw_a_cup_on_a_chain"),
    Q("bkw_a_cup_on_a_chain", "A Chained Cup", ALDITH, "Keeper's", 20, 22,
      "It was a climbing rose. It doesn't matter. There was a stone house up there, and there was a wall, and there was a cup on a chain, so that anybody could have a drink. My grandmother swept that path every morning for fifty years. I went up on the day I got here, and I couldn't get within a hundred yards. The waves have got loose. They come up out of the pools and they walk about, and they're not cruel, but they're heavy, and they don't look where they're going. And the stones have got up as well. "
      "I only want to sweep the path. Clear me a way through, would you?",
      [kill("Wayward Wave", 6, zone=U), kill("Bank-Side Stone", 4, zone=U)],
      "You'll get wet. I've got a towel, and I've got the one clock.",
      "I've been up. The house has gone, and the wall's gone, but the post's still there, and there's a foot of chain on it.\n\nThere's no cup. Somebody's unscrewed it, and they've done it carefully, and they've hung a little brass sign there instead. It says, 'No Longer Required, See Pump'. I didn't know that. I thought that it'd just worn out.",
      U, nxt="bkw_see_pump"),
    Q("bkw_see_pump", "See Pump", MIRABEL, "Cogwright", 21, 23,
      "You've come from the lady with the clock. We gave them that clock. My grandfather chose it! He put the pump in for nothing, you know. He'd seen the old people going up that hill in the snow with their cups, slipping about, and he cried, and he went home and he drew it. He called it the Convenience. He was so proud. It's been going for sixty years, and it won't stop now, I've written to it. It's pulling down as hard as it can, and she's pulling up. "
      "It's going to crack this hill in half. The goblins have moved into the pump house for the warmth, and it's been running so long that the grit in it has got up and started to walk about. Get in there and stop it. You can break it. I'll tell my mother.",
      [boss("The Convenience", P), kill("Pump Fitter", 4, zone=P), kill("Grit in the Works", 4, zone=P)],
      "The red one's the stop, and it's been stuck since before I was born.",
      "It's gone quiet. I don't think that I've ever heard this hill without it.\n\nHe wasn't a bad man. He saw people doing something hard, and he fixed it, and he never asked them what it was for. I'm an engineer. I've done that. I've done it twice this year.",
      U, nxt="bkw_the_rhyme_q"),
    Q("bkw_the_rhyme_q", "The Rhyme", UNA, "Ninety-Four-Year-Old", 20, 22,
      "They tell me that you've broken the pump. I'm glad, I never liked the noise. Well, you've been to the top, and you've been to the bottom, and you've talked to everybody but me, and I'm sat here by the door. I've got a rhyme. We skipped to it. It's got the hill in it, and the snow, and the cake, and I've known it for ninety years, and I never thought about what it said until the river went by my window backwards. "
      "Go on, then. You're allowed to ask me about it.",
      [ask("cup")],
      "I'm not in a hurry. I'm ninety-four, so I'm either in a very great hurry, or I'm not.",
      "Sixty years, and not one of us thought to go and say that we'd stopped coming.\n\nYou'd have been cross as well. I don't think that she's cross. I think that she's sat up there with the kettle on, listening for the gate. You'd better go in and see her, and I'd wipe my feet.",
      V, nxt="bkw_the_big_suit"),
    Q("bkw_the_big_suit", "The Big Suit", IFEOMA, "Font-Diver's", 21, 24,
      "There's a way in under Tarn's Head, behind the fall. I went in as far as I dared. It's a temple. I'm quite serious, it's got pillars. It's got everything in it that the sea ever lost, and there's a goblin in a diving suit who's going through it with a sack. She was sent to find out what's wrong with the river, and I think that she knows, and I think that she's not going to tell anybody until she's finished. "
      "Past her it's all fish. There's one shoal in there that must be ten thousand strong, and it's stopped being a lot of fish. It's started being one thing. You won't get past the font with that in the way.",
      [boss("Mags Rustbucket, in the Big Suit", C), boss("The Shoal, All Together", C), kill("Hill Herring", 6, zone=C)],
      "Don't chip the blue tiles, if you can help it. Somebody laid those.",
      "I've got her report. It says 'Still Looking', and it's got a list of prices on the back.\n\nI felt bad about the fish. They only stuck together because they were frightened. There's a lady by the ship on the east side who'd like a word before you go any further. She's got a friend in there.",
      U, nxt="bkw_eyes_shut_q"),
    Q("bkw_eyes_shut_q", "Eyes Shut", VOSS, "First Mate's", 21, 24,
      "That's the Maiden's Patience, and I'm her first mate, and that's nearly three hundred tin baths lying all down the hill. When she started to climb, I jumped. Captain Oakes wouldn't. He'd always said that he'd go down with his ship, and he'd got himself ready for it, and he stood there on the deck and he shut his eyes. She went up. The river took him right off the deck and in under the hill, and he's still got them shut. I've been as far as the door, and I can hear him in there, giving the order to abandon. "
      "He's the best man that I ever sailed with. I can't fight him, and I can't leave him. If it was you, what would you say to him?",
      [ask("relieve")],
      "Take your time. He isn't going anywhere. That's rather the point.",
      "I've been practicing how I'll say it. I did it to a sheep.\n\nHis men won't let me by, and I don't think that he'll hear me until there's been a proper fight. He's that sort. Will you go in with me? You give him his fight. Then I'll go up beside him, and I'll say it.",
      U, nxt="bkw_i_have_the_ship"),
    Q("bkw_i_have_the_ship", "I Have the Ship", VOSS, "Watch-Relief", 22, 24,
      "The captain's round on the east side, where the pillars have come down. The floor's all on a slant. That'd suit him, it's like a deck in a gale. He'll draw on you, because you're coming up the side without permission, and I'd let him. He's been waiting a year for something to happen to him. His men are with him, the ones that I'd have trusted with anything, and they'll go where he goes. They always did. "
      "I'll be right behind you. I'll wait until he's down on one knee, and then I'm going to go and do my job.",
      [boss("Captain Oakes, Still Going Down", C)],
      "If he salutes, then salute him back. I'd take it as a kindness.",
      "He opened his eyes. He looked at me, and he looked at the pillars, and he said, 'Voss, are we in a church?'\n\nI said that we were, and then I said it, the way it's written, and I didn't get a word wrong. He thought about it for a bit, and he gave me the ship. And he sat down, and he let go of all of it, and then it was only a coat.\n\nI've got the ship. I'm going to see about some oxen.",
      U, nxt="bkw_old_mother_tarn"),
    Q("bkw_old_mother_tarn", "Old Mother Tarn", ALDITH, "Tarn-Keeper's", 22, 24,
      "There's only her left. You'd think I'd know what to tell you, wouldn't you? I've got her in my name. My grandmother used to talk to her while she swept. She said that Tarn never asked for anything, and that you wanted to watch people like that, because one day they'd stop. She's called in every drop that she ever gave. The whole sea came with it. She can't hold that. She'll split this hill, and it'll all go down at once, and there's a town at the bottom. "
      "You'll have to make her let go. She won't hear anybody until she does. Go up to the top step, and don't be kind too early.",
      [boss("Old Mother Tarn, Who Wants It Back", C)],
      "Come back and tell me what she looks like. We've only ever had the one side of the conversation.",
      "She's put it down, then. She's just sat there? What did she say?\n\n'Is it the first of the year?'\n\nOh, you poor old thing. Give me a minute, would you? Then we've got to decide what we're going to do, and there's two of us up here with very different ideas, and I'm afraid it's you who she's met.",
      U),
    # ================================================================ the choice
    Q("bkw_thank_you_for_the_loan", "Thank You for the Loan", ALDITH, "Cup-Bearer's", 22, 24,
      "I want to do it properly. I want a cup from everybody. She gave it to the whole valley, so it ought to be the whole valley that says it. If she knows that somebody's coming, then I think that she'd let it run down again. She never wanted it. She wanted the visit! But it'll be every year. It'll be in the snow, for ever, and we'd have to mean it, and I'm fifty, and I've got a bad hip. "
      "Take the cup round for me. Start from Millward, and then do Cider Neck, and then the harbor, and then the poor souls on the Wrong Bank. Then bring it up here, and don't spill it.",
      [steps([(62, 151, "They're queuing at the well. Granny Una's at the front, in her good hat. She dips a thimble in, and she tips it into the cup, and she says it, and everybody else moves up."), (176, 100, "Rosamund puts in a drop, and then she looks round, and she puts in a drop of cider. \"She'll be cold,\" she says."),
              (134, 196, "Edwin Cold hasn't got any water. He looks in the book. Then he goes out over the mud, a very long way, and he comes back with one spoonful, and he hasn't spilled it."), (60, 90, "Martha's got a jug. Across the river her husband's got one as well, and he pours it in on his side, and she catches it on hers.")],
             "Carry the cup to Millward, then to Cider Neck, then to Low Harbor, and then to the Wrong Bank", V, wrong="It's slopped over the side. You'd better go back to the well at Millward, and start again.")],
      "If you carry it round, then that's what we're doing. I won't let you go back on it, and nor will Una.",
      "It's heavy, isn't it? It's only a cup.\n\nWe all went up together. I tipped it in, and nobody knew what to do, and then Una said it, and she's got a voice like a gate. The water went still. It's still now. Go and look at it! You throw a stick in, and it just sits there, turning round, as if it's thinking. Ifeoma says that it'll be a year or two before it makes its mind up. We've got time. There was cake.",
      U, requires_quests=["bkw_old_mother_tarn"], excludes_quests=["bkw_let_her_have_it"], nxt="bkw_ask_a_mill"),
    Q("bkw_let_her_have_it", "Let Her Have It", IFEOMA, "Riverkeeper's", 22, 24,
      "I'm going to say something, and Aldith's going to be cross with me. Why does she have to give it back? She did it for nine thousand years, and she's tired! She could keep the river. It could go up for a change. It isn't hurting anybody now that she's let the sea go, it's only the wrong way round, and people have got used to it. The mill still turns. Everybody wants to put it right, and nobody's asked her if she'd like a rest. "
      "The Haulage lot don't want it right either, they want it faster. They're bringing up a pump of their own tonight. If you think that she ought to be let alone, then stand at the Fork with me, and tell them so.",
      [stand("bkw_hold_the_fork", "Stand at the Fork, and don't let the new pump past")],
      "Once you've stood there you've picked. I'd rather say it now than after.",
      "Did you see her take it? She was so gentle!\n\nI told her. I went up to the lip, and I felt very silly, and I said, 'It's all right. You have it.' And it rained, only on me, and it was warm. We've put a chair up there. Aldith's going to go up and sit with her on Sundays, and she won't be taking anything, and she won't be asking for anything. She says that it's the oddest job she's ever had. She's bought a new broom.",
      U, requires_quests=["bkw_old_mother_tarn"], excludes_quests=["bkw_thank_you_for_the_loan"], nxt="bkw_ask_a_mill"),
    Q("bkw_ask_a_mill", "Ask Miller Reed", CRANK, "Millstone", 21, 24,
      "So that's what it was. A cup of water! I've been thinking about it all night. I'm a miller. I've taken a river's living off it since I was a boy, and it's never crossed my mind that there was somebody on the other end. There's another mill, in Tarren Mill. It's the biggest wheel in the hills. I know Aldous, we were apprentices, and he's never looked up from his flour in his life. "
      "There's got to be somebody at the top of his as well. Take him this letter, would you? And there's a cup with it. I don't want him to find out the way that we did.",
      [deliver("bkwq_mill_letter", "Take the letter and the cup to Miller Aldous Reed, in Tarren Mill")],
      "He'll say that he's busy. He was busy at his own wedding.",
      "It's from Crank? He owes me for a millstone.\n\n'Dear Aldous, who's at the top of yours?' What does he mean, who? It's a hill. It's got a spring on it. My mother used to go up there on...\n\nI'd forgotten that. I'd forgotten it completely. She'd put her good shoes on. Leave the cup, will you? I'm shutting early.",
      V, turn_in_npc_id=REED, grant_items=carry("bkwq_mill_letter", "Letter With a Cup in It", "The cup's got a chip, and it's been wrapped up in a flour bag.")),
    # ================================================================ Millward
    Q("bkw_not_speaking", "Not on Speaking Terms", DORRIT, "Barrel-Side", 18, 20,
      "I've had enough of herring. I've had it for breakfast. If I've got to cook what the river gives me, then I'd like it to be an eel. They've come up from the harbor, and they've gone round all of my bends the wrong way, and it's done something to them, and they're all twisted up like a bit of rope. It makes them tender! It's the only good thing to come of it. "
      "Get me half a dozen from the bank. You'll want to hold it behind the head, and the head's at whichever end is biting you.",
      [fetch("bkwq_eel", 6)],
      "I've got onions, and I've got butter, and I've got no patience.",
      "Isn't that lovely? Look at that, it goes round to the left.\n\nI'll do them slowly. Tell Gideon that he's having some, and tell him that it isn't fish. He'll know that I'm lying, and he'll eat it, and neither of us will say a word.",
      V, nxt="bkw_the_mackerel"),
    Q("bkw_the_mackerel", "It's Found Me", GIDEON, "Landlocked", 18, 20,
      "Dorrit sent you? Is it eel? Leave it there. I'm going to tell you something, and I'd thank you not to spread it. I was thirty years on the boats, and I lost a brother to it, and I said, 'That's the last that you'll have off me.' I moved here because it's got no view. And every morning, there's a knock. There's something on that step. It isn't always a mackerel. It's found me, and it wants the other one. "
      "I sit up with a pan. I'm sixty, and I'm still not ready. Would you stand out there tomorrow, when it comes?",
      [stand("bkw_the_step", "Stand on the bank by Gideon's cottage at five in the morning")],
      "It knocks low down. You'll know it when you hear it.",
      "It brought me what?\n\nThat's a clasp knife, and it's got two letters on it, and I cut them. I gave him that when he was nineteen.\n\nIt's been trying to give it back. It's come thirty miles up a hill, every day for a year, with whatever it could carry, until it found the right one, and I was hitting it with a pan.",
      V, nxt="bkw_no_view"),
    Q("bkw_no_view", "A Room With a View", GIDEON, "Homeward", 18, 21,
      "I've had a think. That little crab's still sat on the step, and I've given it a saucer. I'd like to go down to the harbor. I'd only stay for a day. I'd like to stand there, and say his name, and there ought to be some water when I do it, even if it's a long way out. Edwin Cold was his friend. He was alive then. I don't suppose that he'll know me. "
      "I can't just turn up, not after thirty years. Would you take him the knife, and see what he does?",
      [deliver("bkwq_knife", "Take the clasp knife to Harbormaster Edwin Cold, in Low Harbor")],
      "If he's not sure, then you can tell him that Gideon still can't swim.",
      "It's Eddie Saltmarsh's knife. We had the same name, near enough, and they called us the two Neds.\n\nHe's up there? He's been thirty miles up the road for all this time, and I've been here ringing a bell? Tell him that there's a chair. Tell him that high water's at ten past six, and there won't be any, and I ring it just the same.",
      V, turn_in_npc_id=EDWIN, grant_items=carry("bkwq_knife", "Eddie's Clasp Knife", "It's been in the sea for thirty years, and somebody's kept it oiled.")),
    Q("bkw_carriage_paid", "Carriage Paid", QUIMBY, "Halfsack's", 18, 20,
      "I had a perfect system. I'd write 'Halfsack, Millward' on a barrel, and I'd have it dropped in at the harbor, and it'd come to my door. It was the finest thing that's ever happened to a shopkeeper! And now there's a pack of rustlers at the Falls with hooks. They pull my barrels out, and they sell them back to me, and yesterday they'd put the price up. I paid it. I was so ashamed. "
      "They're my barrels. They've got my name on! Get some of them back, and give the lads a clip round the ear.",
      [fetch("bkwq_barrel", 5), kill("Barrel Rustler", 5, zone=V)],
      "You'll know the good ones, because they slosh.",
      "This one's nails, and this one's lamp oil, and this one's...\n\nThis one's not mine. It's somebody's whole kitchen. There's a rolling pin, and a tin with a birthday cake in it. I've had things like this turn up all year. I've got a shed full. I've been telling myself that I'd look into it.",
      V, nxt="bkw_somebody_elses"),
    Q("bkw_somebody_elses", "Somebody Else's", QUIMBY, "Lost-Post", 18, 21,
      "It's been on my conscience. I've got a shed full of things that weren't for me, and I've put them in rows. There's a wedding dress. I thought, 'Well, they'll come and ask.' But how would they know to? They'd look out to sea. There's one that I can't stop thinking about. It's a box of letters, and they're all from the same man, and they're tied up in blue, and he's drawn her on the back of the top one. I know her! She stands by the tombs in the Sepulcher, and she cries, and nobody knows who it's for. She doesn't know either. I've sold her a candle. "
      "I'm a gnome who sells string. I can't be the one who's got this. Would you take it to her?",
      [deliver("bkwq_letters", "Take the box of letters to The Mourner, at the Sepulcher")],
      "I haven't read them. I did read the top one, and I'm sorry.",
      "I don't know this writing. I don't think that I do.\n\nIt says 'Dear Nora' at the top. Is that me? He says that it's raining, and he says that the cat's had her kittens in his hat, and he's going to have to go to church in the other one.\n\nIt's Will that I've been crying for. All this time I'd got the crying, and I'd lost the rest of him. I'm not going to stop, I don't think. But I know who it's for now, and it isn't half as heavy.",
      V, turn_in_npc_id=MOURNER, grant_items=carry("bkwq_letters", "Box Tied Up in Blue", "The ink's run a bit on the top one. You can still read it.")),
    Q("bkw_a_lesson", "A New Lesson", TABITHA, "Schoolroom", 18, 21,
      "I've got a diagram. It's got a cloud, and a mountain, and an arrow. I've taught it to every child in this valley, and I taught it to some of their parents, and in the middle of it last spring a very small girl put her hand up and said, 'Miss, it isn't.' I looked out of the window, and it wasn't. I pulled the blind down. I've not raised it since. "
      "We've done nothing but spelling for a year. They know that I'm hiding from it. What would you tell them?",
      [ask("ask")],
      "I'm open to anything, so long as it hasn't got an arrow.",
      "They've got forty-one ideas, and some of them are very rude about the moon.\n\nLittle Annie said that perhaps it had left something at home and gone back for it. I wrote that on the board. I've taken the diagram down, and I've put her one up, and she's drawn the river with a hat on.",
      V),
    Q("bkw_the_willows", "They Think You Mean It", ISOLDE, "Willow-Tender's", 18, 21,
      "There are nine willows on the east bank, and I planted them. They used to lean downstream, with their hair in it. Now they've turned right round. It's taken them a year, and I could hear them do it, at night, it sounded like somebody getting up out of a chair. They're drinking the salt, and they're too well-mannered to stop. I need something that'll draw it out of them. "
      "Mageroyal would do it, steeped in the cold. It grows all over this valley. Bring me some, and while you're about it there are crabs in the roots.",
      [gather("herb_mageroyal", 5), kill("Homesick Crab", 5, zone=V)],
      "Pick it with the dew on, if you can. It's got more to say.",
      "I've done all nine. I sat with the oldest one until the morning, and it let out a breath, and there was a crust of white all down its side like a tide mark.\n\nThey're still leaning uphill. I've asked them about it. I think that they know something, and they'd like us to catch up.",
      V),
    Q("bkw_green_hinges", "Green Hinges", GRETA, "Salt-Proof", 18, 21,
      "It gets into everything. It's in the hinges, and it's in the nails, and I had the bell off the school come in last week, and it was as green as a frog. I can't keep the sea off iron. I tried grease, and I tried paint, and I tried shouting. What I want is tin. You dip the whole thing in it, and it's like putting a coat on. "
      "There's good tin in these hills, and the ore's right on the top where the river's washed it. Bring me a load. I'll start with my own front door.",
      [gather("ore_tin", 8)],
      "Watch the ones by the bank. If it's got legs, then it isn't tin.",
      "That'll do the school, and the inn, and the gate at the harbor. Edwin's asked me twice.\n\nDo you know what I did? I hung the door, and I shut it, and it went 'click'. I opened it again. I did it about forty times. Nell came over to see if I was all right.",
      V),
    Q("bkw_from_the_top", "Boars in the Cider Cellar", NELL, "Cellarer's", 18, 20,
      "I keep the good ale in the cellar. It's cool, and it's dark, and when it rained the water used to come up through the floor, so I had it all on shelves. That was very clever of me. Now it comes in at the ceiling, and it goes along the shelves first, and it's got shrimps in it. The boars at Cider Neck are worse. They've had so much of Rosamund's windfall that they're singing, and three of them came in here last night and one of them sat down. "
      "Go and see to the boars, would you? I'll do the shrimps. I've got a jug.",
      [kill("Cider-Drunk Boar", 7, zone=V)],
      "They're very affectionate. That's when they're at their most dangerous.",
      "It's been lovely and quiet. I had a gentleman in who only wanted a chair.\n\nI'll miss the singing a bit. There was one who did harmonies.",
      V),
    # ================================================================ round about
    Q("bkw_waving", "Waving", MARTHA, "Ferriby", 18, 20,
      "It was a ford when I came over. You could do it in clogs. I fed the hens, and I turned round, and there was a river in it. That was in the spring. He's over there, that's him, on the step. We wave in the mornings, and we wave at night, and he holds things up to show me. He held up a cake last week. It hadn't risen. I can't swim, and he can't row, and there's a bridge now but it's a mile round and I've not been able to leave the hens, not with those crabs. "
      "I know that it's stupid. Get rid of the crabs, and I'll go home.",
      [kill("Homesick Crab", 8, zone=V)],
      "There's one that's got a hen's bonnet on. That one started it.",
      "Will you watch the hens for ten minutes? I've got my good coat on. I don't know why I'm frightened, he's only my husband.\n\nI've got so used to him being small.",
      V, nxt="bkw_the_cake"),
    Q("bkw_the_cake", "The Cake", MARTHA, "Homecoming", 18, 20,
      "I went over the bridge, and I got as far as the gate, and he'd gone. He'd set off round the other way, to come and find me. He'd been building up to it as well! We'd passed each other, on the two sides of the same river, and we'd both got our good coats on. I ran all the way back, and here I am, and there he is, on my step, and he's waving. "
      "I'm not moving. I'm going to stand right here. Take him this, he's by the inn in Millward, or he will be when he works it out. Nell will know what to do. Tell her to tie him to something.",
      [deliver("bkwq_scarf", "Take Martha's scarf to Innkeeper Nell Tunbridge, in Millward")],
      "It's a very recognizable scarf. I knitted it.",
      "He's in the kitchen. I've given him a job. If I give him potatoes to do then he'll not wander off.\n\nHe's got a cake with him, in a tin. He's been carrying it about since the morning. I'll walk him over to her myself, on my arm, and I'll not let go of him until she's got hold of the other one.",
      V, turn_in_npc_id=NELL, grant_items=carry("bkwq_scarf", "Martha's Scarf", "It's orange, and it's about nine feet long, and you could see it from the moon.")),
    Q("bkw_the_best_cider", "The Best Cider", ROSAMUND, "Pike's", 18, 21,
      "I ought to be ruined. There's sea in the roots, and it's right up in the apples, and you'd think it'd taste like a boot. It's the best thing I've ever made. It's sharp, and it's a bit wild, and there's something at the back of it like standing on a cliff. I sold eleven barrels to the Undercity, and they can't taste anything, and they asked for more. But there's a gull. It thinks that the bridge is its own. It's had my hat, and it's had my lunch, and it won't let the carts across. And while the barrels are standing there the boars get into them. "
      "I've got a load that's due out on Thursday. I'd like my bridge back. The hat's up to you.",
      [kill("The Gull That Owns the Bridge", 1, zone=V), kill("Cider-Drunk Boar", 4, zone=V)],
      "Don't take any food up there. Don't even think about any.",
      "That's the first cart over since the harvest! I've named the barrel after it. It's called Old Screamer.\n\nIf the river goes back to how it was, then I suppose that I'll go back to how I was as well. It was a perfectly nice cider. I sold it to people who were thirsty.",
      V),
    Q("bkw_one_night", "It Was Only the One Night", SILAS, "Wheatley's", 19, 21,
      "The sea came over that wall in the night, and it lay on my barley, and it went off again in the morning. It was only the once. My dad's scarecrows were stood in it up to their necks. I came out the next day, and they'd turned round. They'd all been facing out, and now they were facing the house. They've been getting a bit nearer. I've not told my wife. "
      "I stuffed three of those myself. I'd like them to stop. And bring me some of the straw, because I want to see how far in it's gone.",
      [kill("Salted Scarecrow", 7, zone=V), fetch("bkwq_straw", 4)],
      "Don't let one get behind you. I know how that sounds.",
      "It's salt right through. There's no straw in this at all. It's only the shape of straw.\n\nI've been thinking that they were coming for us. But they'd got their backs to the wall, hadn't they? They were between it and the house. They'd turned round because it was behind them. I think that they were walking home.",
      V, nxt="bkw_what_grows"),
    Q("bkw_what_grows", "What Grows in Salt", SILAS, "Samphire", 19, 22,
      "I'm not leaving. My wife's asked me, and I've said no, and we've stopped talking about it. But there's nothing that'll grow in this. I've put in beans, and I've put in turnips, and I've put in some very expensive clover. That Earth lady went by with her tripod, and she stopped, and she said that at home there's people who farm the salt. They've got a grass for it! I couldn't understand her drawing. "
      "Would you ask her for me? I'd go up, but I've got a cow that worries.",
      [deliver("bkwq_soil", "Take the bag of white soil to Ifeoma Okonjo, at the Fork in the Headwaters")],
      "It's heavier than you'd think. That's the trouble with it.",
      "I remember him. He had such a nice cow.\n\nThis isn't dead, it's only different. In Badagry we'd have had this under samphire in a month, and you'd sell it to a hotel. I'm going to draw it again for him, and I'll write on it this time. Tell him to stop trying to get his field back. Tell him that it's a new field, and it's a good one, and nobody's farmed it before.",
      V, turn_in_npc_id=IFEOMA, grant_items=carry("bkwq_soil", "Bag of White Soil", "There's one green thing in it, about as big as an eyelash.")),
    Q("bkw_message_in_a_bottle", "Whoever's Downstream", "item:bkwq_bottle", "Bottle-Finder's", 18, 21,
      "It's a bottle with a letter in it, and it was thrown off a rock near Southshore. It says, 'To whoever's downstream. My ship was the Maiden's Grace. There were two of us in the convoy, and the other was the Maiden's Patience, and I saw her go by the point with all of her lamps lit, and I never saw her again. If she's down there with the rest of us, then please tell me, and I'll stop looking.' It's signed 'Ilsa Roane'. "
      "It went into the sea, and it came up a river. The Patience did the same thing. There's a first mate up in the Headwaters who'd want to see this.",
      [deliver("bkwq_bottle", "Take the letter to First Mate Perpetua Voss, by the ship in the Headwaters")],
      "You put the cork back in. It's come a long way, and it's nearly there.",
      "Is Ilsa really alive? She was the bosun on the Grace. We used to signal to each other across the water at supper time, with a lamp, just rude words.\n\nShe thinks that we're drowned. She's sat on a beach and she's been thinking that for a year, and I'm on a hill with two hundred and eighty tin baths. I've got to sit down. Have you got a pen?",
      V, turn_in_npc_id=VOSS, nxt="bkw_rude_words"),
    Q("bkw_rude_words", "Rude Words", VOSS, "Lamp-Signal", 20, 24,
      "I've written it four times. I keep putting 'I hope that this finds you well', and she was a bosun, she'd throw it in the fire. So I've done it the old way. It's all in dots. It's the rudest thing that I know, and she taught it to me. And you'd better take her a button. I'd like her to have a few of them, from the lads who stayed on. She knew them all by name, and they'd like it better than being shouted at by me. "
      "Get what you can off the deck, and go down to Purgation Shore. It's in Hillsbrad, right out on the point.",
      [fetch("bkwq_button", 4), deliver("bkwq_signal", "Take Voss's signal to Castaway Ilsa Roane, on Purgation Shore in Western Hillsbrad")],
      "Don't let anybody else read it. There's a priest at Southshore who can do lamp code.",
      "Is that dots? Who in the world still...\n\nPerpetua Voss, you absolute...\n\nSo she's alive! Well, she's not, but she wasn't before. Give me that. I've been looking at that water for so long that I can see it with my eyes shut. And they're up a hill? They went up a hill?\n\nThis one's Tom's. He always had one hanging off. I'm going to need a coat, and I'm going to need you to point.",
      U, turn_in_npc_id=ILSA, grant_items=carry("bkwq_signal", "Page of Dots", "You don't know lamp code. You can still tell that it's very, very rude.")),
    Q("bkw_free_haulage", "Free Haulage", LUNN, "Wayfarer's", 20, 22,
      "I've walked nine rivers from the bottom to the top. It's what I do. I've got a stick with a notch in it for each. You see all sorts of people by a river, and I've never had to pay one for it before. There's a gang of goblins on the Gap, and they want a silver for the path, and it's a silver to look at the water. They gave me a receipt! The Upriver Haulage Company. They've not built anything. They've just stood next to it. "
      "I can't abide it. Knock some of them down, and bring me the receipts, and I'll post them to somebody important.",
      [kill("Haulage Toll-Man", 7, zone=U), fetch("bkwq_receipt", 5)],
      "I'd do it myself, but I'm supposed to be on holiday.",
      "Do you see that smile? It's in the box where the cost goes. That's somebody who thinks that he's got something for nothing.\n\nI've walked nine of them, and I'll tell you what I know. There's always somebody at the top who's paying for it.",
      U),
    Q("bkw_paid_by_the_ton", "Paid by the Ton", SKIZZ, "Skizz's", 21, 23,
      "Before you say it, I know. I know what they think of me. But I'm not Haulage any more! I started it. It was only me, and a raft, and a good idea. Then I took on a ganger, and he took on some more, and they had a meeting, and I wasn't asked. The ganger's called Brakk, and he gets paid by the ton, and he doesn't care what of. He's cutting down the top of the hill to have something to send. I only wanted to move a few baths! "
      "They've got my raft. Get the gangers out of there, and get Brakk, and I'll go straight. I mean it. I've bought a tie.",
      [kill("Haulage Ganger", 6, zone=U), kill("Ganger Brakk, Paid by the Ton", 1, zone=U)],
      "He's very strong. I hired him for it. I've thought about that a lot.",
      "I've got the raft back. It's smaller than I remembered.\n\nI've had an idea, and it's completely honest, so stop me if I'm doing it wrong. There's all that stuff lying about up here that's come from somewhere. People would like it back. What if you moved it for them, and they paid you what it cost? And that was all? I feel sick. Is this what it's like?",
      U),
    Q("bkw_they_wont_drink", "They Won't Drink It", ANGUS, "Dunmoor's", 20, 22,
      "I've two hundred sheep, and I've got six springs, and there isn't one of them that'll put its nose in. I've had to carry water up from the rain barrels. It's not the salt, I tried them on the sweet one. They just look at it. You'd think that it was somebody's bed. And now the crag rams have come down, because they're not so fussy, and they've had my hurdles over, and they've got into the fold. "
      "They're a bad influence. Drive them off, and bring me back some of the wool, and then at least I'll have something to show for it.",
      [kill("Crag Ram", 7, zone=U), fetch("bkwq_wool", 5)],
      "They'll come at you downhill. So don't be down the hill.",
      "That's good stuff, that. That'd keep the rain off a church.\n\nI had a thought while you were gone. It's not that they're afraid of it. When there's somebody poorly in the house, you don't go in and help yourself out of the larder, do you? You'd knock first. I think they're waiting to be asked.",
      U, nxt="bkw_the_top_one"),
    Q("bkw_the_top_one", "The One at the Top", ANGUS, "Summit", 21, 23,
      "There's one ram up there that I've never got near. He was old when I came. He stands above Lamb's Spring, and he looks down on the whole of it, and he's been stood there since the day that it turned, and he hasn't let a living thing go past him to the water. He put my dog in a tree. I thought that he was only being a ram. But he's thin. He's not been eating. I think that he's guarding it, and I think that it's killing him. "
      "He won't be moved. You can't tell a ram that it's the end of his shift. I'd sooner that it was quick, and that it was somebody who knew what he was doing it for.",
      [kill("The Ram at the Top", 1, zone=U)],
      "Take your hat off after. I'd do it myself.",
      "I went up, and I built him a cairn. There's a bare patch there, where he stood. It's got four holes in it as deep as your hand.\n\nI had the flock with me. They went by him, one at a time, and they went down to the spring. And they drank.",
      U),
]
