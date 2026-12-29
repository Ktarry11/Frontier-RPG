"""The Shaman's: Raugrim. In the old tongue "rau" is what you say before you ask an elder for something. Somebody's stopped asking."""
from tools.class_weapon_chains import boss_down, buff, curse, fetch, fight, form, kill, look, proc, step, talk, who

ID, CLASS, TITLE = "shaman", "Shaman", "The Word Before Asking"
ORG, SW, FP, WM, DN = "Orgrimmar", "Stonetalon West", "Fire Plume Ridge", "Western Mulgore", "Darkshore North"
START = {"item_id": "clwq_cracked_totem", "name": "Cracked Storm Totem", "icon": "qi_totem",
         "description": "Four faces are carved into it, and all four of them have their eyes screwed shut. An iron band's been hammered around the middle."}
PEOPLE = [
    who("mahgra", "Seer Mahgra", ORG, 34, 36, "orc", "female", "orc/orc_w10", "Sit, if you like. The wind and I were only arguing."),
    who("tovan", "Tovan Cloudhoof", SW, 105, 30, "tauren", "male", "tauren/tauren_m9", "The mountain's been holding its breath since the new moon. I don't like it."),
]
FORMS = [
    form("stormbreaker", "Enhancement", "Raugrim, the Stormbreaker", "two_hand", "mace_2h", "melee_dps", ("gear_epic_mace_2h_1", .6, 1.2, 1.1), {"agility": 60, "stamina": 28}, {"attack_power": 60, "crit_chance_physical": 30, "haste": 18},
         lambda g: proc("crit", 20, 4, f"Your critical strikes have a chance to break the storm: you attack again at once, and lightning hits your target for {round(210 * g)} Nature damage.",
                        extra_attack=True, damage_flat=round(210 * g), school="nature", power="attack"),
         "What mage?"),
    form("mountains_oath", "Enhancement Tank", "Raugrim, the Mountain's Oath", "main_hand", "mace_1h", "tank", ("gear_epic_mace_1h_1", .09, .8, 1.0), {"agility": 36, "stamina": 60}, {"defense_rating": 34, "block_value": 40},
         lambda g: proc("damage_taken", 14, 5, f"When you're hit, the mountain has a chance to answer: you gain {round(900 * g)} armor and {round(60 * g)} Stamina for 3 turns, and whatever hit you is shaken, dealing 8% less damage.",
                        buff("mountain", "The Mountain's Oath", 3, armor=round(900 * g), stamina=round(60 * g)), curse("shaken", "Shaken", 3, damage_dealt_pct=-8)),
         "It promised that it wouldn't move, and it's never been asked twice."),
    form("dugors_fury", "Elemental", "Raugrim, Dugor's Fury", "main_hand", "mace_1h", "caster", ("gear_epic_mace_1h_1", .68, 1.2, 1.1), {"intellect": 38, "stamina": 18}, {"spell_power": 96, "crit_chance_spell": 40},
         lambda g: proc("damage_cast", 28, 3, f"Your spell crits have a chance to set off Dugor's Fury: 2 or 3 more Lightning Bolts go out at once for {round(80 * g)} Nature damage. Each one that crits fires another, up to 9, and each bolt is 15% weaker than the last.",
                        crit_only=True, damage_flat=round(80 * g), school="nature", power_coef=.15, volley={"bolts": [2, 3], "most": 9, "name": "Lightning Bolt", "fade": .15}),
         "Just the one Lightning Bolt, then."),
    form("deep_tide", "Restoration", "Raugrim, the Deep Tide", "main_hand", "mace_1h", "healer", ("gear_epic_mace_1h_1", .52, 1.1, 1.1), {"intellect": 40, "spirit": 26, "stamina": 16}, {"healing_power": 140},
         lambda g: proc("heal_cast", 15, 4, "Your heals have a chance to bring the Deep Tide in: up to 3 other allies are healed for 30% as much, and 3% of your mana comes back with it.",
                        splash_heal={"pct": .3, "max_targets": 3}, grant_resource={"resource": "mana", "pct_max": .03}),
         "Water's never in a hurry, and it hasn't ever been late."),
]
QUESTS = [
    step(ID, 1, "The Shut Eyes", ORG, None, "mahgra",
         "You've held a hundred totems, and you've never held one that was afraid. When you put your thumb on the iron band, all four of the carved faces flinch.\n\nThere's an old seer in the Valley of Wisdom, in Orgrimmar, who made totems before most of the city was built. She'll know whose work it is.",
         [talk("clwq_cracked_totem", "Take the cracked totem to Seer Mahgra in the Valley of Wisdom, in Orgrimmar")], "You carry it wrapped in a wet cloth. It seems to like that better.",
         "Take that off my table. No, wait, give it here.\n\nThat's a binding iron. I ought to know, because I made the first one. We were losing a war, and the elements wouldn't come, and I was young and I was frightened. So I stopped asking them. I made them.\n\nI threw every one of those irons into the sea. That was forty years ago. And this one's still warm from the forge."),
    step(ID, 2, "Rau", SW, "mahgra", "tovan",
         "There's an old word, and nobody uses it now. The word's \"rau\", and it's what you say to an elder before you ask for something. It means, I know that you can say no.\n\nI had a pupil called Drogath, who thought that it was a waste of breath. He had more power in him than I ever did, and he couldn't bear to be told no. I sent him away. I should've done more than that.\n\nGo to Stonetalon Peak. Tovan Cloudhoof sits with the mountain there, and he says that it's stopped talking. Go up there and listen, and then say the word.",
         [look(SW, "Listen to the mountain at three places on Stonetalon Peak, in Stonetalon West", [
             (105, 24, 5, "There's an iron spike driven into the bare rock, as long as you are. The stone's gone white all around it, the way that a hand does when it's gripping something."),
             (110, 60, 6, "A streambed runs down between the sequoias. The water's standing still in it. It's not frozen. It's only waiting to be told what to do."),
             (98, 30, 5, "You put your palm flat on the peak, and you say the word. Nothing happens for a very long time. Then, a long way down, something enormous lets go of a breath.")])],
         "Say it as if you mean it. They've been lied to a good deal lately.",
         "I felt that! Did you feel that? The whole ledge moved.\n\nWhat did you say to it? I've been shouting at it for a month."),
    step(ID, 3, "Four Irons", FP, "tovan", "tovan",
         "Drogath was here. He came with iron and with thirty of his followers, and he put that spike in, and he took the mountain's voice out with it. I tried to stop him. I'm still picking the stones out of my back.\n\nHe's taking one of each. He's had earth from here. He'll have gone to Fire Plume Ridge for the fire, and to the coast of Darkshore for the water. Go to both. Pull the irons out if you can, and ask them where he's going next. They'll tell you, if you ask properly.",
         [look(FP, "Pull the iron out of the Plume at Fire Plume Ridge, in Un'Goro", [
             (100, 74, 7, "The spike's glowing white, and it burns you right through your gloves. When it comes loose, the whole ridge lights up like a feast day. A small flame hops down onto your boot. \"North,\" it crackles. \"He asked where the wind sleeps.\"")]),
          look(DN, "Pull the iron out of Cliffspring River, in Darkshore North", [
             (119, 80, 7, "It's wedged under the falls, and the river's running around it in a circle, over and over. You say the word first. The iron comes away in your hand, and the river goes past you all at once, laughing like something that's been let out of school.")])],
         "Don't be proud with the fire. It can tell.",
         "He wants the wind. Of course he does. He's got the earth and the fire and the water already, and the wind's the only one that's ever truly free.\n\nIt sleeps on Windfury Ridge, in Mulgore. My grandmother used to take me there to be sung at."),
    step(ID, 4, "Where the Wind Sleeps", WM, "tovan", "mahgra",
         "You've got to get there before the last iron goes in. His people will be holding the ridge. They're shamans, some of them, or they used to be. They've got bound things walking in front of them, on chains, and those don't want to fight you. Break the chains if you can. If you can't, then at least be quick about it.\n\nTake everybody that you trust. I'd come too, but I can't stand up straight yet.",
         [fight("clw_windfury_ridge", "Drive Drogath's binders off Windfury Ridge, in Western Mulgore"), kill("Hollowed Plainstrider", 8, WM)],
         "When the wind changes, get down flat.",
         "So he got away with it. He's got all four.\n\nIt isn't your fault. I know the way that he works. He'd have had the iron in before you ever saw the ridge, and he'd have left the others there to die for him while he walked away.\n\nI taught him that iron. I drew it for him in the sand."),
    step(ID, 5, "The Heart of the Hammer", "The Black Ordu", "mahgra", "mahgra",
         "There was a hammer once, called Raugrim. \"Rau\" is the asking, and \"grim\" is the storm. The first of us didn't forge it. She asked for it. She climbed up into a thunderhead, and she said please, and this is what came down.\n\nI had it in my hands on the day that I made the first iron, and it broke. It broke itself. The head went to a horde on the steppes, and it's been hung in the Black Ordu's war drum ever since. Tulga beats it. They only bring out the great drum when they're all in arms.",
         [boss_down("Khan Temir of the Tenth Banner", "The Black Ordu", "black_ordu", heroic=True), fetch("clwq_hammer_head")],
         "They'll be drumming. When it stops, you want to be somewhere else.",
         "There you are, old friend.\n\nIt won't look at me. No, I don't expect it to. You'd better be the one who holds it."),
    step(ID, 6, "The Last Coal of the First House", "The Underforge of the First House", "mahgra", "mahgra",
         "It wants all four of them back in it before it'll wake. I can give it a stone from the Peak, and Tovan's sent a jar of the river. The wind goes where it likes, and I think that it's taken a liking to you. But it needs a fire that's never been bound by anybody.\n\nThere's a forge under the First House where the fire was invited in. It's stayed for a thousand years because it was asked to. Something down there has stopped being polite about it. There's an engine called Thrundvar that eats and eats. Put it out, and then ask the fire if it would like to come with you.".replace("stopped being polite about it", "forgotten its manners"),
         [boss_down("Thrundvar, the Engine That Hungers", "The Underforge of the First House"), fetch("clwq_invited_flame")],
         "Say the word before you reach for it. I mean it.",
         "It came with you. You didn't have to carry it at all, did you? It's just been following you down the street.\n\nLook at the hammer. Look at the faces on the totem. They've got their eyes open."),
    step(ID, 7, "Drogath the Taker", WM, "mahgra", "mahgra",
         "He's back on the Golden Plains, and the sky's gone black over him. He's put all four irons into his own armor. He wears one of them at a time, and he throws it at whatever's in front of him, and when he's used it up then he pulls out the next.\n\nThey hate it. That's what'll save you. Each time that he drags one of them out, it'll stand there in front of him on its chain. Break the chain, and it won't come back to him, and for a little while he'll have nothing on at all.\n\nTake your friends, and take Raugrim. I'm coming as well. I want him to see me.",
         [fight("clw_the_taker", "Defeat Drogath the Taker on the Golden Plains, in Western Mulgore")],
         "Ask them for help. They don't owe you a thing, and I think they'll come.",
         "I told him that I was sorry. I said, I made the thing that made you, and I should have said it to you a long time ago.\n\nHe asked me if he could have some water. He didn't take it, he asked for it. And it came up out of the ground for him, right by his hand, and he cried like a child.\n\nThat's the last iron. I've thrown it in the forge myself.\n\nRaugrim's yours now. It'll be a hammer when you want to break something, and it'll be a mountain when you want to stand in front of somebody. It'll shout for you, or it'll mend for you. You only have to remember to say the word first. It can always say no, and it won't."),
]
DROPS = {
    "Khan Temir of the Tenth Banner": ("clwq_hammer_head", "Head of Raugrim", "It's a lump of dark metal with a storm going around inside it, very slowly.", 1.0, "cb_storm_cell"),
    "Thrundvar, the Engine That Hungers": ("clwq_invited_flame", "Flame That Was Asked", "It isn't in anything. It's just floating along beside you.", 1.0, "cb_ember_tin"),
}
CREATURES = {
    "Drogath the Taker": ("humanoid_caster", 61, 2.4, "br_overlord", "boss", "nature", ["Bolt on a Leash", "Iron in the Vein", "Takes What He's Owed"], "Hammer of Four Irons"),
    "Ironbinder Grathka": ("humanoid_caster", 60, 2.2, "st_grim_shaman", "boss", "nature", ["Chain Spark", "Rusting Hex", "Pulls the Leash"], "Drives the Spike"),
    "Drogath's Ironbinder": ("humanoid_caster", 60, 1.0, "orc_deserter", "caster", "nature", ["Leashed Lightning", "Shackle Burst", "Iron Hex"], None),
    "Bound Ember": ("elemental_bruiser", 60, 1.2, "elemental_fire_2", "warrior", "fire", ["Chained Flare", "Scalding Link", "Smothered Rage"], None),
    "Bound Boulder": ("elemental_bruiser", 60, 1.4, "elemental_earth_1", "warrior", "physical", ["Fist in a Shackle", "Rolling Weight", "Braced Against the Chain"], None),
    "Bound Tide": ("elemental_caster", 60, 1.2, "elemental_water", "warrior", "frost", ["Dragged Wave", "Undertow on a Leash", "Cold and Sorry"], None),
    "Bound Gale": ("elemental_caster", 60, 1.2, "elemental_air_1", "warrior", "nature", ["Caged Gust", "Howl Through the Bars", "Spins in Place"], None),
}
TUNE = {"Drogath the Taker": (2.4, 1.6), "Ironbinder Grathka": (1.8, 2.0)}
FIGHTS = [
    dict(id="clw_windfury_ridge", zone=WM, at=(150, 28), radius=6, level=60, where="Windfury Ridge", tune={"health": 2.5, "damage": 6.0},
         waves=[["Drogath's Ironbinder", "Bound Ember", "Drogath's Ironbinder"], ["Bound Boulder", "Bound Tide", "Drogath's Ironbinder"], ["Ironbinder Grathka", "Drogath's Ironbinder"]],
         intro="There's no wind on the ridge at all. A ring of shamans is standing with iron in their hands, and on the ends of the chains there are things made of fire and stone, with their heads down.",
         between=["The chains go slack. What was on the end of them looks at you, and it's gone.", "\"He's already finished here,\" says a woman with a hammer. \"You're only cleaning up.\""],
         won="The iron's in the rock, right up to the head, and there's a bare place on the top of the ridge where the grass has forgotten how to move."),
    dict(id="clw_the_taker", zone=WM, at=(100, 85), radius=6, level=60, trial="elements", where="the Golden Plains", tune={"health": 2.2, "damage": 5.0}, waves=[["Drogath the Taker"]],
         elements=[["Fire", "Bound Ember", "fire"], ["Earth", "Bound Boulder", "earth"], ["Water", "Bound Tide", "water"], ["Air", "Bound Gale", "air"]],
         intro="He's standing in the middle of the plain with four irons burning in his armor. \"Mahgra,\" says Drogath, over your shoulder. \"You're late, and I've done what you were too scared to.\"",
         won="The last iron cracks, and all four of them come out of him at once, and they go up. For a moment there's fire and rain and stone and wind in the sky together, and then it's only a fine evening.",
         trial_words={"title": "Drogath is wearing", "open_name": "Nothing Left to Wear", "open": "The chain breaks! It won't go back to him, and Drogath's standing there with nothing between him and you!",
                      "turns": ["Drogath tears the fire out of his chest, and it burns everybody!", "He drags the stone up over himself like a wall. You'll hardly scratch him until the chain's broken!", "The water closes his wounds, and it doesn't want to!", "The wind howls around his hammer. He's hitting much harder!"]}),
]
