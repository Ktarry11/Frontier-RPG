"""The Warrior's: Karghul. Five people held a gate for one night, and one of them sold it. He's been digging up the other four ever since."""
from tools.class_weapon_chains import boss_down, fetch, fight, look, talk

ID, CLASS, TITLE = "warrior", "Warrior", "The Five at the Wall"
ORG, EH, AC, AE, WP, HE, MU = "Orgrimmar", "Eastern Hillsbrad", "Arathi Central", "Arathi East", "Western Plaguelands South", "Hinterlands East", "Western Mulgore"

START = {"item_id": "clwq_axe_head", "name": "Shattered Blade of Karghul", "icon": "cb_forge_slag",
         "description": "Half an axe head, and it's still sharp. There are five names cut into the steel, and one of them's been scratched out."}
PEOPLE = [
    {"npc_id": "clw_varsha", "name": "Varsha Coldtongs", "zone": "orgrimmar", "zone_name": ORG, "x": 40, "y": 100, "facing": "down", "race": "orc", "gender": "female", "art_dir": "assets/npcs/orc/orc_w7",
     "greeting": "I mend what other smiths have given up on. Put it on the bench and let me have a look at it."},
    {"npc_id": "clw_elspeth", "name": "Captain Elspeth Marrow", "zone": "arathi_central", "zone_name": AC, "x": 98, "y": 135, "facing": "down", "race": "human", "gender": "female", "art_dir": "assets/npcs/human/female/earth_w21",
     "greeting": "I'm keeping this road open until somebody better comes along. Nobody has yet. What do you need?"},
]

def _worldsplitter(g):
    a = round(1100 * g)
    return {"trigger": "on_crit", "chance": 22, "icd": 4, "splash_damage": {"pct": .5, "school": "physical", "max_targets": 3},
            "apply_effect": {"effect_id": "clw_worldsplitter", "name": "Split Wide", "effect_type": "debuff", "duration": 4, "stat_mods": {"armor": -a}, "on_target": True},
            "describe": f"Your critical strikes have a chance to split the ground: up to 3 other enemies take 50% as much damage, and your target loses {a} armor for 4 turns."}


def _ironwall(g):
    v = round(74 * g)
    return {"trigger": "on_block", "chance": 35, "icd": 5, "apply_effect": [
        {"effect_id": "clw_ironwall_ward", "name": "The Gate Is Shut", "effect_type": "buff", "duration": 3, "stat_mods": {}, "absorb_pct_max_health": .08, "on_target": False},
        {"effect_id": "clw_ironwall", "name": "Nobody Passes", "effect_type": "buff", "duration": 3, "stat_mods": {"stamina": v}, "on_target": False}],
        "describe": f"When you block, you have a chance to gain a ward that absorbs 8% of your maximum health and {v} Stamina, for 3 turns."}


def _redstorm(g):
    v = round(96 * g)
    return {"trigger": "on_crit", "chance": 18, "icd": 4, "extra_attack": True, "grant_resource": {"resource": "rage", "amount": 6},
            "apply_effect": {"effect_id": "clw_redstorm", "name": "Red Storm", "effect_type": "buff", "duration": 3, "stat_mods": {"attack_power": v}, "on_target": False},
            "describe": f"Your critical strikes have a chance to raise the Red Storm: you attack again at once, gain 6 Rage, and gain {v} attack power for 3 turns."}


FORMS = [
    dict(key="worldsplitter", label="Arms", name="Karghul, the Worldsplitter", slot="two_hand", weapon="axe_2h", identity="melee_dps", icon=("gear_epic_axe_2h_2", .06, 1.3, 1.08),
         primary={"strength": 150, "stamina": 76}, secondary={"crit_chance_physical": 82, "hit_rating": 34}, effect=_worldsplitter,
         flavor="Karghul swung it once at the gate of Thoradin's Wall, and there's still a crack in the road."),
    dict(key="ironwall", label="Protection", name="Karghul, the Ironwall", slot="main_hand", weapon="axe_1h", identity="tank", icon=("gear_epic_axe_1h_1", .58, 1.0, 1.05),
         primary={"stamina": 88, "strength": 34}, secondary={"defense_rating": 44, "parry_rating": 32}, effect=_ironwall,
         flavor="Tobin Marrow's shield-iron is folded into the edge. He'd have liked that."),
    dict(key="red_storm", label="Fury", name="Karghul, the Red Storm", slot="main_hand", weapon="axe_1h", identity="melee_dps", icon=("gear_epic_axe_1h_2", .99, 1.35, 1.0),
         primary={"strength": 66, "stamina": 28}, secondary={"crit_chance_physical": 40, "hit_rating": 17}, effect=_redstorm,
         flavor="It wants to be moving. Hold it still and you can feel it pull."),
]

QUESTS = [
    dict(id="clw_warrior_1", title="The Shattered Blade", zone=ORG, to="clw_varsha",
         asks="This was a war axe once. It's been broken across the middle, and half of it's gone. Five names are cut into the steel in five different hands, and the last of them's been scratched out so hard that the metal's bent.\n\nThere's a smith's mark on the back. It belongs to a forge in Orgrimmar.",
         do=[talk("clwq_axe_head", "Take the shattered blade to the Forge Row in Orgrimmar")],
         yes="The edge cuts through the cloth that you wrap it in. You find a thicker cloth.",
         done="Shut the door.\n\nThat's Karghul's axe. My mother forged it. Before I was born there was an internment camp at Durnholde, and one winter night six hundred of our people walked out of it and ran for the hills. The garrison went after them. The only way through was the gate in Thoradin's Wall, and five warriors stood in it until morning.\n\nEverybody got away except for those five. That's how it's always been told to me. But my mother cut those names herself, and she never scratched one out."),
    dict(id="clw_warrior_2", title="Five at the Wall", zone=EH, frm="clw_varsha", to="clw_elspeth",
         asks="Karghul, who led them. Tal'zira, a troll, who kept them on their feet. Ohanu, a tauren, who carried the ones that couldn't run. Tobin Marrow was a human, and one of the garrison. He was on guard that night, and he opened the gate, and then he picked up his shield and stood on our side of it.\n\nThe fifth was Karghul's brother, Ruzgar. That's the name that's gone.\n\nGo to the Wall and see what's left there. Then find Tobin's daughter. She's a captain now, on the Refuge Road in Arathi.",
         do=[look(EH, "Search the gate in Thoradin's Wall, in the east of Eastern Hillsbrad", [
             (134, 142, 4, "The front of the gate's all scars. They came at it with axes and with fire, and then with a ram. None of it got through. There's a crack in the road here that's as long as a cart."),
             (141, 146, 4, "Four sets of bootprints were pressed into the mud behind the gate, and they've set hard. They're side by side, and all of them face out."),
             (136, 148, 4, "There's a small door around the back, for the garrison's own use. It wasn't broken. Somebody lifted the bar off and leaned it against the wall, and there's a fifth set of prints beside it. Those ones are walking away.")])],
         yes="My mother used to say that a wall tells you everything if you look at both sides of it.",
         done="From the inside. You're sure of it?\n\nMy whole life I've been told that my father was a traitor. The garrison struck him off the rolls. My mother had to sell the house. And all that time it was the other one, it was his friend, who took the bar off and let them in behind him.\n\nI'm glad that you've come. I've been needing somebody to tell this to. Three weeks ago somebody dug up his grave."),
    dict(id="clw_warrior_3", title="The Empty Grave", zone=AE, frm="clw_elspeth", to="clw_elspeth",
         asks="He's buried at the Far Cairn, on the east coast, because it's the only ground that would have him. I went up there with flowers and I found a hole. I'm a soldier. I've seen graves robbed before, and I've never seen one with frost in it.\n\nWould you look at it for me? I haven't been able to go back. See if they left anything, and see which way they went.",
         do=[look(AE, "Search the Far Cairn and the shore near it, in Arathi East", [
             (183, 52, 5, "The stones have been moved one at a time and stacked. Whoever did it was careful. The earth's frozen as hard as iron, in the middle of a warm day, and there's an orcish rune cut in the bottom of the grave. It says \\\"Come and serve.\\\"".replace('\\"', '"')),
             (123, 112, 5, "There's a landing place here, and drag marks. A gray man's coat has caught on a rock, and there's a ferry token in the pocket, stamped with the arms of Andorhal.")])],
         yes="His shield was buried with him. If you find it, I'd like to have it back.",
         done="He wrote that in orcish?\n\nThen it's him. It's Ruzgar, and he's still alive, or he's something that's near to it. I know what they pay in Andorhal. They pay you in years, and they don't tell you what you'll be when you've had them.\n\nHe sold them once. Now he's collecting them."),
    dict(id="clw_warrior_4", title="The Bonecaller of Andorhal", zone=WP, frm="clw_elspeth", to="clw_elspeth",
         asks="My scouts have found the coat's owner. He works for a necromancer called Vethkar, and Vethkar's set himself up in the ruins of Andorhal. He's got four stone tables laid out. One of them has my father's shield on it.\n\nI can't take soldiers in there. I'd be asking them to die for a man they've been told to spit on. But you've carried that blade this far. Bring everybody that you trust, and break his tables.",
         do=[fight("clw_andorhal", "Defeat Vethkar the Bonecaller in the ruins of Andorhal, in the Western Plaguelands")],
         yes="Kill him quickly. They're very good at getting back up.",
         done="That's it, that's his shield. There's the dent from when I dropped it down the stairs.\n\nVethkar's letters say that he's already sent my father north to his master, and two more with him. There's only Karghul's own grave that they haven't found, because nobody knows where it is.\n\nHere, take this. It's the iron rim off the shield. If your smith's going to mend that axe then I want a piece of him to be in it."),
    dict(id="clw_warrior_5", title="What the Living Remember", zone=MU, frm="clw_elspeth", to="clw_varsha",
         asks="Ohanu's people live in Mulgore, and Tal'zira's come from the Hinterlands coast. They ought to be told what's happened to their dead. It should come from somebody who can look them in the eye.\n\nAnd ask them about the axe. Karghul's body was never found, but somebody carried that blade away from the Wall. I think that one of the families has been keeping the rest of it.",
         do=[look(MU, "Visit Ohanu's resting place at Kodo Rock, in Western Mulgore", [
             (160, 140, 6, "The burial platform's been thrown down. An old tauren is setting it up again by himself, and you help him with the heavy end. \"He carried forty people through that gate on his back,\" he says. \"He went back for the axe last of all. He gave the haft to my grandmother, and she said that somebody would come for it.\" He's got it wrapped in kodo hide.")]),
             look(HE, "Visit Tal'zira's shrine on the Long Beach, in Hinterlands East", [
             (208, 66, 6, "There's a ring of white shells around an open grave. A troll woman looks at the blade for a long time. \"She knew it was him,\" she says. \"She saw him lift the bar. She could have run. She said that if she ran, then Karghul would turn around to see why, and he'd know. She didn't want him to die knowing.\"")])],
         yes="Go gently with them. It's been thirty years, and it'll feel like this morning.",
         done="So Karghul never knew.\n\nI don't know if that's better or worse. My mother must have found out. She must have scratched that name off herself, and never told me why.\n\nPut the haft here, next to the blade, and the shield-iron next to that. I can mend this. There are two things that I haven't got, and neither one of them's going to be easy."),
    dict(id="clw_warrior_6", title="The Khan's Trophy", zone="The Black Ordu", frm="clw_varsha", to="clw_varsha",
         asks="There was a red stone set into the axe where the blade meets the haft. It's a heartstone, and it's what let my mother fold the steel so that it could change its shape in the hand. She only ever had the one.\n\nThe garrison took it off the battlefield and sold it. It's been through nine owners, and the last of them is Khan Temir of the Black Ordu. He wears it on his chest and he tells people that he won it.\n\nHe only wears it for war, so you'll have to go when his whole host's in arms.",
         do=[boss_down("Khan Temir of the Tenth Banner", "The Black Ordu", "black_ordu", heroic=True), fetch("clwq_heartstone")],
         yes="Don't let him talk. He'll tell you how he won it, and it takes an hour.",
         done="After thirty years, it's still warm.\n\nMy mother told me that it beats faster when there's a door behind you. I thought that she was telling me a story."),
    dict(id="clw_warrior_7", title="The Fire Under the World", zone="The Underforge of the First House", frm="clw_varsha", to="clw_varsha",
         asks="My forge isn't hot enough. My mother had one coal that came from the Underforge, from the fire that the First House was built on, and it went out on the day that she died.\n\nForgemaster Ostra keeps that fire now. She won't give any of it away, and she'll be standing in front of it with everything that she's ever made. Bring me one coal. I'll have the bellows ready.",
         do=[boss_down("Forgemaster Ilvane Ostra", "The Underforge of the First House"), fetch("clwq_coal")],
         yes="Keep the lid on it. If it goes out then I can't light it again.",
         done="Stand well back from it.\n\nThere's the blade, and there's the haft. There's Tobin Marrow's iron in the edge, and there's the heartstone, and now there's the fire. Hold it steady for me!\n\nLook at it. It's whole, or it will be when it's cooled. I've cut a clean line where the fifth name was, and I've left it empty.\n\nWe're out of time, though. Captain Marrow's sent a rider. There are lights on the road to Thoradin's Wall, and there's frost on the ground in front of them."),
    dict(id="clw_warrior_8", title="Until Morning", zone=EH, frm="clw_varsha", to="clw_varsha",
         asks="He's going back to the gate. He's got three of them walking with him, in the armor that they died in, and an army behind. There are farms on the other side of that wall now. There are eight hundred people asleep in Hillsbrad who don't know that he's coming.\n\nHe thinks that if he takes the gate this time, with his friends beside him, then he won't ever have sold it. That's what's left of his mind.\n\nMarrow's closing the bars. Take everybody that you've got. Nobody ought to have to hold that gate alone, and Karghul never did. Hold it until it's light, and don't let them past you, and when Ruzgar comes himself, finish it.",
         do=[fight("clw_the_gate", "Hold the gate at Thoradin's Wall with your party, in Eastern Hillsbrad")],
         yes="Leave the axe at your side until it's time. You'll know when, because it'll be hot.",
         done="Marrow was here before you. She'd ridden all night. She says that when Ruzgar fell, the other three put down their weapons, and they looked at the sun coming up, and her father saw her.\n\nHe saluted her, because she's a captain.\n\nThe garrison's putting his name back on the rolls. There's going to be a stone at the gate with four names on it.\n\nNow take it. It's called Karghul, because it's got more of him in it than any grave has. Turn the heartstone and the steel will follow you. It'll be long when you need to break a line, and short when you need a shield beside it, and quick when you've lost your temper. And there's an empty place in the metal, where the fifth name goes. I think that you ought to cut it."),
]

DROPS = {
    "Khan Temir of the Tenth Banner": ("clwq_heartstone", "Heartstone of Karghul", "A red stone the size of a fist. It has a pulse.", 1.0, "qi_heart_stone"),
    "Forgemaster Ilvane Ostra": ("clwq_coal", "Coal From the First Fire", "White light spills out from under the lid of the pot.", 1.0, "cb_ember_tin"),
}
CREATURES = {
    "Vethkar the Bonecaller": ("humanoid_caster", 60, 2.2, "necromancer", "boss", "shadow", ["Marrow Bolt", "Rot in the Bones", "Drinks the Tables Dry"], "Cracks the Slab"),
    "Ruzgar the Oathless": ("humanoid_warrior", 61, 2.4, "pl_death_knight", "boss", "frost", ["Frozen Cleaver", "Chill of the Empty Grave", "Thirty Years of Cold"], "Brother's Stroke"),
    "Tobin Marrow, Raised": ("humanoid_warrior", 60, 1.6, "scholo_boss_frost_lich", "warrior", "frost", ["Rimed Sword", "Shield to the Chest", "Holds His Ground"], None),
    "Ohanu, Raised": ("humanoid_warrior", 60, 1.6, "st_risen_tauren", "warrior", "physical", ["Totem Swing", "Lowered Horns", "Carries the Weight"], None),
    "Tal'zira, Raised": ("humanoid_caster", 60, 1.6, "wt_bloodscalp_headhunter", "caster", "shadow", ["Cold Hex", "Tide of Ghosts", "Shell-Curse"], None),
    "Oathless Marcher": ("humanoid_warrior", 60, 1.0, "skeleton_warrior_1", "warrior", "physical", ["Pitted Blade", "Frozen Shoulder", "Marches On"], None),
    "Oathless Hound": ("beast_basic", 60, 1.0, "pl_plaguehound", "beast", "physical", ["Teeth Like Icicles", "Pulls Down the Runner", "Bite That Won't Thaw"], None),
}
#: (health, damage) of its own, on top of the fight's (tools/sim_trials.py)
TUNE = {"Vethkar the Bonecaller": (1.8, 2.2), "Ruzgar the Oathless": (2.0, 2.2)}
FIGHTS = [
    dict(id="clw_andorhal", zone=WP, at=(57, 117), radius=5, level=60, where="the ruins of Andorhal", tune={"health": 2.5, "damage": 6.2},
         waves=[["Oathless Marcher", "Oathless Hound", "Oathless Marcher"], ["Oathless Hound", "Oathless Marcher", "Oathless Marcher", "Oathless Hound"], ["Vethkar the Bonecaller", "Oathless Marcher"]],
         intro="Four stone tables stand in the square, and the dead are standing around them in rows. A thin man looks up from the nearest one. \"You're early,\" he says. \"I haven't finished.\"",
         between=["\"Get up,\" Vethkar says to the ones that you've cut down. Some of them do.", "He's run out of people to stand behind. He picks up his staff."],
         won="The tables crack from end to end. There's a round shield lying under the last of them, with a dent in the rim."),
    dict(id="clw_the_gate", zone=EH, at=(138, 146), radius=5, level=60, trial="gate", where="the gate in Thoradin's Wall", tune={"health": 2.5, "damage": 6.0},
         waves=[["Oathless Marcher", "Oathless Hound", "Oathless Marcher"]], comes=["Oathless Marcher", "Oathless Hound", "Oathless Marcher"],
         champions=["Tal'zira, Raised", "Ohanu, Raised", "Tobin Marrow, Raised"], boss="Ruzgar the Oathless",
         intro="The bars go down behind you, all five of them. Frost comes up the road ahead of the marching, and it stops a yard short of your boots.",
         won="Ruzgar goes down on his knees in the gateway, and the frost goes out of him. The sun's on the wall. Three old soldiers lay down their weapons in the road, and there's nobody there anymore.",
         trial_words={"runner": "{who} breaks past your line and goes for the gate!", "runs": "Going for the Gate", "turned": "You've stopped it short of the gate.", "bar": "A bar splits behind you with a noise like a tree coming down.",
                      "lost": "The last bar breaks, and the army of the dead goes through the gate and past you.",
                      "champion": ["The frost parts for a troll with white shells in her hair. She raises her hand to bless you, and it's the wrong blessing.", "Something enormous is coming up the road with its head down.",
                                   "The next one has a guardsman's sword. From the top of the wall, Captain Marrow makes a sound that you've never heard a soldier make."],
                      "dawn": "There's a gray line along the hills. The marching stops, and Ruzgar walks out in front of it. \"Stand aside, brother,\" he says to the axe.",
                      "karghul": "The axe goes white in your hands. For a moment there's somebody standing next to you, very large, with his feet planted in the road.",
                      "breaks": "Ruzgar turns away from you and throws his whole weight at the gate! Hurt him, and he'll have to face you!", "faced": "He staggers back from the gate and rounds on you."}),
]
