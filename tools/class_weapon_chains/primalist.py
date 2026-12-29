"""The Primalist's: Terrakhan. A small hill has come a very long way to ask where the rest of the mountains went."""
from tools.class_weapon_chains import boss_down, buff, curse, fetch, fight, form, hot, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "primalist", "Primalist", "The Hill That Walked"
TN, SC, FP, WI, BS = "Southern Thousand Needles", "The Cauldron", "Fire Plume Ridge", "Winterspring South", "Badlands South"
START = {"item_id": "clwq_warm_pebble", "name": "Warm Pebble", "icon": "cb_gray_stone",
         "description": "It's as warm as an egg. If you put it down facing south, it's facing east when you look again."}
PEOPLE = [
    who("hania", "Hania Stonecount", TN, 26, 66, "tauren", "female", "tauren/tauren_w5", "Mind where you put your feet. She's asleep, and she's about forty feet long."),
    who("fettle", "Dobbin Fettle", SC, 144, 50, "goblin", "male", "goblin/goblin_11", "I used to blow things up for a living. I grow marrows now, and I'd thank you not to laugh."),
]
FORMS = [
    form("fault_line", "Geomancy", "Terrakhan, the Fault Line", "main_hand", "mace_1h", "caster", ("gear_epic_mace_1h_3", .07, 1.1, 1.0), {"strength": 28, "intellect": 36, "stamina": 20}, {"spell_power": 88, "crit_chance_spell": 22},
         lambda g: proc("damage_cast", 16, 5, f"Your damaging spells have a chance to open the Fault: {round(300 * g)} Nature damage to your target, and up to 3 other enemies take 40% of the spell's damage.",
                        damage_flat=round(300 * g), school="nature", splash_damage={"pct": .4, "school": "nature", "max_targets": 3}),
         "The ground's only ever still because it's got manners."),
    form("green_hill", "Grovekeeper", "Terrakhan, the Green Hill", "main_hand", "mace_1h", "healer", ("gear_epic_mace_1h_3", .33, 1.1, 1.1), {"intellect": 40, "spirit": 28, "stamina": 18}, {"healing_power": 138},
         lambda g: proc("heal_cast", 16, 4, "Your heals have a chance to make things grow: the ally's healed over 5 turns for 120% of your healing power, and up to 2 others are healed for 25% as much.",
                        hot("green_hill", "Something Growing", 5, 1.2), splash_heal={"pct": .25, "max_targets": 2}),
         "There's a daisy on it. You've picked it four times now, and there's still a daisy on it."),
    form("old_mountain", "Mountain King", "Terrakhan, the Old Mountain", "main_hand", "mace_1h", "tank", ("gear_epic_mace_1h_3", .58, .5, 1.1), {"strength": 32, "stamina": 62}, {"defense_rating": 38, "block_value": 48},
         lambda g: proc("damage_taken", 14, 5, f"When you're hit, the mountain has a chance to settle on you: you gain {round(1100 * g)} armor and a ward that absorbs 8% of your maximum health for 3 turns.",
                        buff("old_mountain", "The Old Mountain", 3, armor=round(1100 * g)), ward("bedrock", "Bedrock", 3, .08)),
         "Weather's a sort of argument, and mountains always win it by saying nothing."),
    form("long_stride", "Wildwalker", "Terrakhan, the Long Stride", "main_hand", "mace_1h", "melee_dps", ("gear_epic_mace_1h_3", .12, 1.2, .95), {"strength": 74, "stamina": 28}, {"crit_chance_physical": 38, "hit_rating": 20},
         lambda g: proc("crit", 22, 4, f"Your critical strikes have a chance to set the hill running: you attack again at once, and gain {round(60 * g)} Strength for 3 turns.",
                        buff("long_stride", "The Long Stride", 3, strength=round(60 * g)), extra_attack=True),
         "Hills don't walk often. You really don't want to be in front when one does."),
]
QUESTS = [
    step(ID, 1, "It Turned Around Again", TN, None, "hania",
         "You felt it before you picked it up. It isn't a spirit in a stone, you've met those. It's a stone's child. It's a bit of something that's alive, and very young, and it's looking for somebody.\n\nIt points east when it's in your left hand, and when you walk that way it gets warmer. There's a tauren in the Needles who counts the stones there. She'd know if one was missing.",
         [talk("clwq_warm_pebble", "Take the pebble to Hania Stonecount at Redhoof Mesa, in Southern Thousand Needles")], "It gives a tiny shiver in your pocket.",
         "Oh, that's hers! She's been shedding them. She does it when she's upset.\n\nI count the mesas every morning, and my mother did, and there've always been sixty-one. Nine days ago there were sixty-two.\n\nShe walked here. I followed the track, and she's come out of the east, right across the sea floor. She's a hill. She's not even a big one. And she's lain down in the middle of my mesas, as close as she can get, with her back against the tallest, and every night she makes this noise. I think that she thinks they're her family. And they don't answer."),
    step(ID, 2, "Where Hills Come From", SC, "hania", "fettle",
         "I asked her where home was, as well as I could. You put your forehead on her and you wait. I got heat, and soot, and a big round hole.\n\nThat's the Searing Gorge. There used to be a ridge there. My grandmother had a song about it, twelve sisters with their feet in the fire. Go and see what's left, would you? And ask somebody what they did with it.",
         [look(SC, "Look for the twelve sisters around the Slag Works and the Cinder Rise, in the Cauldron", [
             (142, 46, 6, "You count the holes. They're neat, and round, and very deep, and there are eleven of them in a row. Beside each one there's a number painted on a board, and a tick."),
             (136, 114, 6, "The twelfth board's been knocked flat, from underneath. There's a groove going away from it down the hill. It's the kind of mark that a child would leave if it was dragging a blanket.")])],
         "Take the pebble. It'll be braver if it's with you.",
         "I know which one you mean. I'm the one who lit the fuses.\n\nIt was good stone, and there was silver in it. We did them one at a time, biggest first. And every time we did one, the others hummed. The lads said it was the wind. I was up there on the last night, at number twelve, the little one, and I'd got the match in my hand. And it said, \"Please.\"\n\nI put the match out. I walked down that hill, and I've never been back to work. I've got nine marrows and a bad conscience."),
    step(ID, 3, "Tailings", FP, "fettle", "fettle",
         "There's something else you ought to know about. You don't only get silver out of a mountain. You get waste. We'd pile it up around the back. The trade name's overburden. It's everything that wasn't worth having.\n\nEleven mountains' worth. And they were alive, weren't they? So what do you suppose was lying there, in that heap?\n\nIt got up in the spring. It went south. I had a letter from a mate in Un'Goro, who said that a mountain had come and sat on his camp. Go and look, but don't let it see the pebble.",
         [look(FP, "Look for what went south on the Cinder Fields, in Fire Plume Ridge", [
             (142, 92, 6, "It's been here. There's a camp under there, as flat as a letter. All the good stone within a mile's been picked up and taken, and there's a slope of gray rubbish where it stood."),
             (128, 84, 6, "It's left a sort of face behind it, pressed into the ash. It's got eleven different foreheads. You'd say that it was crying, but then you see that it's got its mouth open, and it goes back a long way.")])],
         "If the ground starts humming, that's not it. It's when it stops.",
         "It's got eleven faces? That's every one of them, then.\n\nIt isn't them, mind. It's only what we left. It's all the pain and none of the mountain, and it wants the rest of itself. There's only one bit left that's worth having.\n\nIt'll be going to Thousand Needles. We'd better have something ready."),
    step(ID, 4, "The Heart That's Left", "The Emberdeep", "fettle", "hania",
         "When you kill a mountain, the heart goes back down. That's what the old dwarves say. It goes down to the fire where it was made, and it waits its turn.\n\nThere's one in the Emberdeep, right now. They call it the Mountain's Heart. It's gone wrong, down there on its own in the dark, and it's killing folk. When the whole place is hot, that's when it comes up. Put it out of its misery and bring me what's in the middle. Bring it to Hania, I mean. I can't go. How could I look at her?",
         [boss_down("The Mountain's Heart", "The Emberdeep", heroic=True), fetch("clwq_heartstone")],
         "Wear thick boots, and carry a spare pair.",
         "It's one of her sisters. She knew it, before you'd got it out of the bag. She lifted her whole front end off the ground.\n\nI've put it on a handle, because that's how you'll carry it, but I've left it as it was. It's called Terrakhan, she says. That's \"the eldest.\"\n\nIt's beating, but it's very slow, and it's cold. It's a mountain, and it's got nothing to stand on."),
    step(ID, 5, "Something to Stand On", "The Fallen Bluff", "hania", "fettle",
         "She needs roots. Mountains have got them, they go down for miles.\n\nThere are some old, old tauren who were turned into stone up on the Fallen Bluff, the Choir of Elders. They don't want to be there. They've been holding up that whole bluff on their shoulders. When you let them go, ask them for a bit of what they were standing on. Tell them who it's for. My great-uncle's one of them, and he couldn't ever say no to a child.\n\nThen go and get that goblin. I want a word with him.",
         [boss_down("The Choir of Elders", "The Fallen Bluff"), fetch("clwq_elders_footing")],
         "Tell my great-uncle that there are sixty-two now.",
         "She wants to see me? Oh, dear me.\n\nAll right, let me get my hat.\n\nI took her a marrow. I didn't know what you take. And I stood there, and I said I was sorry, and I said it eleven times, one for each. And she put a pebble in my hand. It's warm, and it keeps turning around to look at me.\n\nThere's dust on the skyline. It's a big one."),
    step(ID, 6, "Overburden", TN, "fettle", "hania",
         "I know how that heap's put together, because I put it there. It's loose stuff on the outside, tons of it, and you can hit it all day. But if you keep on, it'll slip. It'll go right down one side, and then you'll see what's in the middle, and it's soft, and it's red. That's when you all go for it. It'll pull itself together again, so be quick.\n\nIt'll come over the Anvil. She won't run. I've told her to, and she won't. She's got sixty-one new sisters, and she's got between them and it.\n\nI've brought some powder. It's for making noise with, this time.",
         [fight("clw_overburden", "Stop Overburden with your party at the Anvil, in Southern Thousand Needles")],
         "Eleven of them. Remember that they're in there.",
         "It just came apart. It was so tired. And all those stones rolled down, and they stopped in a ring around her, and it was only gravel, except that it was humming. All eleven notes.\n\nAnd then the mesas answered. I've been listening to those rocks for fifty years, and I'd never heard one peep out of them. The big one went first. It was so low that my teeth hurt.\n\nIt's sixty-two now. I've painted it on the board.\n\nDobbin won't go home. He's planting things on her, and she likes it, because it tickles. And you'd better keep Terrakhan. She'll break the ground for you, or grow it, or be it, or run across it. She says that you've got good feet."),
]
DROPS = {
    "The Mountain's Heart": ("clwq_heartstone", "Slow Heartstone", "It beats about once an hour. It's worth waiting for.", 1.0, "cb_gray_stone"),
    "The Choir of Elders": ("clwq_elders_footing", "The Elders' Footing", "There are nine pairs of hoofprints worn into it.", 1.0, "cb_brass_fitting"),
}
CREATURES = {
    "Overburden": ("elemental_bruiser", 61, 2.6, "mar_boss_landslide", "boss", "nature", ["All Eleven Foreheads", "Loose Stuff", "Everything Not Worth Having"], "The Whole Heap Slips"),
}
TUNE = {"Overburden": (2.6, 2.6)}
FIGHTS = [
    dict(id="clw_overburden", zone=TN, at=(18, 122), radius=6, level=60, trial="shell", school="nature", where="the Anvil", tune={"health": 2.5, "damage": 5.0}, waves=[["Overburden"]],
         intro="It comes over the edge of the Anvil like a landslide that's changed its mind. There are eleven faces in it, and they're all looking past you, at a small hill with its back to the mesas.",
         won="It stops, and it leans, and it all goes quietly downhill. When the dust clears there's a ring of stones around the little hill, and she's put her head down on the nearest.",
         trial_words={"title": "The heap", "shell_name": "Tons of Loose Rock", "soft_name": "What They Left In", "cracks": "One whole side of it slips away, and there's something soft and red in the middle! Hit it now, everybody!", "burst": "It comes down on top of everybody like a cartload of bricks!",
                      "shut": "The rocks roll back uphill, and the red's covered over."}),
]
