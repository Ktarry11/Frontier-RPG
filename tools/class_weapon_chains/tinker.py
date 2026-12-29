"""The Tinker's: Brasswyrm. Somebody sold a hundred thousand of one little brass screw, and they've all started trying to get back together."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, hot, look, proc, step, talk, who

ID, CLASS, TITLE = "tinker", "Tinker", "One Little Brass Screw"
RA, DR, TA, SA, GV = "Ratchet", "The Drydock Reach", "The Abyssal Sands", "Aurelion", "Glittervein"
START = {"item_id": "clwq_brass_screw", "name": "Little Brass Screw", "icon": "cb_brass_fitting",
         "description": "It came out of the boss by itself. It's crawled up your sleeve twice, and it's heading northwest."}
PEOPLE = [
    who("wizzlebrick", "Tansy Wizzlebrick", RA, 18, 26, "goblin", "female", "goblin/goblin_7", "If it's under warranty then I've never seen it before. If it isn't, that'll be nine silver."),
    who("fennimore", "Fennimore Cogsworth", GV, 68, 76, "gnome", "male", "gnome/gnome_3", "I'd get up, but the chair's walked off again."),
]
FORMS = [
    form("biggest_bang", "Demolition", "Brasswyrm, the Biggest Bang", "main_hand", "sword_1h", "ranged_dps", ("gear_epic_sword_1h_2", .09, 1.2, 1.1), {"agility": 46, "intellect": 28, "stamina": 20}, {"crit_chance_physical": 30, "spell_power": 40},
         lambda g: proc("crit", 22, 4, f"Your critical strikes have a chance to set something off: {round(340 * g)} Fire damage, and up to 3 other enemies take 50% as much as you hit for.",
                        damage_flat=round(340 * g), school="fire", splash_damage={"pct": .5, "school": "fire", "max_targets": 3}),
         "There's a big red button on the hilt. It says DON'T. It's been worn quite smooth."),
    form("spare_heart", "Invention", "Brasswyrm, the Spare Heart", "main_hand", "mace_1h", "healer", ("gear_epic_mace_1h_1", .1, 1.0, 1.1), {"intellect": 42, "spirit": 24, "stamina": 18}, {"healing_power": 136, "crit_chance_spell": 12},
         lambda g: proc("heal_cast", 16, 4, "Your heals have a chance to fit a spare: the ally's healed over 5 turns for 115% of your healing power, and up to 2 others are healed for 28% as much.",
                        hot("spare_heart", "Fitted With a Spare", 5, 1.15), splash_heal={"pct": .28, "max_targets": 2}),
         "It ticks, and after a while so do they, and after a while you stop hearing it."),
    form("long_spanner", "Mechanics", "Brasswyrm, the Long Spanner", "two_hand", "polearm", "melee_dps", ("gear_epic_polearm_1", .1, 1.2, 1.1), {"agility": 152, "stamina": 66}, {"crit_chance_physical": 70, "haste": 30},
         lambda g: proc("weapon_swing", 13, 4, f"Your weapon strikes have a chance to undo a bolt that mattered: the target loses {round(700 * g)} armor for 4 turns, and you gain {round(40 * g)} Haste Rating for 4 turns.",
                        curse("loose_bolt", "Something's Come Loose", 4, armor=-round(700 * g)), buff("well_oiled", "Well Oiled", 4, haste=round(40 * g))),
         "Righty tighty, lefty not your problem anymore."),
]
QUESTS = [
    step(ID, 1, "Heading Northwest", RA, None, "wizzlebrick",
         "It's a number four brass screw with a left-hand thread. You've used thousands of them, and so has everybody. They're cheap, they never rust, and they come in a yellow box with a dragon on it.\n\nThis one undid itself. It climbed down off the workbench. You put it back in the drawer, and in the morning it had got through the drawer.\n\nThe box says that they're sold by T. Wizzlebrick, of Ratchet.",
         [talk("clwq_brass_screw", "Take the screw to Tansy Wizzlebrick in the Bazaar, in Ratchet")], "It's got as far as your collar.",
         "Oh no, not another one. I've had letters.\n\nI've had a ship that came undone in the middle of the sea. I've had a gentleman whose leg walked out on him. They're all my screws, and they're all going the same way, and I've sold a hundred thousand of the little beggars.\n\nI didn't make them! I found them. There was a great heap of them in a cave, in the desert, all shiny, just lying there. I thought it was my birthday."),
    step(ID, 2, "The Heap in the Desert", TA, "wizzlebrick", "fennimore",
         "It's in the Abyssal Sands, down by Underlight. I took them out in a barrow. It took me two years. Go and see if there's something I missed, like a sign. I'm not good with signs.\n\nAnd there's an old gnome in Glittervein called Fennimore Cogsworth. He came into the shop once, and he picked up one of those screws, and he burst into tears. I gave him ten percent off.",
         [look(TA, "Look over the cave at Underlight, in the Abyssal Sands", [
             (126, 106, 6, "There's a hollow in the sand here, and it's a shape. It's two hundred feet long. There's a neck, and a tail, and a place where it had tucked its nose in under one wing. It wasn't a heap. It was asleep."),
             (120, 112, 6, "There's a brass plate on the wall behind where the barrow used to stand. \"This is BRASSWYRM, my best work. She's only resting. Please don't wake her, and please don't take anything.\"")])],
         "I'd wear a buttoned coat. They like buttons.",
         "She took her for screws?\n\nI was twenty-six. I'd got it into my head that I'd build a dragon. It wasn't to fight anything, I only wanted to see if she'd fly. She was a hundred thousand and one pieces, and I cut every one by hand. And she flew! She flew as far as the sea, and she came back, and she put her head in my lap.\n\nThen the war came, and there were some people who asked what she weighed and what she could carry. So I told her to go to sleep somewhere quiet, and I'd come and get her. And I forgot where. I got old, you see."),
    step(ID, 3, "A Hundred Thousand", DR, "fennimore", "wizzlebrick",
         "She's not dead. You can't kill something by taking it to bits, you've only got it in bits. She's woken up, and she's in a hundred thousand places, and she's trying to pull herself together.\n\nBut there's one thing that isn't a screw. It's the hundred-thousand-and-first. It's her heart. Without it she'll come back, all right, but she won't be anybody. She'll only be a lot of brass with a grudge. Where are they all going? Do you know where they're going?",
         [look(DR, "Look for where the screws are going, around the Breakers' Yard and the Foundry, in the Drydock Reach", [
             (76, 12, 6, "They're coming over the edge of the island in a stream, like ants. A crane falls down, very slowly, because it's stopped being held together. Nobody pays it any attention."),
             (180, 72, 6, "There's a fence around it, and an Ascendancy flag. They've noticed what's going on. They've got it on a slip, all in scaffolding, and it's got half of a neck. There's a chart on the wall. \"Bombing capacity: excellent. Temperament: none detected.\"")])],
         "If she looks at you, and there's nobody there, then I'm too late.",
         "I sold a dragon. In little boxes!\n\nMy mum always said that I'd sell anything that wasn't nailed down. And I went one better, didn't I? I sold the nails.\n\nI can make this right. I've got the books, I've got every customer. I'm writing to all of them. \"Dear Sir, about your leg.\" But this heart, I never saw one of those. I'd have remembered. I'd have charged more."),
    step(ID, 4, "The Hundred-Thousand-and-First", "The Gravity Foundry", "wizzlebrick", "fennimore",
         "Hang on, there was a lump. It was about so big, and it was warm, and it didn't match the rest, so I put it in with a job lot. It went to a Foundry-Master Vane, for the Gravity Foundry. He paid extra. He said it was the only thing that he'd ever bought that hummed when he was sad.\n\nHe's put it in something. I'll bet you he has. It'll be running the whole works by now, and they'll have it going flat out when the big orders come in.",
         [boss_down("Foundry-Master Cassor Vane", "The Gravity Foundry", heroic=True), fetch("clwq_brass_heart")],
         "Here's his invoice. You can tell him that it's a recall.",
         "Hello, my girl. It's only me.\n\nDo you hear that? Three quick ones and a slow one. I had a cold the day that I set the timing, and I sneezed.\n\nIt's worn, though. They've been running her so hard. There's a tooth gone off the main wheel. I can't cut another, my hands aren't up to it. It'd take somebody who's never missed by a hair."),
    step(ID, 5, "A Tooth on a Wheel", "Gallery Zero", "fennimore", "wizzlebrick",
         "There's something called the Counterpart, in Gallery Zero. It copies things. It copies them so well that you couldn't say which was which, and it's never made one that ran slow. It's a horrid thing, and I've an idea that it doesn't know how to make anything of its own.\n\nIt'll have a wheel in it. They always do. It's the only bit that isn't a copy. Bring me that, and she'll run for a thousand years.",
         [boss_down("The Counterpart", "Gallery Zero"), fetch("clwq_true_wheel")],
         "If there are two of you when you get back, I'll have to ask some questions.",
         "He's fitted it. He did it with a pair of tweezers and a magnifying glass, on my counter, and he swore like a docker.\n\nIt's beating, and the whole shop's gone quiet. All my stock's turned around to look.\n\nThey're nearly done with her, up at Aurelion. They've moved her to the Skydocks, for the Admiral to see, on a Thursday. She's all plates on the outside. They've put armor on her. So how do you get a heart into something with armor on?"),
    step(ID, 6, "A Recall", SA, "wizzlebrick", "fennimore",
         "Here's what he says. You can hit those plates until you're blue. But she's got a left-hand thread, and nobody up there's noticed. If you keep at it they'll shake loose, all of them at the same time, and you'll see right in to where the heart ought to be. Then you pile in, and you make that gap as wide as you can before she does herself up again.\n\nShe won't know you. She's not anybody, yet. It's not her fault.\n\nHe's got his best waistcoat on, and he's carrying it himself.",
         [fight("clw_hollow_wyrm", "Open up the Hollow Wyrm with your party at the Skydocks, in Aurelion")],
         "I've put you down as an authorized dealer.",
         "She put her head in my lap. She'd remembered me! Did you see?\n\nI said, \"I'm sorry I'm late, my girl.\" And she ticked at me, three quick ones and a slow one. And she had a look at that Admiral, and she sat on his boat.\n\nShe doesn't want to be all in one piece, though, not all of the time. She got to like it. She's been a ship, and a leg, and a music box in a little girl's bedroom. She's going to go back to them. She's only asked if they'd mind her popping out now and then, to stretch.\n\nBut she's kept some of herself back for you. It's a sword, or it's a hammer, or it's a very long spanner, and it's always her. Tansy's put it in a yellow box. She was going to charge you. I saw her think about it."),
]
DROPS = {
    "Foundry-Master Cassor Vane": ("clwq_brass_heart", "The Hundred-Thousand-and-First", "It hums, and it does sound a bit like somebody with a cold.", 1.0, "cb_gear"),
    "The Counterpart": ("clwq_true_wheel", "The Only Real Wheel", "You've put it down next to another just like it, and you can tell. You couldn't say how.", 1.0, "cb_brass_tube"),
}
CREATURES = {
    "The Hollow Wyrm": ("elemental_bruiser", 61, 2.5, "cs_golden_drakeling", "boss", "fire", ["Nobody at Home", "A Hundred Thousand Screws", "Ascendancy Plating"], "Flaps Itself Half to Bits"),
}
TUNE = {"The Hollow Wyrm": (2.6, 2.6)}
FIGHTS = [
    dict(id="clw_hollow_wyrm", zone=SA, at=(186, 54), radius=6, level=60, trial="shell", school="fire", where="the Skydocks", tune={"health": 2.5, "damage": 5.0}, waves=[["The Hollow Wyrm"]],
         intro="She fills the whole dock from end to end, all brass and gray plate, and there's a ribbon on her nose. She turns her head to look at you. There's a lamp in each of her eyes, and there's nobody behind them.",
         won="She rears up, and there's a hole in her chest the size of a hatbox. A very small old gnome in a waistcoat is climbing the scaffolding with something ticking under his arm. \"Hold still, my girl,\" says Fennimore.",
         trial_words={"title": "The plating", "shell_name": "Ascendancy Armor Plate", "soft_name": "Where the Heart Goes", "cracks": "Every screw on her turns at once, the wrong way, and the plates drop open! Get in there, everybody!", "burst": "Loose screws go everywhere like hail!",
                      "shut": "She does herself up again, from the tail to the chin."}),
]
