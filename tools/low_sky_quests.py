"""The Low Sky's quests, talks and scripted fights (docs/low_sky_brief.md). Read by tools/low_sky_data.py; half of them have something to kill or gather in them."""
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss, carry, deliver, gather

SKY, QUARTER = "The Low Sky", "The Dark Quarter"
L, D, CB, FL, SP = "low_sky", "dark_quarter", "cabinet_of_stars", "flue", "spinning_room"
(BERTA, FIZZ, ORLA, ANSELM, HESPER, OSK, MAJA, BRANNOCH, THESS, EMMET, VESNA, PELL, DIGBY) = ("lsk_innkeeper", "lsk_shop", "lsk_smith", "lsk_chart", "lsk_ferry", "lsk_lamps", "lsk_caver", "lsk_cook", "lsk_moss", "lsk_count", "lsk_owl", "lsk_glass", "lsk_bones")
PRIYA = "bn_geologist"
KRAGH, LUKA, NAN, NIX, TILDA, IONNA, PERRIN = "lsk_shaft", "lsk_luka", "lsk_nan", "lsk_nix", "lsk_tilda", "lsk_silk", "lsk_perrin"
AYER, SIGRUN = "kg_dr_ayer", "tp_sigrun"

STARTER_DROPS = {"Star-Taker": [("lskq_label", "Label With Nothing Tied to It", "It says '40,012' in beautiful writing. The number's been crossed out, and then it's been written in again.", 0.25)]}
STARTER_IDS = {"lskq_label": "lsk_forty_thousand_and_twelve"}
FETCH_DROPS = {
    "Lamp Eel": [("lskq_eel", "Cross Eel", "It's still lit. It's very cross.")],
    "Causeway Owl": [("lskq_quill", "Silent Feather", "You drop it on the table, and it doesn't make a sound. You do it again, to make sure.")],
    "Dust Moth": [("lskq_dust", "Pinch of Wing Dust", "It's blue, if you hold it up in the dark.")],
    "Silk-Mite": [("lskq_silk", "Hank of Roof Silk", "It's as light as breath, and it's warm.")],
    "Assistant Counter": [("lskq_key", "Case Key", "It's a very small key. There must be a very great many very small locks.")],
    "Roof-Dropper": [("lskq_hook", "Climbing Claw", "It'd hold your weight, and it held theirs.")],
}
CALLED = {"Lamp Eel": "eels", "Blackwater Clinger": "clingers", "Causeway Owl": "owls", "Wick-Snatcher": "wick-snatchers", "Dripstone Walker": "dripstone", "Roof-Dropper": "roof-droppers", "Bailiff of the Count": "bailiffs", "Star-Taker": "star-takers", "Dust Moth": "dust moths", "Silk-Mite": "silk-mites",
          "Dry-Lake Digger": "diggers", "Patch of Dark": "patch of dark", "Soot Bat": "bats", "Chimney Crawler": "crawlers", "Nursery Grub": "grubs", "Something Half Done": "half done", "Miss Pinn, Who Does the Labels": "Miss Pinn", "The Astronomer Royal, Still Counting": "the Astronomer Royal",
          "Auntie, Who's Nearly Done": "Auntie", "Bailiff Morrow, With the Big Net": "Bailiff Morrow", "The One That Wouldn't Keep Still": "wouldn't keep still", "The Night Porter": "Night Porter", "The Jar That Was Left Open": "jar", "Whoever Put the Cork In": "put the cork in"}

FIGHTS = {
    "lsk_lids_on": dict(zone=SKY, at=[134, 100], radius=5, level=45, waves=[["Wick-Snatcher", "Wick-Snatcher"], ["Wick-Snatcher", "Wick-Snatcher", "Causeway Owl"], ["Wick-Snatcher", "Wick-Snatcher", "Wick-Snatcher"]], where="the east side of Lampblack, by the winch",
                        intro="Osk takes the lid off the big lamp. After all this time in the dark it's like being shouted at. Out on the causeway, somebody says, 'Would you look at that.'", between=["\"There's more on the planks,\" says Osk. \"They can't help it. They're like moths.\"", "Somebody shouts at him out of the dark. \"You'd light it for them, and not for us?\""],
                        won="Osk puts the lid back on. It takes a minute, and then the stars come out again, a few at a time. He counts them. He doesn't say what he got."),
    "lsk_first_flight": dict(zone=QUARTER, at=[168, 52], radius=5, level=47, waves=[["Star-Taker", "Star-Taker"], ["Bailiff of the Count", "Star-Taker", "Star-Taker"], ["Bailiff of the Count", "Bailiff of the Count", "Star-Taker"]], where="the Nursery, in the Dark Quarter",
                             intro="The bundle on the ground has started to split down one side. There's a light coming out of it. Behind you a man in a tall hat says, 'That's Company property.'", between=["There's a wing out. It's wet, and it's creased like a letter, and it's shaking.", "\"Hold it down!\" shouts the bailiff. \"It'll hurt itself!\" You think that he means it."],
                             won="It sits there, and it dries. It's as big as a door, and it's blue, and it's got a star on each wing. Then it goes straight up. You hear it hit the roof. You hear it try again, a bit further along."),
    "lsk_cork_out": dict(zone=SKY, at=[30, 42], radius=5, level=46, waves=[["Causeway Owl", "Roof-Dropper"], ["Bailiff of the Count", "Bailiff of the Count"], ["Bailiff of the Count", "Bailiff of the Count", "Star-Taker"]], where="the mouth of the Flue, on the Kettle",
                         intro="Luka's got a rope round the cork, and he's singing something to pull to. On the causeway there's a line of tall hats, and they're coming at a run.", between=["\"It's definitely moving!\" shouts Luka from the end of the rope. \"No, that's only me!\"", "The wind's started. It's only small, and it's got sage in it. One of the bailiffs has stopped, and he's taken off his hat."],
                         won="There's a noise like the biggest bottle in the world. Then there's the wind. Then they go over your head, one, and ten, and then more than anybody could count, and they all go up the Flue like sparks up a chimney."),
}
#: (label, answer). The ids an objective names are the right ones; the rest are there to be wrong
TOPICS = {
    "lsk_one_less": {
        "bright": ("\"They were the brightest ones.\"", "I thought so too, and I went back and looked. The Lost Button was hardly there at all. You could only see it if you looked next to it."),
        "north": ("\"They were all in the same part of the sky.\"", "They're from all over it. It only looks like one place now because there are so many gone."),
        "old": ("\"They were all the oldest ones on the chart.\"", "They're the oldest ones.\n\nThey're in my grandfather's writing, every one of them. There isn't one that's gone that wasn't on the first page. You'd expect that, if they were burning out like candles. But candles don't start by getting brighter, do they? These did. I've got it written down. They all got brighter for a week."),
        "names": ("\"They'd all got silly names.\"", "They've all got silly names! There's one up there called Uncle's Elbow. It was a very long winter."),
    },
    "lsk_what_drips": {
        "water": ("\"It'll be the damp coming through.\"", "I had it in a glass for a week. It didn't dry out. It set, like glue, and then I couldn't get it off the spoon."),
        "light": ("\"It's the light, running off them.\"", "That's lovely, and I'd like it to be true. Light doesn't stick to your fingers, though."),
        "silk": ("\"It's silk. Something up there's making silk.\"", "It's silk.\n\nOh. So they've got mouths, then. They've got mouths, and they've been up there eating, and getting bigger, and now the big ones have started to spin. They're not stars. They're babies.\n\nThey aren't going out at all. They're only shutting their eyes."),
        "tears": ("\"They're crying.\"", "You've been talking to the widow. I wouldn't laugh at her, mind you. She's the only other person in this town who thinks that they're somebody."),
    },
    "lsk_hats_off": {
        "lake": ("\"Throw him back in.\"", "I'd got as far as the door with him. He said 'thank you for the soup', and I couldn't do it."),
        "home": ("\"Send him back to the Company.\"", "They'd give him another net. They've got a cupboard full of them."),
        "job": ("\"He's good with a pole, and he knows every star on that roof. So give him a lamp round.\"", "He does, you know. He told me the name of the one that's over my bed, and I'd never asked.\n\nA lamp round. It's the same walk that he does now, near enough. Only he'd be putting the dark back for people, instead of taking the lights off them. I'll have to find him a smaller hat."),
        "fine": ("\"Make him pay for the coat.\"", "It was a horrible coat."),
    },
    "lsk_the_last_line": {
        "wrong": ("\"You've counted it wrong, sir.\"", "Emmet says that he said that to him once. He lost his lamp for a month."),
        "stars": ("\"They still go round without you, you know.\"", "He'd know that. That's what broke his heart in the first place, that they'd go and do that."),
        "come": ("\"Come up and see. The old ones are still there. They've only moved over a bit.\"", "I couldn't have said that. I'd have shouted.\n\nThey've only moved over a bit. Ten thousand years, and there wasn't anybody who'd just go down there and tell him. I've got nineteen years of his numbers in a box. I think that I'll keep them. It wasn't the stars' fault, and it wasn't really his."),
        "thief": ("\"You're a thief and a murderer.\"", "He is, I suppose. He'd have written it down, and put the date."),
    },
}

QUESTS = [
    # ================================================================ the way in
    Q("lsk_eyes_like_plates", "Eyes Like Plates", AYER, "Lamplit", 43, 46,
      "I had a patient last week, and his pupils were the size of plates. He'd come up out of a shaft in the Badlands, and he couldn't bear to have the curtain open. He wasn't mad. He asked me if any of our stars had gone out. I said that they hadn't, and he cried, and he went back down. He left his climbing log on my table. It's in Slovenian. I'm not from there, but I know what a caving club is, and I know what 'nine names' means, and one of them's been crossed out. "
      "Somebody down there's from home. Would you take it back to them? It's in the south of the Badlands, and there's a ladder.",
      [deliver("lskq_log", "Take the climbing log down the shaft in the Badlands South, to Maja Kovac in Lampblack")],
      "Don't try to do anything clever until your eyes have had an hour.",
      "That's Tomaz's log! He went up on Tuesday, and he said that he'd be a day.\n\nHe came back, and he hasn't said a word since. He only sits there and looks at the roof. So there's a sky up there, and it's a real one, and none of it's gone out? I don't know if that's better or worse. You'd better sit down, you can hardly see me, can you?",
      L, turn_in_npc_id=MAJA, nxt="lsk_lids_on_q", grant_items=carry("lskq_log", "Caving Club Log", "There are nine names on the first page, and a drawing of a sandwich.")),
    Q("lsk_lids_on_q", "Lids On", OSK, "Lidded", 43, 45,
      "You've met the caver, so you'll have heard. The stars are going out. It was one a month, and now it's one a night. There's a gang out on the Hook, the wick-snatchers, and they go round pinching lamps, and half this town thinks that they've found a way to pinch the big ones. I don't know. But I know how to find out. I'll take the lid off the harbor lamp. If there's a thief within a mile then he won't be able to stop himself. "
      "I'd like somebody next to me when they come. I'm not as quick as I was, and I can't see a thing with it lit.",
      [stand("lsk_lids_on", "Stand with Lamp-Warden Osk while he lights the harbor lamp")],
      "Don't look straight at it. You'll be seeing it until Thursday.",
      "They're lamp thieves. That's all that they are. I had one by the collar, and I asked him about the stars, and he said, 'We thought that it was you.'\n\nThey're frightened of it as well. They've only been trying to get enough lamps together for when it's all gone. I gave him one. Don't tell Fizzgrin.",
      L, nxt="lsk_the_heron"),
    Q("lsk_the_heron", "The Heron", ANSELM, "Star-Reader's", 43, 45,
      "If you're going to be any help then you'll have to learn to read it. It's a lake, and it's a roof, and you can't tell them apart, so you go by the shapes. The town's on the Heron's back. The Kettle's her left wingtip. The Hook's her right. Old Nan's her head, and she's looking north. My grandfather drew that, and people built their houses on it, so now it's true. "
      "Walk her for me. Go to the left wingtip, and then to the head, and then to the right, and look straight up at each of them. Tell me what you can't see.",
      [steps([(28, 46, "It's the Kettle. You look up, and you find the handle, and you find the spout. There's a gap where the lid ought to be."), (124, 22, "You're standing on the Heron's head. There's a ring of small lights here, and there's a dark place in the middle, about the size of an eye."),
              (206, 44, "It's the Hook, and it hasn't got a point on it. You can see where it was. There's something hanging down there, very thin, like a hair on a coat.")],
             "Walk the Heron from the Kettle to Old Nan, and then to the Hook", L, wrong="You've got turned round, and you're looking at the lake. You'd better start again from the Kettle.")],
      "Don't step on any that you see at your feet, or you'll be swimming.",
      "It's the lid, and the eye, and the point. So she can't boil, and she can't see, and she can't catch anything.\n\nThat's not a thief. A thief takes what's nearest. Somebody's gone up there and picked. I'd like you to talk to a man called Slate. He won't want to talk to you.",
      L, nxt="lsk_one_less"),
    Q("lsk_one_less", "One Less", EMMET, "Counter's", 43, 46,
      "Did Anselm send you? I don't count any more. I did it for nineteen years, for the Company of the Count. There's a man out past the Far Light called the Astronomer Royal, and he's been counting that roof for longer than there's been a town. It was forty thousand and eleven. It was always forty thousand and eleven, and we used to have a cake. Then one night I got ten. He made me do it again. "
      "I've got my old books here, and Anselm's got his charts. You've got two good eyes and you're not frightened of him. What have the ones that went got in common?",
      [ask("old")],
      "There's no hurry. It took me nineteen years to ask.",
      "The oldest went first, and they got brighter before they did. I never told him that. I thought that I'd made a mistake.\n\nHe thinks that they're burning out. He can't stand it. That's when he gave us the nets. He said, 'If I'm to lose them, then I'll have them where I can see them.' I put my net down on his desk, and I walked home in the dark.",
      L, nxt="lsk_the_bottom_of_it"),
    Q("lsk_forty_thousand_and_twelve", "Forty Thousand and Twelve", "item:lskq_label", "Miscounted", 45, 48,
      "It's a label for one of the Company's cases, and there's nothing on the other end of the string. It says '40,012'. Emmet Slate told you that there were only ever forty thousand and eleven. There's one more than there ought to be. "
      "He'll want to see this, and he's going to say that it's wrong.",
      [deliver("lskq_label", "Take the label to Emmet Slate, in Lampblack")],
      "You turn it over, and it's got yesterday's date on it.",
      "It must be wrong. It can't go up! It's never gone up, in all the time that there's been anybody to count it.\n\nThat's Miss Pinn's writing, and she doesn't make mistakes. So there's a new one. There's one up there that wasn't there before. It's a very little one, I'd think. I'd like to see it. I'd give it a silly name.",
      L, turn_in_npc_id=EMMET, requires_quests=["lsk_one_less"]),
    # ================================================================ the Dark Quarter
    Q("lsk_the_bottom_of_it", "The Bottom of It", TILDA, "Low-Water", 45, 47,
      "You came by the Far Light? Then you'll have seen where they stop. It's been dark here for a year, and the lake's gone with it, and I've been measuring how fast. It isn't drying up. It's draining, and it's draining because there's something digging holes in it. They're big, they've got claws like shovels, and they came in when the light went out. "
      "I don't mind telling you that I sleep in the boat. Clear some of the diggers out, and mind that patch of dark by the rim. There's more than one of them, and I don't think that it's only dark.",
      [kill("Dry-Lake Digger", 6, zone=D), kill("Patch of Dark", 4, zone=D)],
      "If your lamp goes out all by itself, then you'll want to be somewhere else.",
      "I heard the last one from here. It said something. Did it say something? I've put a peg in.\n\nThere's one more thing, and I haven't written it down, because I don't know what column it goes in. It's been snowing. It's only at night, and it's warm.",
      D, nxt="lsk_warm_snow"),
    Q("lsk_warm_snow", "Warm Snow", IONNA, "Silk-Drift", 45, 47,
      "It isn't snow, it's silk. It comes off the roof, from the places where the stars were. I sold it to a tailor in the Undercity for a month, and he said that it was the best he'd ever had. Then I had a piece in my lap, and I felt it move. I've not got much that works any more, but I know when I've got something alive on my knee. The moss-keeper in town knows about things that drip. "
      "Get some that's fresh. The silk-mites carry it off as soon as it lands, so you'll have to take it off them. Then take it to her, and don't squeeze it.",
      [fetch("lskq_silk", 5), kill("Silk-Mite", 4, zone=D)],
      "If you're holding it and it holds you back, then that's all right. It's only small.",
      "Look at that. I've had a jar of drips on my shelf since the spring, and I've been calling it 'sample nine'. It's the same stuff.\n\nI thought that I was here for the moss. Sit down with me for a minute, and help me to think. I've got a horrible idea, and it might be a lovely one.",
      L, turn_in_npc_id=THESS, nxt="lsk_what_drips"),
    Q("lsk_what_drips", "What Drips", THESS, "Moss-Keeper's", 45, 47,
      "It grows best right underneath the brightest ones. I told you that on the day that you came. I've been here for forty years, and I'd written down 'light'. But it isn't the light, because I put a lid over some, and it still grew. There's something coming off them. It's clear, and it's sticky, and it's a little bit warm, and there's far more of it in the week before one goes dark. "
      "You've been up close to it, and I've only had it in a jar. What do you think that it is?",
      [ask("silk")],
      "I'd sooner be wrong. I'd like you to know that before you start.",
      "They're babies, and they're spinning. They're going dark because they're going to be something else.\n\nAnd there's a man out there with a net, who loves them more than anybody does, and he's putting pins in them. Go to the Nursery. Go now, please. There's one on the ground there that Ionna says has started to split.",
      D, nxt="lsk_first_flight_q"),
    Q("lsk_first_flight_q", "First Flight", IONNA, "Newly-Hatched", 46, 48,
      "Keep your voice down. It's that one there, by the root. It came down on Sunday, thread and all, and I've been sitting with it. I put my hand on it, and it's going like a clock. The bailiffs know. There's one been by twice with a tape measure. They'll come as soon as it cracks, because he likes to have them before they've been handled. "
      "I'm dead, and I've got one good arm. I can hold a lamp. Will you stand here with me until it's got its wings out?",
      [stand("lsk_first_flight", "Guard the hatching star in the Nursery")],
      "It'll want to be let alone. They always do, when it's something big.",
      "Did you see it? I've not breathed for eleven years, and I'd have held it anyway.\n\nIt went up. It went all the way up, and there's a roof there. I can hear it now, going along, knocking. It's looking for the way out. There's got to be one. You wouldn't grow wings if there wasn't anywhere to go.",
      D, nxt="lsk_a_draft"),
    # ================================================================ the Flue
    Q("lsk_a_draft", "If There's a Draft", LUKA, "Draft-Finder's", 44, 46,
      "In the club we've got a rule: if there's a draft, then there's a door. I've been sitting at this hole for a month. There's air coming out of it, and it smells of outside! It's only a little bit, like somebody's got their thumb over the end. You say that there's a thing with wings that wants to go up. I'd like to go up too. I'd like it very much. "
      "It's full of crawlers and bats, and I'm a biology teacher. Go up and see what's blocking it, and if somebody put the cork in then ask him to take it out.",
      [boss("Whoever Put the Cork In", FL), kill("Chimney Crawler", 5, zone=FL), kill("Soot Bat", 4, zone=FL)],
      "I'll hold the rope. I'm good at holding the rope.",
      "He did it because he was cold? It was a hundred years ago, and he had a draft on his neck, so he shut the sky?\n\nI'm going to laugh about that, but not today. So it's a cork. It's only a cork! It's as big as a church, and it's got a ring in the top. I've got four hundred metres of rope, and I've been wondering what for.",
      L, nxt="lsk_forty_thousand_keys"),
    Q("lsk_forty_thousand_keys", "Forty Thousand Locks", EMMET, "Lock-Picker's", 47, 49,
      "You're going to let them out, aren't you? You can't do it yet. He's got four hundred in there, in the Cabinet, and some of them aren't finished. If the rest go and those don't, then they'll be the only ones. I know that building. I know which stair creaks. The assistants have got the case keys on a ring, and the Night Porter's got the front door, and it's Miss Pinn who's got the pins. "
      "I walked out once. I should've walked out with my arms full. Would you go in for me?",
      [boss("The Night Porter", CB), boss("Miss Pinn, Who Does the Labels", CB), fetch("lskq_key", 4)],
      "She'll be very nice to you. Don't let her measure you.",
      "That's her best pin. She used to let us sharpen it, if we'd been good.\n\nI've sent Perrin round to start on the cases. He was on his break outside, and he's a decent lad, he's only slow to make up his mind. There's one in the Pinning Room that's been making a noise. I'd leave that one till last.",
      L, nxt="lsk_keep_still"),
    Q("lsk_keep_still", "The One That Wouldn't Keep Still", PERRIN, "Unpinned", 48, 50,
      "I've got the first gallery open! They're just sitting on the tops of the cases, drying off. It's like being in a cloud. But there's the big one. He hatched with a pin through him, and he wouldn't keep still, and he won't let me near him. He's broken eleven cases, and there's things in the other ones. And somebody's left the lid off a jar in the Killing Jars, and it's got up and it's walking around. "
      "He's in such a lot of pain. I don't think that you can help him. I think that you'd better stop him, and I'm sorry, I can't do it.",
      [boss("The One That Wouldn't Keep Still", CB), boss("The Jar That Was Left Open", CB)],
      "I held the net for that one. I'd like you to know that.",
      "Was it quick? You can say that it was quick.\n\nI've written him a label. I didn't put a number on it. It only says that he was a very good flier. I'm going to hang it up outside, somewhere high.",
      D, nxt="lsk_still_counting"),
    Q("lsk_still_counting", "Still Counting", EMMET, "Royal", 48, 50,
      "There's only the Dome now. I'm not frightened of the Astronomer Royal, I'm frightened of what he'll say. He'll be up there with the glass, and he'll be at about thirty thousand, and he won't hear you come in. He was kind to me, you know. He showed me how to look next to a thing so that you can see it. He watched his whole sky come loose, when the world broke, and he's been trying to hold on to this one with both hands. "
      "He won't stop. I think that he can't. Will you go up and stop him?",
      [boss("The Astronomer Royal, Still Counting", CB)],
      "If he asks you what number you got, then I'd say that you lost count.",
      "He's stopped, then.\n\nI used to think that I'd be glad. What would you have said to him, if he'd have listened? I'd like to write it in the book, on the last line, where the number goes.",
      L, nxt="lsk_the_last_line"),
    Q("lsk_the_last_line", "The Last Line", EMMET, "Final-Count", 48, 50,
      "It's the same book. He started it, and forty of us have written in it, and every page has got a number at the bottom. There's never been a word in it that wasn't a number. I don't think that it ought to end on a number. I've been sitting here since you came back, and I've got the pen, and I can't think how to put it. "
      "You're the last person who saw him. What should somebody have told him, all that time ago?",
      [ask("come")],
      "It's only got to be one line. It's a small space.",
      "I've written it in. It just about fits.\n\nNow there's the rest of them. You'd better go and see the caver, she's got half the town on that rope. But listen to Thessaly first, and listen to Osk. They've been having words about it, and it's going to be you who's got to pick.",
      L),
    # ================================================================ the choice
    Q("lsk_all_at_once", "All at Once", MAJA, "Wide-Open", 47, 50,
      "We've got the rope on. Luka says that if we all pull then it comes out, and it doesn't go back in. They'll go, all the ones that are ready, tonight, and the next ones when it's their turn. Osk says that we'll be left in the dark. Maybe so, for a bit. But there's a new one up there, Emmet showed me the label. There'll be more. And there's a way out, and it's mine as well. I've been down here for three years, and I want my lunch. "
      "I'm not going to make them wait in a queue for the sky. Would you come and pull?",
      [stand("lsk_cork_out", "Hold the Kettle while the cork comes out of the Flue")],
      "If you're pulling, then the choice is made. I won't hide it from you.",
      "I counted them, all the same. I got to four thousand, and then I was crying, and I lost it.\n\nIt's darker, isn't it? But look up there. You can see it if you look next to it. There's a very small one, just there, where the Lost Button was. And there's one real one. It's right at the top of the Flue, and it's white, and it doesn't care about us at all.",
      L, requires_quests=["lsk_the_last_line"], excludes_quests=["lsk_a_few_at_a_time"], nxt="lsk_something_for_the_doctor"),
    Q("lsk_a_few_at_a_time", "A Few at a Time", OSK, "Lamp-Warden's", 47, 50,
      "I'm not saying that they shouldn't go. I'd never say that. But there's two hundred people down here, and they steer by that roof, and half of them are asleep in boats. You pull that cork right out, and it's black by morning, and somebody drowns. I'm a lamp-warden. I've got a lid for everything. Let me put a lid on the Flue, with a hinge and a chain, and we'll open it every night for an hour. They'll all get out. They'll only have to take turns. "
      "Pell's got the hinge. I want iron for the chain, mithril if you can get it, and I'd like that Kettle clear of the roof-droppers before I ask anybody to stand under it.",
      [gather("ore_mithril", 6), kill("Roof-Dropper", 6, zone=L)],
      "If you bring me the metal, then that's how we'll do it. I won't go back on it after.",
      "That's a good chain, that is. You could hang a ship on that.\n\nWe opened it tonight. There were about sixty of them, waiting, all in a row on the edge of it, like birds on a roof. They went up one by one. Maja went up after them. She came back down again! She said that she'd only wanted to look. She's going to bring us some oranges.",
      L, requires_quests=["lsk_the_last_line"], excludes_quests=["lsk_all_at_once"], nxt="lsk_something_for_the_doctor"),
    Q("lsk_something_for_the_doctor", "Something for the Doctor", MAJA, "Star-Bearer's", 47, 50,
      "There's one that didn't go. It spun on my rucksack, of all places, and I didn't have the heart to move it, and it's been riding about with me for a week. It's going to be tonight or tomorrow. It ought to hatch somewhere that it can see where it's going. You said that there's a doctor in Kargath, up on the rim, and she's from home, and she's got a wall that you can sit on. "
      "Take it to her. Tell her that there's eight of us, and we're all right. And ask her about the football, if you get a minute.",
      [deliver("lskq_cocoon", "Take the cocoon up to Dr. Lena Ayer, in Kargath")],
      "You'll want to carry it inside your coat. It likes a heartbeat.",
      "It's ever so warm. What is it? I think that it's moving!\n\nThey had me out on the wall half the night. Warlord Steelhide came and sat down, and she never sits down. It opened about an hour before dawn, and it dried itself off, and it looked at all of that sky. I think that it was frightened. Then it went. We watched it until we couldn't tell which one it was.",
      L, turn_in_npc_id=AYER, grant_items=carry("lskq_cocoon", "Warm Bundle", "It's about the size of a loaf. It's going like a clock.")),
    # ================================================================ Lampblack
    Q("lsk_eel_pie", "Eel Pie", BRANNOCH, "Eelhand's", 43, 45,
      "I've got forty for supper, and I've got a pot, and I've got no supper. You'll need them cross! If they're not cross then they don't light up, and if they don't light up then they taste of mud. So you've got to get in there and annoy them, and they're good at it back. They'll run right up your arm. I've got no feeling in this hand at all, and I've not needed oven gloves since. "
      "They're all along the causeways. Bring them while they're still arguing.",
      [fetch("lskq_eel", 6)],
      "If you smell burning, then it's you.",
      "Look at that! You could read a menu by that.\n\nThere'll be a slice for you when it's done. Turn your lamp down before you cut it. Everybody goes quiet when it comes out. It's a whole table of people with blue chins, and nobody's thinking about the roof.",
      L, nxt="lsk_hangers_on"),
    Q("lsk_hangers_on", "Hangers On", HESPER, "Ferry-Pilot's", 43, 45,
      "I've lost two boats this month, and I didn't hit anything. They get hold of the bottom. You're going along, and it's quiet, and then you're going along a bit lower. It's the clingers. They sit under the planks with their hands up, and they wait for something to go over. There never used to be this many. I think that they're coming in from the dark side, where the water's going. "
      "I don't breathe, so I only get wet. But I've got passengers. Have some of them off the causeways for me.",
      [kill("Blackwater Clinger", 8, zone=L)],
      "Stamp on the planks as you go. They can't resist it.",
      "That's a nice, high boat. I'd forgotten that she had a stripe.\n\nI took the widow out to Old Nan this morning, and we didn't stop once. She talks to me, you know. She's never asked me to lift my hood. She says that it's the voice that you get to know people by, down here, and mine's a kind one. I've been trying it out on people.",
      L),
    Q("lsk_good_ears", "Good Ears", VESNA, "Owl-Keeper's", 43, 45,
      "They haven't got eyes, so they do it all by ear. Professor here can hear a mouse think. But there's something wrong with the wild ones, out on the causeways. They've started going for people's heads! I think that it's the knocking. Didn't you hear it? It's up on the roof, going along, and it stops, and then it goes along a bit more. If you'd got ears like that then it'd drive you mad as well. "
      "You'll have to thin the owls out, or nobody's going to get across. Bring me some of the feathers. I want to see if they're losing them with worry.",
      [kill("Causeway Owl", 6, zone=L), fetch("lskq_quill", 3)],
      "Put something on your head that you don't like.",
      "They're worried to death. Look, it's gone thin all down this side.\n\nI've made Professor some ear muffs. He looks awful, and he slept for the first time in a week. I don't know what's up there knocking. But I've been trapped in a cave, and I know what it sounds like when somebody's looking for the way out.",
      L),
    Q("lsk_nothing_to_grind", "Nothing to Grind", PELL, "Lens-Grinder's", 44, 46,
      "I've got orders for nine pairs of spectacles, and I've no glass. The Company took it all for the cases! So I've had an idea, and it's a good one, and it's a little bit dangerous. Those dripstone walkers on the Plough have been growing for ten thousand years, a drop at a time, and there's crystal right down the middle of them. You could see through it if they'd keep still. "
      "Knock some over for me, will you? And I want truesilver for the frames. It doesn't rust, and it's kind to your ears.",
      [kill("Dripstone Walker", 6, zone=L), gather("ore_truesilver", 3)],
      "They're slow, so you can always walk away. Don't let them know that you know that.",
      "Hold it up to the lamp. Isn't that something? There's a bubble in it, and it was there before there were gnomes.\n\nI'm doing old Digby's first. He's never been able to see the stars properly, and he's never told anybody. He found the place! He says that he'd always thought that they were supposed to be fuzzy.",
      L),
    Q("lsk_what_digby_saw", "What Digby Saw", DIGBY, "Sharp-Sighted", 44, 47,
      "Well, I've got my spectacles. I put them on, and I looked up, and I had to go and sit down. There are thousands of them! I'd only ever seen a sort of glow. So I've been going round everything, having a look at it. I went to the Two Boots, to see where I fell in. And there was one in the water that wasn't a reflection. It was looking at me. "
      "It's Old Light-in-the-Mouth. I'd heard of him, and I'd thought that he was only for frightening people. He's the reason that I fell in, I'd bet you anything. I went towards the light.",
      [kill("Old Light-in-the-Mouth", 1, zone=L)],
      "If you see one that's lower than the others, then don't go and look at it.",
      "Sixty years, and I'd told everybody that I tripped.\n\nI'd have drowned, you know. I went right down, and there was that big mouth coming up. And then something fell off the roof, all lit up, right past his nose, and he went after that instead of me. I've always wondered what it was. I'd like to have said thank you.",
      L, requires_quests=["lsk_nothing_to_grind"]),
    Q("lsk_lids_for_lamps", "Lids for Lamps", FIZZ, "Black-Market", 44, 46,
      "Business is awful! I sold every lamp-lid that I had, and now there's nothing to put them on, because those thieves out at the Far Light have had all the lamps. I went out there myself. I said, 'Boys, let's be reasonable.' They took my hat, because it was shiny. I've got a warehouse with nine hundred lids in it. Do you know what that is? It's just a lot of saucers. "
      "Go and have a word with the wick-snatchers. You can use your fists for it, I don't mind what language it's in.",
      [kill("Wick-Snatcher", 8, zone=L)],
      "If you see a hat with a buckle on, then that's mine.",
      "You're a prince, and I'd give you a discount if it didn't hurt so much.\n\nI went out after you'd gone, and I had a look in their shed. They'd got every lamp in the place, all cleaned up, all in rows. There was a sign over them that said, 'For When It's Dark, Please Take One.' What sort of thieves are they? I've put forty lids in there. They were only taking up room.",
      L),
    Q("lsk_the_one_that_wasnt_there", "One That She'd Never Seen", NAN, "Widow's", 44, 47,
      "He went over the side, eleven years ago this month. I was on the quay. They all said that he'd gone, and I looked up, because I couldn't look at the water, and there was a new one. It was right there over the Heron's eye. It hadn't been there before. So I know what I know. I come up here and tell him about my day. But there's roof-droppers in it now, they hang on right next to him, and I can't see him for their great backsides. "
      "It's a silly thing to ask somebody. They come down on the Kettle to feed. If there were fewer of them then I think that I'd get him back.",
      [kill("Roof-Dropper", 7, zone=L), gather("herb_purple_lotus", 2)],
      "Bring him some flowers, if there's any to be had. He'd like the purple ones.",
      "There he is. He's been getting ever so bright.\n\nThe moss-keeper came to see me. She told me what they are, and she was very kind about it. She said, 'It isn't your husband, it's a baby.' So I had a think. He couldn't swim, but he was always good with babies. I expect that he's just keeping an eye on it.",
      L),
    Q("lsk_when_it_goes", "When It Goes", NAN, "Bright-Week", 45, 48,
      "He went dark on Sunday. I'd been told, so I was ready. It's all right. There's a bit of thread hanging down, and there's a bundle on the end of it, and it swings. But there are bailiffs about, and there's one called Bailiff Morrow, and he's got the biggest net of the lot, and he's written it down in his book. I saw him do it. He licked his pencil. He's out on the Low Shelf, in the dark part, and he said that he'd be along on Friday. "
      "I've never wished any harm to anybody. I'd like it if he didn't get to Friday.",
      [kill("Bailiff Morrow, With the Big Net", 1, zone=D), kill("Bailiff of the Count", 5, zone=D)],
      "I'll sit here. If it hatches then somebody ought to be here.",
      "It was last night! I'd nodded off, and I felt something on my hand.\n\nIt was sat there, as big as a coat, all wet. It looked at me. I told it about my day. Then it went up, and it was off along the roof with the others. I'll come up here tomorrow just the same. There's a very little one, look, right next to where he was.",
      L, requires_quests=["lsk_the_one_that_wasnt_there", "lsk_what_drips"]),
    Q("lsk_finders_keepers", "Finders, Keepers", NIX, "Low-Tide", 43, 46,
      "It's the best beach in the world! There's nobody on it, and everything comes to me. Only I've got neighbors now. The eels have moved in under the ferry, and they've got the piano. I can hear them. They go along the strings at night, and it isn't even a tune! I had a buyer for that piano, and he's coming on Thursday, and I told him that it was in good order. "
      "I don't care what you do with them. I just want them out of the low notes.",
      [kill("Lamp Eel", 8, zone=L)],
      "It's the one with the candlesticks on. Don't lean on the lid.",
      "It's gone all quiet. I can't sleep, now that it's quiet.\n\nThe buyer came, and he hit a couple of keys, and I told him that it wasn't for sale. I don't know what happened to me. I've been trying to do the bit that they did, with the left hand. Do you play? Do you want to hear it? It goes along, and it goes along, and then it sort of lights up.",
      L),
    Q("lsk_up_the_ladder", "Up the Ladder", KRAGH, "Ironstep's", 43, 45,
      "It's four thousand feet of ladder, and I've got to go up it every morning with a spanner. It's the claws that do it. The roof-droppers climb down to the Kettle, and then along, and they get on to my rungs and they sleep there. You put your hand up for the next one, and it's got a face. I lost a man that way. He'd gone up it for twenty years, and he let go because it blinked. "
      "Bring me some of those claws. I'm going to bolt them on to the ladder the other way up. We'll see how they like it.",
      [fetch("lskq_hook", 5), gather("ore_coal", 3)],
      "Don't look down. It's the same as looking up, and that's worse.",
      "They'll do nicely. I've put one by every tenth rung, and it's a lovely thing to hold on to, as well.\n\nThe caver lad came up with me this morning. He got as far as the last hundred, and you could see a bit of blue. He just hung there. I didn't say anything. You'd be surprised how often it's the last hundred that they can't do.",
      L),
    Q("lsk_the_bird", "The Bird They Named It After", ANSELM, "Long-Legged", 44, 46,
      "My grandfather didn't only make it up, you know. There was a heron. He was here before anybody was, and he stood on the Plough, on one leg, and he fished for stars. He'd stab at the reflections. He never got one, and he never stopped. Grandfather put him on the chart because he thought that it was the bravest thing that he ever saw. Well, he's still there. That's The Bird They Named It After, and he's stabbed the ferry. "
      "He's blind now, and he's gone strange, and he can't tell a lamp from a star. I can't do it. I've got him over my bed.",
      [kill("The Bird They Named It After", 1, zone=L)],
      "He goes for the light. I'd leave your lamp behind.",
      "I went and got him, and I put him in the water by the Plough, where he liked to stand.\n\nIt's a funny thing. When he'd gone under, there was one light there that didn't move with the ripples. I'll swear to that. I leaned over to have a look, and it went out. I think that he had one after all.",
      L),
    # ================================================================ the Dark Quarter: the sides
    Q("lsk_moth_eaten", "Moth-Eaten", TILDA, "Moth-Proof", 45, 47,
      "I'd got a peg in for every year, and a ribbon on every peg, and I'd got a nice wool blanket. I've got the pegs. There are moths all over the first shore, big dusty ones, and they've had everything else. They're not from here. Vale says that they come down with the silk, and they've gone a bit wrong. They hatched, and there wasn't anywhere to go, so they've just been walking about in the dark, getting old. "
      "I'd call it a kindness, with the dust moths. And bring me some of what comes off their wings. The moss-keeper's been asking for it.",
      [kill("Dust Moth", 7, zone=D), fetch("lskq_dust", 3)],
      "They don't mean it. They think that you're the way out.",
      "It's blue, if you put your hand round it. It's exactly the same blue.\n\nSo that's what happens, is it, if there's nobody to let them out? They get everything that they were promised, and they've got wings and all, and there's a lid on it. I had a brother like that. I'm going to put a different color of peg in for tonight.",
      D),
    Q("lsk_the_last_fish", "The Last Fish", TILDA, "Shore-Peg", 46, 48,
      "There was a lake here, and there were fish in it. Then there was half a lake, and then there was a pond. I've been watching it go. There's one left. He's as long as a boat, and he's got about enough water to cover his back, and he goes up and down it all day long. He's eaten all of the others. You can't really blame him. The Last Fish, I call him, and he had two of my pegs and most of a boot. "
      "He's going to be on dry land by the end of the month. I'd sooner that it was quick.",
      [kill("The Last Fish", 1, zone=D)],
      "He'll come right out after you. He's got nothing to lose, and he knows it.",
      "That's the lake finished, then. I've written 'zero' in the book, and I underlined it.\n\nAnd then I went and sat where he'd been, and my trousers got wet. It's coming back up! It's only a finger deep. The diggers' holes must be filling in. I'll have to start again from the bottom peg, and I don't think that I've ever been so happy.",
      D),
    Q("lsk_auntie", "Auntie", IONNA, "Twice-Wound", 46, 48,
      "There's a big one, in behind the Nursery. She hangs on one thread, and she's been spinning in there for a year. All of the small ones go to her first. I call her Auntie. She was lovely. But it's gone bad in there, with the air as it is. The grubs have started to spin on top of each other, and there are some that came out half done, and she's wound them all in, and she's winding still. She doesn't know when to stop. She had me by the foot. "
      "I don't want to say it. She's never going to finish. Somebody's got to let the little ones out from under her.",
      [boss("Auntie, Who's Nearly Done", SP), kill("Nursery Grub", 5, zone=SP), kill("Something Half Done", 4, zone=SP)],
      "She'll be nice about it. She'll be nice right up until you can't move your arms.",
      "I cut the thread, after. It took me all night, with the one arm.\n\nThere were nineteen in there that were still going. I've got them in a row on my cot. They're all humming, and they're all humming the same thing. I don't have to sleep, so I've said that I'll sit up. I expect that they'll want to be told what to do.",
      D),
    Q("lsk_company_property", "Company Property", PERRIN, "Off-Duty", 45, 48,
      "You're not from the Company, are you? I'm on my break. I've got to go back in a minute, and I can't. I've got the uniform on, so they'll think that I'm coming, and then I won't be. They send the bailiffs out for that. And the star-takers will be back tonight with another cartful, and I'll have to write them in the book. There's a column for the weight. "
      "If there were fewer of them, then the cart wouldn't go out. I'm only saying it. I'm not asking you, because I'm not allowed to.",
      [kill("Star-Taker", 7, zone=D), kill("Bailiff of the Count", 4, zone=D)],
      "I didn't see you. I'm having a sandwich.",
      "The cart didn't go out! It's the first night that it's not gone out since I came.\n\nI've been sitting here with my sandwich, and do you know, there was one on the end of the bench. It was only a small one. It'd dropped off. I put it in my hat, and I walked it over to the wall, and it went up like a little lamp on a string. It took it four hours. I'm going to be in so much trouble.",
      D),
    Q("lsk_letter_to_sigrun", "A Hole in the Wrong Place", KRAGH, "Crossing-Out", 45, 48,
      "There's a second way out, did you know that? It comes up in the Searing Gorge, on the rim. I never dug that one. Somebody was coming down as we were going up, and they've left their lunch. It's got a note in it, in a doctor's writing, and it's all numbers and 'where is the methane coming from'. It's signed Hallsdottir. That's one of the Earth people at Thorium Point, and she's been drilling. "
      "Somebody ought to tell her that there's a town under it. Take her this, and ask her to stop. Ask her nicely, I'd like to keep the roof on.",
      [deliver("lskq_lunch", "Take the lunch tin to Dr. Sigrun Hallsdottir, at Thorium Point in the Searing Gorge")],
      "Don't eat it. It's been down there since the summer.",
      "That's my lunch! I looked for that for a week. There's a town? There are people under my drill?\n\nI've got instruments all over that rim, and they've been telling me for a year that the ground's breathing. I thought that they were broken. I'll move the drill. I'll move it tonight. And I'd like to come down, if they'd have me. I wouldn't bring any instruments. I'd only like to look up.",
      L, turn_in_npc_id=SIGRUN, grant_items=carry("lskq_lunch", "Lunch Tin", "It was cheese. It's a good deal more than cheese now.")),
    Q("lsk_something_borrowed", "Tomaz's Boots", BERTA, "Innkeeper's", 43, 46,
      "It's the lad in bed nine. He came back down, and he's not eaten, and he's not said a word. He's just got his face to the roof. He's lost his boots. He was in his socks! You can't get up that ladder in your socks, so he must've had them on when he came through the Landing. I think that he took them off to look at something, and then he looked at it, and he walked home without them. "
      "Go back along the way that he came. Start from the Landing, and then it'd be the Good Spoon, because you can't see from the causeway, and then the Neck. Look for somewhere that you'd sit down.",
      [steps([(22, 126, "There's a flat rock here, and there's one boot on it. It's been unlaced, very carefully. The other one isn't here."), (68, 74, "The moss has been lain on, in the shape of a man with his arms out. There's a sock."), (118, 56, "It's the other boot. It's got a sandwich in it. From here there's a gap in the lights, and you can feel a very small wind.")],
             "Go back the way that Tomaz came, from the Landing to the Good Spoon, and then to the Neck", L, wrong="You don't think that he'd have come this way first. You'd better go back to the Landing.")],
      "They're a size forty-three, whatever that is. He said it in his sleep.",
      "He's got them on. He sat and looked at them for an hour, and then he did the laces up.\n\nThen he said, 'They're all moving. The real ones. They go round.' That's the first thing that he's said. He was smiling, though! He said that he'd waited three years to see them, and it made him seasick, and he'd wanted to come home and tell us. He's having the pie.",
      L),
    Q("lsk_hats_off", "Hats Off", OSK, "Hat-Taker's", 46, 48,
      "I had one on the Far Light yesterday, a bailiff, bold as you like, with a ladder. He told me that it was for our own good. I said that I'd been a grunt for twenty years, and I'd heard that one before, and I threw him in the lake. Then I had to go in and get him out again, because of the coat. He's in my shed. He's about nineteen, and he's shaking, and he's asked me if I've got any jobs going. "
      "I don't know what to do with him. I know what I'd have done when I was nineteen, and I'm not proud of it. What would you say to him?",
      [ask("job")],
      "He's had some soup. I didn't put anything in it, I only thought about it.",
      "I went back in, and I said it to him just like that.\n\nI've given him a lid, and a pole, and he's put that hat in the stove himself. He's got to go round after supper, and tell people to turn it down so that everybody can see. He says that it's the same job, really. He says that it only wants pointing the other way.",
      L),
    Q("lsk_the_ninth_name", "The Ninth Name", VESNA, "Far-Hearing", 44, 47,
      "There were nine of us, and there's eight, and we crossed his name out after a year. It was Marko. He was our treasurer, and he always had the good torch. We were in the dark, and he said that he'd just go on ahead, and he went. I've never crossed him out in my head. Professor hasn't, either. Every night he turns his face to the same three places, one after the other, and he waits. "
      "Take him with you. Stand where he wants to stand, on Old Nan, and then on the Plough, and then on the Hook. He'll tell you when. He puffs up.",
      [steps([(122, 14, "Professor turns his head all the way round, and he stops. He's looking at the east. He's gone quite thin."), (166, 68, "He leans out so far that you've got to hold his feet. You can hear it now as well. Somebody's whistling, and they're not very good."),
              (212, 34, "There's a shed here, with a great many clean lamps in it, all in rows, and a sign that says, 'For When It's Dark, Please Take One.' There's a man inside it, whistling. He looks up, and Professor puffs up to twice his size.")],
             "Carry Professor to Old Nan, then to the Plough, then to the Hook, and let him listen", L, wrong="Professor's shut himself up like an umbrella. He wants to start from Old Nan.")],
      "He doesn't bite. He leans on you, and it's worse.",
      "He was with the lamp thieves? He was the lamp thieves! He got lost, and he couldn't find us in the dark, and he thought, 'Nobody ought to be stuck like this again.' So he started to collect lamps.\n\nHe's been half a mile away for three years! He said that he'd been putting one in his window every night, in case. And we'd all been told to look up.",
      L, requires_quests=["lsk_lids_for_lamps", "lsk_good_ears"]),
    Q("lsk_a_better_look", "A Better Look", PELL, "Long-Glass", 43, 46,
      "I shouldn't have this. It's the lens out of the Company's second-best telescope. They sent it to me for a polish, and then they stopped paying me, so I've polished it, and I've kept it. It's as good a bit of glass as I'll ever see. You could count the hairs on a bat. And there's Anselm over there, who's read that sky all of his life with a cardboard tube. "
      "I'm too shy to give it to him. He'd make a speech. Will you take it over, and then come away quickly?",
      [deliver("lskq_lens", "Take the lens to Star-Reader Anselm Ruud, in Lampblack")],
      "Carry it by the edges, and don't point it at the lamp, or you'll have the shed on fire.",
      "Pell did this? I'll have to make a speech.\n\nLet me have a look. I'll start with the Kettle, she's an old friend. There she is, there's the handle, and there's the...\n\nIt's got feet. I'm going to put this down now. I'm going to go in and have a cup of tea, and I'm not going to think about it, and I'd be glad if you didn't tell anybody until I've finished.",
      L, turn_in_npc_id=ANSELM, grant_items=carry("lskq_lens", "Second-Best Lens", "It's cold, and it's heavy, and everything in it's upside down and much too close.")),
    Q("lsk_eight_names", "Eight Names", MAJA, "Postojna", 44, 47,
      "I've written a letter. It's got all of our names in it, and who our mothers are. I don't know who to send it to. I don't know if there's a Slovenia. But that Tomaz wrote something on his hand while he was up there, and it's only now that he's let me read it. It says 'geologist' and it says 'north'. There's an Earth woman up there who looks at rocks. A geologist will know what a cave's for. She'll know who to tell. "
      "Would you take it up to her? If there's a list anywhere, then I'd like us to be on it.",
      [deliver("lskq_letter", "Take Maja's letter to Priya Natarajan, in the Badlands North")],
      "I've put a stamp on it. I had one in my wallet, and it's got a dormouse on.",
      "I've got a list. There are eleven of us now who keep one. We've got it as far as Menethil, and there's a man there who's got it on to a boat.\n\nThere are eight names on this. That's the most that I've ever had in one go. I'm going to write them in slowly. Would you tell her that there's somebody from Ljubljana at Thorium Point? She plays the accordion. It isn't very good news, but it's news.",
      L, turn_in_npc_id=PRIYA, grant_items=carry("lskq_letter", "Letter With a Dormouse Stamp", "It's addressed to 'Anybody'.")),
    Q("lsk_pie_for_luka", "Pie for Luka", BERTA, "Pie-Carrier's", 43, 45,
      "There's a boy sat by that hole on the Kettle, and he's been there for a month, and he comes in for his dinner once a week. He holds his hand up to it. He says that it's breathing. I asked him if he wanted to come in for a warm, and he said, 'What if it stops while I'm not here?' I've had two sons, and I know that voice. "
      "He won't come to the pie, so you can take it to him. Don't let Brannoch see the size of the slice.",
      [deliver("lskq_pie", "Take the slice of eel pie to Luka Zupan, by the Flue on the Kettle")],
      "Keep it level, and don't let it look at you.",
      "Is it eel? Of course it's eel.\n\nPut your hand here while I eat this. Do you feel that? It's slower than it was last week. I've been counting, and it's about eleven breaths to the minute. I know that it's only a hole. But when I first came down here I couldn't sleep, and I'd come and sit with it, and it was like there was somebody else in the room.",
      L, turn_in_npc_id=LUKA, grant_items=carry("lskq_pie", "Slice of Eel Pie", "It lights up the inside of your bag.")),
]
