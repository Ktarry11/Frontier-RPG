"""The Tideweaver's: Thal'maris. A harbor whose tide went out one evening and hasn't been back, and the letter that it left."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, hot, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "tideweaver", "Tideweaver", "The Tide That Didn't Come Back"
WR, PL, SF, BC, SS = "Where Theramore Was", "The Pearl Lagoon", "The Shimmering Flats", "The Backwater", "Southern Stranglethorn"
START = {"item_id": "clwq_harbor_letter", "name": "Letter Written in Salt", "icon": "cb_brine",
         "description": "It was left on the mud, in a very old hand. \"I've gone to look for her,\" it says. \"Don't wait up.\""}
PEOPLE = [
    who("marrable", "Harbormaster Josiah Marrable", BC, 96, 192, "human", "male", "human/male/earth_m7", "There's no berth. There's no water. You can park on the mud, if you like."),
    who("nalo", "Nalo of the Long Pole", PL, 72, 52, "oaren", "female", "oaren/oaren_w7", "Get your head down, friend. There's a big one going over, and she's looking for something."),
]
FORMS = [
    form("trench", "Abyss", "Thal'maris, the Trench", "main_hand", "staff", "caster", ("gear_epic_staff_1", .72, .9, .8), {"intellect": 66, "spirit": 50, "stamina": 40}, {"spell_power": 246, "crit_chance_spell": 36},
         lambda g: proc("damage_cast", 15, 5, "Your damaging spells have a chance to drag the enemy under: Shadow damage over 5 turns equal to 130% of your spell power, and they deal 6% less damage for 3 turns.",
                        dot("trench", "Dragged Under", 5, "shadow", 1.3), curse("no_air", "No Air", 3, damage_dealt_pct=-6)),
         "It goes down seven miles. Something at the bottom's always wondered who's up here."),
    form("great_wave", "Tempest", "Thal'maris, the Great Wave", "main_hand", "staff", "caster", ("gear_epic_staff_1", .56, 1.2, 1.1), {"intellect": 64, "spirit": 48, "stamina": 40}, {"spell_power": 250, "crit_chance_spell": 40},
         lambda g: proc("damage_cast", 16, 5, f"Your damaging spells have a chance to bring in the Great Wave: {round(270 * g)} Frost damage to your target, and up to 3 other enemies take 50% of the spell's damage.",
                        damage_flat=round(270 * g), school="frost", splash_damage={"pct": .5, "school": "frost", "max_targets": 3}),
         "The sea goes out a long way first. If you see it do that, start running."),
    form("old_leviathan", "Leviathan", "Thal'maris, the Old Leviathan", "two_hand", "polearm", "tank", ("gear_epic_polearm_1", .55, 1.0, 1.0), {"spirit": 96, "stamina": 156}, {"defense_rating": 88, "dodge_rating": 72},
         lambda g: proc("damage_taken", 15, 5, f"When you're hit, the Leviathan has a chance to roll over: you gain {round(1000 * g)} armor and {round(80 * g)} Stamina for 3 turns, and whatever hit you deals 8% less damage.",
                        buff("old_leviathan", "The Old Leviathan", 3, armor=round(1000 * g), stamina=round(80 * g)), curse("swamped", "Swamped", 3, damage_dealt_pct=-8)),
         "They dropped anchor on her once and had a picnic. She was very good about it."),
    form("slack_water", "Wellspring", "Thal'maris, the Still Water", "main_hand", "mace_1h", "healer", ("gear_epic_mace_1h_2", .52, .9, 1.1), {"intellect": 38, "spirit": 32, "stamina": 16}, {"healing_power": 138},
         lambda g: proc("heal_cast", 16, 4, "Your heals have a chance to bring slack water: the ally's healed over 4 turns for 95% of your healing power, and a ward absorbs 5% of their maximum health.",
                        hot("slack_water", "Slack Water", 4, .95), ward("still_water", "Still Water", 3, .05, healed=True)),
         "There's a minute between the tides when nothing pulls on you at all."),
]
QUESTS = [
    step(ID, 1, "Don't Wait Up", BC, None, "marrable",
         "It's a letter, and it's written in salt on a bit of old sail. You can read it. Most people would've only seen a stain. It's in the hand of the sea.\n\nYou've felt every tide come and go in your own chest, ever since you swore. And there's one missing. It's only a little one. It belongs to a harbor in the Backwater, and it went out one evening, and it hasn't come in again.",
         [talk("clwq_harbor_letter", "Take the letter to the harbormaster at the Dry Strand, in the Backwater")], "You fold it up small, and it drips.",
         "\"Gone to look for her.\" Well, I'll be blowed. I thought that it was something I'd said.\n\nTwice a day, it came in. It wasn't much of a tide, but it was ours, and it never missed. It'd come right up to the step and wet the cat. And then on the ninth it went out about sunset, and I put the kettle on, and that was that. There are forty boats lying on their sides out there.\n\nWho's \"her,\" do you suppose? I didn't know that it had anybody."),
    step(ID, 2, "Where Did the Tide Go?", PL, "marrable", "nalo",
         "I'll tell you what I do know. It used to be a bigger one. My granddad said there were two of them that came in together, one on either side of the point, and they'd meet in the middle and there'd be a sort of a dance. Then one spring there was only the one.\n\nThere are folk who live out on the water, the Oaren. They go by the tides, like we'd go by roads. One of them might know.",
         [look(PL, "Follow the way the water's been going, past the Clam Beds and the Blue Holes, in the Pearl Lagoon", [
             (20, 70, 6, "The clams are all open, and they're all facing the same way. Something went through here, slowly, and turned over every single stone on the bottom, and put them back."),
             (92, 32, 6, "There's a voice coming up out of the hole. It isn't in any language, it's only water. But it says the same three notes over and over, and then it stops, as if it's giving somebody a chance to answer.")])],
         "If you see it, tell it I've left the lamp on.",
         "She's yours, that one? The little tide who's always crying?\n\nShe came through on the new moon. She asked every fish. My grandmother talks to them, and she sat with her half the night. She had a sister. They were one tide, once, and they split around a rock, and they stayed friends. And a long time ago somebody caught the sister, and put her in a bottle.\n\nWho'd do that? My grandmother knew. She spat over the side when she said the name. It was Queen Sythara's people. They needed a tide of their own, to turn a mill."),
    step(ID, 3, "The Dry Place", SF, "nalo", "marrable",
         "But she isn't there now. We'd have heard her. A tide in a bottle sings all day.\n\nMy uncle runs salt out of the Shimmering Flats. He says that there's a wind out there that comes and goes, twice a day, just like that, in and out, across the pan. There's been no sea there since before there were people. I'd go and stand in it, if I were you.",
         [look(SF, "Stand on the Brine and the Mounds when the wind turns, in the Shimmering Flats", [
             (96, 102, 6, "It comes at sunset. It's warm, and it's dry, and it pushes gently at your shins and goes on past. And then it stops, exactly where a high-water mark would be, and it goes back out. She hasn't got any water left. She's still doing it."),
             (144, 36, 6, "There's a broken bottle here as big as a house, half buried in the salt. It's got a naga seal on it. They'd used her up, and they threw her out.")])],
         "Take water with you. Take more than you think.",
         "So she's been doing it dry? All of this time, twice a day, with nobody there to see it?\n\nWell, that's just showing off, that is. That's what I'd call a professional.\n\nWe've got to get her some water, haven't we? She can't take it from ours, ours is only small. And ours has got to be told where she is. She'll be halfway to Kalimdor. You steer, and I'll row."),
    step(ID, 4, "Get It From the Queen", "The Coral Throne", "marrable", "nalo",
         "They took it out of her, so they can put it back. That's only fair.\n\nThere's a Queen Sythara, in this Coral Throne of theirs. That young Oaren wrote to me. She says that the queen wears it. It's in a pearl on her crown, all the water that they wrung out of that poor tide. She'll have it shining when the whole court's there. You take it off her. You can tell her that it's from the Harbormaster at Low Harbor, and that she's a disgrace.",
         [boss_down("Queen Sythara", "The Coral Throne", heroic=True), fetch("clwq_wrung_pearl")],
         "Say \"a disgrace.\" I'd like her to hear that word.",
         "Don't shake it! That's a whole tide you've got there. You'd have us all up a tree.\n\nMy grandmother's looked at it. She says it'll have to be let out slowly, over something that knows how to hold water and not keep it. We used to have weaving poles for that, for calming a bad sea. The best of them was Thal'maris. It went down with my great-grandfather, in the Sunless Call."),
    step(ID, 5, "Great-Grandfather's Pole", "The Sunless Call", "nalo", "marrable",
         "It's a black place, that. It used to be a reef. Something moved in underneath.\n\nThere's a naga there, Tidewarden Ssarath. He collects them, the poles, and he breaks them, and he sets them up in a fence. He'd have ours, because it's the one that he couldn't break. You'll know it by the carving. It's a woman and a whale, and they're having a race.\n\nThen go and find your old man with the boat. He's been rowing for three days, and I don't think he's stopped to ask the way.",
         [boss_down("Tidewarden Ssarath", "The Sunless Call"), fetch("clwq_weaving_pole")],
         "The whale wins. She always wins.",
         "I've found her! I've found ours! She's out in the bay by where Theramore was, going up and down, up and down, calling.\n\nI told her. I stood up in the boat and I shouted it. \"She's alive, and she's in the desert, and she's still keeping time!\" And do you know what she did? She came right up to the side, and she wet me to the knees. She's never done that for anybody but the cat.\n\nThere's something else out there with her, though. It's been following. I don't like the look of it."),
    step(ID, 6, "High Water", WR, "marrable", "nalo",
         "They've sent something after that pearl. It's the thing that did the wringing, back then. That lass calls it the Undertaker of Tides. It'll drink the pair of them this time.\n\nIt pulls the water up as it goes, higher and higher, and the higher it gets the worse it'll be for you. But it's got these little streams running into it, and if you cut them off then it drops again. So don't you just stand there hitting it. Watch your feet.\n\nI'll be in the boat. When I say so, you pull the stopper out of that pearl.",
         [fight("clw_undertaker", "Beat the Undertaker of Tides with your party at the Rim, in Where Theramore Was")],
         "Mind the cat. I couldn't leave him.",
         "Did you see it? I've lived on the water my whole life, and I've never seen it dance.\n\nThey came in from either side, and they were both going so slowly. I think they were shy. And they got to the middle, and it all stood up, right there, a wall of water as high as a mast with the sun coming through it. There was a noise like a great many people laughing.\n\nYour old man took his hat off. He said, \"That's what Granddad meant.\"\n\nThey've gone home together. There's twice as much as there was, and he's had to move his kitchen upstairs. He says it's a disgrace. He's never looked happier.\n\nThe pole's for you. My grandmother says so. It'll go down deep, or it'll come in high, or it'll roll over like the old lady herself, and there's a minute in between when it's kind. Twice a day, friend. Don't be late."),
]
DROPS = {
    "Queen Sythara": ("clwq_wrung_pearl", "The Wrung-Out Pearl", "There's a very small storm inside it, and it's homesick.", 1.0, "cb_pearl_storm"),
    "Tidewarden Ssarath": ("clwq_weaving_pole", "Great-Grandfather's Pole", "The whale's winning.", 1.0, "cb_plank"),
}
CREATURES = {
    "The Undertaker of Tides": ("elemental_caster", 61, 2.5, "scholo_boss_alchemist", "boss", "frost", ["Wrings Out", "Cold Wet Hands", "Puts the Sea in Bottles"], "Drinks the Harbor Dry"),
    "Stolen Stream": ("elemental_caster", 60, 1.0, "cs_water_wisp", "caster", "frost", ["Trickles Back In", "Around the Ankles", "Cold Trickle"], None),
}
TUNE = {"The Undertaker of Tides": (2.6, 2.4)}
FIGHTS = [
    dict(id="clw_undertaker", zone=WR, at=(74, 58), radius=6, level=60, trial="rising", school="frost", where="the Rim", tune={"health": 2.5, "damage": 4.6}, waves=[["The Undertaker of Tides"]], spring="Stolen Stream",
         intro="It gets up out of the crater with water running down it in ropes. It's got a black hat on, or something like one, and it's got a row of bottles on its belt. It holds one of them up to the light, and it looks at the bay.",
         won="Every bottle on its belt goes at once. Out in the bay a man stands up in a rowing boat with a cat under his arm. The Harbormaster shouts something that might be \"now,\" and you pull out the stopper.",
         trial_words={"title": "How high the water is", "top": "It's over your heads! It can't come up any higher than this!", "spring": "Another stream comes running down the rocks to it, and the water's rising!", "falls": "That's stopped one of them up! The water goes down with a gurgle."}),
]
