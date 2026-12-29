"""The Chronomancer's: Aeonvar. A letter in your own handwriting, from somebody who hasn't got a tomorrow left."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, hot, look, proc, step, talk, who

ID, CLASS, TITLE = "chronomancer", "Chronomancer", "Yours, Later"
TA, BN, HW = "Northern Tanaris", "Badlands North", "The High Wilderness"
START = {"item_id": "clwq_letter_from_you", "name": "Letter in Your Own Handwriting", "icon": "qi_letter",
         "description": "You haven't written it yet. It says that you mustn't let her finish the clock, and that it's sorry about the knee."}
PEOPLE = [
    who("wilhelmina", "Wilhelmina Oake", BN, 104, 90, "human", "female", "human/female/earth_w16", "You're awfully early. No, sorry, I'm late. It's one of the two."),
    who("future", "Somebody You Know", TA, 146, 62, "human", "male", "human/male/earth_m21", "I'm not going to tell you my name. You'd only be upset."),
]
FORMS = [
    form("artificers_hour", "Artificer", "Aeonvar, the Artificer's Hour", "main_hand", "staff", "caster", ("gear_epic_staff_of_the_long_count", .11, 1.2, 1.1), {"intellect": 96, "stamina": 44, "spirit": 20}, {"spell_power": 244, "crit_chance_spell": 46},
         lambda g: proc("damage_cast", 15, 5, f"Your damaging spells have a chance to wind the Hour: gears close on the target for {round(310 * g)} Arcane damage, and you gain {round(36 * g)} Haste Rating for 3 turns.",
                        buff("wound_hour", "Wound Tight", 3, haste=round(36 * g)), damage_flat=round(310 * g), school="arcane"),
         "It's got one more tooth than it needs. Nobody's been brave enough to take it out."),
    form("second_ending", "Infinite", "Aeonvar, the Second Ending", "main_hand", "staff", "caster", ("gear_epic_staff_of_the_long_count", .85, 1.2, .95), {"intellect": 94, "stamina": 48, "spirit": 16}, {"spell_power": 250, "haste": 34},
         lambda g: proc("damage_cast", 14, 5, "Your damaging spells have a chance to happen twice: the target takes Arcane damage over 5 turns equal to 115% of your spell power, and it loses 20 Haste Rating while it does.",
                        dot("second_ending", "The Second Ending", 5, "arcane", 1.15), curse("lagging", "Lagging Behind", 5, haste=-20)),
         "In the other one, you missed. You can look, but it doesn't help."),
    form("borrowed_dawn", "Time", "Aeonvar, the Borrowed Dawn", "main_hand", "mace_1h", "healer", ("gear_epic_mace_1h_3", .12, .9, 1.2), {"intellect": 34, "spirit": 36, "stamina": 16}, {"healing_power": 140, "haste": 8},
         lambda g: proc("heal_cast", 15, 4, "Your heals have a chance to borrow a Dawn: the ally's healed over 5 turns for 120% of your healing power, and 4% of your mana comes back to you from a morning that you haven't used yet.",
                        hot("borrowed_dawn", "Borrowed Dawn", 5, 1.2), grant_resource={"resource": "mana", "pct_max": .04}),
         "You'll have to give it back someday. It was a Thursday, and you weren't doing much."),
]
QUESTS = [
    step(ID, 1, "Yours, Later", BN, None, "wilhelmina",
         "It's your handwriting. It's got your crossed sevens, and that thing that you do with the letter g. The ink's faded, and the paper's been folded and unfolded until it's gone soft, and you've never seen it before in your life.\n\nDon't let her finish the clock, it says, and sorry about the knee. On the back there's a map of the Badlands with a cross on it.",
         [talk("clwq_letter_from_you", "Follow the map on the letter to the Slot Canyons, in Badlands North")], "On the way there you trip over a root and hurt your knee.",
         "I'm Wilhelmina, and I mend clocks. I used to mend them in Leeds.\n\nAre you looking at this one? This is the good one. I found the workings in a canyon, all in pieces, and they're the most wonderful thing that I've ever seen. I've been putting them back together for three years. I think that it's nearly finished. There's only the one wheel to go.\n\nYou've gone a very funny color. Do you want to sit down?"),
    step(ID, 2, "The Man in the Desert", TA, "wilhelmina", "future",
         "You say I mustn't finish it? But I've got to know if it works. You do see that, don't you? I've had nothing else to do. I had a husband, and I was late home on the day that everything happened.\n\nThere was a man here last week who said the same as you. He'd got a bad knee, too. He told me that he'd be on the caravan road in Tanaris, if anybody came asking. I thought that he looked awfully tired.",
         [look(TA, "Follow the footprints along the Caravan Road, in Northern Tanaris", [
             (149, 60, 6, "There's a single line of footprints in the sand, and they start in the middle of nowhere. The left one drags a bit. You put your own boot in it, and it fits.")])],
         "I'll wait for you. I'll try to, at any rate. I've got a very itchy screwdriver.",
         "Don't come any closer than that. If we shake hands, there'll be a noise.\n\nLook, I haven't got long. I'm what you turn into if you get this wrong. She finishes the clock. Only it's a cage, and what's inside of it's called the Keeper of Endings, and it eats whatever comes next. It's eaten all of mine. I haven't got a tomorrow. I've been living in the same afternoon for sixty years, and I've used up the last of it writing you that letter."),
    step(ID, 3, "The Clock Under the Road", HW, "future", "future",
         "You can't just smash it. I tried that, and it'd already happened.\n\nThe ones who built that cage had a key made. It's a staff, and it's called Aeonvar, and it's the only thing that'll shut it again. They broke it up into three so that nobody could ever open the thing by mistake. That worked out beautifully, as you can see.\n\nOne of the pieces was left in Feralas, where the great clock of Eldre'Thalas used to be heard. Go up to the gate and listen for it.",
         [look(HW, "Listen for the old clock at the Gate of Dire Maul, in the High Wilderness", [
             (85, 76, 6, "It's very faint, and it's coming from under the road. It ticks when you breathe in, and it stops when you breathe out. You dig with your hands, and there's a wheel the size of a plate, and it's perfectly clean."),
             (92, 70, 6, "Somebody's scratched a note onto a paving stone, a long time ago, in your handwriting. \"Well done, and it's the next one that hurts.\"")])],
         "I'd tell you which stone, but then I'd have told you, and I didn't.",
         "That's the first of them. I'd forgotten how pretty they are.\n\nI can't remember much from before, you know. I think that I had a cat."),
    step(ID, 4, "The One That Hurts", "Dire Maul: The Evening Before", "future", "future",
         "The second wheel's in Dire Maul, on an evening ten thousand years ago. There's a supper there that nobody's allowed to finish, and at the bottom of the garden there's an hour that was never spent. They call it the Unspent Hour. It's keeping the wheel inside of it, and it'll have the whole house up if you come for it properly.\n\nIt'll offer you something. It'll be whatever you were late for. Don't stop to look at it. I stopped, and that's how I got to be me.",
         [boss_down("The Unspent Hour", "Dire Maul: The Evening Before", heroic=True), fetch("clwq_second_wheel")],
         "I mean it about not stopping. I can still see her face.",
         "You didn't stop! That's further than I ever got.\n\nI feel a bit odd. My knee's stopped hurting.\n\nThat means that you're starting to be somebody else. I think that's marvelous. Don't slow down."),
    step(ID, 5, "The Counterweight", "Gallery Zero", "future", "wilhelmina",
         "The last piece is the weight that makes it swing back. It's got to be something that's exactly as heavy as you are, and that isn't you.\n\nThere's a thing in Gallery Zero, called the Counterpart. It's what's on the other side of everybody. It'll have your face on, or somebody's. Beat it, and it'll drop what it's been carrying, and then you go straight back to Wilhelmina. I'll be along. I might be a bit thin.",
         [boss_down("The Counterpart", "Gallery Zero"), fetch("clwq_counterweight")],
         "Don't let it tell you which one of you's real, because nobody knows.",
         "I'm so sorry. I only wanted to hear it tick.\n\nI put the last wheel in this morning. It ticked once. And then there wasn't any lunchtime, and there isn't any evening, I've looked out of the window and it just stops. There's something sitting on top of the clock. It's looking at me as if I were a sandwich.\n\nThe tired man's here. I can see the wall through him. He said that you'd bring a staff."),
    step(ID, 6, "The Keeper of Endings", BN, "wilhelmina", "wilhelmina",
         "He told me how it goes, and I wrote it all down, because I'm good at that. It's counting something. When it gets to the end of the count, then that's the end of everything that comes next, for you, and it'll start again from the middle. So you can't let it get there. Interrupt it when it draws itself up to strike the hour, and it'll lose its place. Hurt it badly enough, and it'll have to go back one.\n\nTake your friends. He says that he went by himself, and that was the other mistake.\n\nI'm going to hold the door of the case. When it's weak enough, push, and I'll shut it. I've got very strong thumbs.",
         [fight("clw_keeper_of_endings", "Shut the Keeper of Endings back in its cage with your party, in the Slot Canyons of Badlands North")],
         "There was a Tuesday that I was rather looking forward to, if you could manage it.",
         "Listen to that! It's raining, it's half past four, and it's really raining!\n\nHe'd gone, when I turned around. He'd left his coat. There's nothing in the pockets, only a letter, and it's blank now. I don't think that he was sad. I heard him say that he did have a cat, and that she was called Biscuit. He sounded so pleased.\n\nI've taken my clock apart. I'm going to make it into something that just tells the time. And you've got Aeonvar. He said that it's always been yours, and that it'll be a while before you understand how funny that is.\n\nYou ought to write that letter, you know. You'll want to use the good paper."),
]
DROPS = {
    "The Unspent Hour": ("clwq_second_wheel", "Wheel From an Unspent Evening", "It smells of candle smoke and roses, and it's still turning.", 1.0, "cb_gear"),
    "The Counterpart": ("clwq_counterweight", "Counterweight", "It weighs exactly what you do.", 1.0, "cb_time_shard"),
}
CREATURES = {
    "The Keeper of Endings": ("elemental_caster", 61, 2.4, "cv_boss_stuck_hour", "boss", "arcane", ["Strikes the Quarter", "Afternoon, Eaten", "The Pendulum Quickens"], "Strikes the Hour"),
}
TUNE = {"The Keeper of Endings": (4.0, 3.2)}
FIGHTS = [
    dict(id="clw_keeper_of_endings", zone=BN, at=(100, 94), radius=6, level=60, trial="ritual", school="arcane", where="the Slot Canyons", tune={"health": 2.5, "damage": 5.2}, waves=[["The Keeper of Endings"]], rule={"steps": 8},
         intro="It's folded up on top of a grandfather clock like a very large heron, and it's counting under its breath. Beyond the canyon there isn't any sky, only a place where the sky was going to be.",
         won="It gets as far as seven, and it forgets what comes after that. Wilhelmina puts her shoulder to the case. The door shuts, the latch clicks, and somewhere a long way off, all at once, it's this evening.",
         trial_words={"title": "It's counting", "verse": "The Stroke of the Hour", "verse_done": "It strikes the hour, and it skips two whole numbers!", "verse_stopped": "You catch the pendulum in the middle of its swing! It's lost count!", "hurt": "It flinches, and it has to count that one again.",
                      "ends": "It gets to the end of the count, and for a moment there's nothing next. There's nothing at all!", "rage_name": "Fewer Tomorrows"}),
]
