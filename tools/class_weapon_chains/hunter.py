"""The Hunter's: Fenrath. A ghost wolf's bow, somebody who's skinning the greatest beasts in the world, and a sheepdog who's been holding a herd on her own."""
from tools.class_weapon_chains import boss_down, fetch, fight, kill, look, talk

ID, CLASS, TITLE = "hunter", "Hunter", "The Last of the Pack"
WM, WN, CS, NT = "Western Mulgore", "Winterspring North", "Central Stranglethorn", "Northern Tanaris"

START = {"item_id": "clwq_silent_bow", "name": "Silent Bow", "icon": "cb_bone_charm",
         "description": "A bow of white bone, and it's cracked along the grip. When you hold it to your ear you can hear something a long way off, running."}
PEOPLE = [
    {"npc_id": "clw_eleri", "name": "Eleri Pugh", "zone": "western_mulgore", "zone_name": WM, "x": 172, "y": 96, "facing": "down", "race": "human", "gender": "female", "art_dir": "assets/npcs/human/female/earth_w1",
     "greeting": "Stand still a minute, would you? It's nothing you've done. I'm listening for something."},
    {"npc_id": "clw_dorrin", "name": "Dorrin Frostpeak", "zone": "winterspring_north", "zone_name": WN, "x": 55, "y": 96, "facing": "down", "race": "dwarf", "gender": "male", "art_dir": "assets/npcs/dwarf/dwarf_4",
     "greeting": "I count the big cats up here. It used to take me all week."},
    {"npc_id": "clw_zulkari", "name": "Zul'kari", "zone": "central_stranglethorn", "zone_name": CS, "x": 101, "y": 92, "facing": "down", "race": "troll", "gender": "female", "art_dir": "assets/npcs/troll/troll_w16",
     "greeting": "Walk soft, hunter. This jungle's gone quiet, and I don't like it."},
]


def _howl(g):
    v = round(82 * g)
    return {"trigger": "on_crit", "chance": 20, "icd": 5, "apply_effect": [
        {"effect_id": "clw_howl", "name": "Howl of the Pack", "effect_type": "buff", "duration": 4, "stat_mods": {"attack_power": v}, "on_target": False},
        {"effect_id": "clw_hunted", "name": "Hunted by the Pack", "effect_type": "debuff", "duration": 4, "stat_mods": {"damage_taken_pct": .05}, "on_target": True}],
        "describe": f"Your critical strikes have a chance to raise the Howl of the Pack for 4 turns: you gain {v} attack power, and your target takes 5% more damage from everybody, your pet included."}


def _skypiercer(g):
    v = round(230 * g)
    return {"trigger": "on_crit", "chance": 18, "icd": 4, "extra_attack": True, "damage_flat": v, "school": "arcane", "power": "attack",
            "describe": f"Your critical strikes have a chance to loose a second arrow at once, and a spear of moonlight goes with it for {v} Arcane damage."}


def _thorn(g):
    return {"trigger": "on_crit", "chance": 22, "icd": 4, "apply_effect": [
        {"effect_id": "clw_thorn", "name": "Stalking Thorn", "effect_type": "dot", "duration": 5, "potency": 0, "damage_school": "nature", "power_coef": .8, "power": "attack", "on_target": True},
        {"effect_id": "clw_thorn_slow", "name": "Rooted Step", "effect_type": "debuff", "duration": 2, "stat_mods": {"haste": -25}, "on_target": True}],
        "describe": "Your critical strikes have a chance to plant a Stalking Thorn: Nature damage over 5 turns equal to 80% of your attack power, and the target loses 25 Haste Rating for 2 turns."}


FORMS = [
    dict(key="howl", label="Beast Mastery", name="Fenrath, Howl of the Pack", slot="ranged", weapon="bow", identity="ranged_dps", icon=("gear_epic_bow_1", .08, 1.1, 1.08),
         primary={"agility": 44, "stamina": 26}, secondary={"attack_power": 58, "hit_rating": 16}, effect=_howl,
         flavor="It hums when there's an animal beside you that trusts you."),
    dict(key="skypiercer", label="Marksmanship", name="Fenrath, the Skypiercer", slot="ranged", weapon="bow", identity="ranged_dps", icon=("gear_epic_bow_1", .57, 1.1, 1.05),
         primary={"agility": 49, "stamina": 13}, secondary={"crit_chance_physical": 31, "hit_rating": 14}, effect=_skypiercer,
         flavor="The wolf ran down the moon once. He was very pleased with himself, and he gave it back."),
    dict(key="thorn", label="Survival", name="Fenrath, the Stalking Thorn", slot="ranged", weapon="bow", identity="ranged_dps", icon=("gear_epic_bow_1", .33, 1.1, 1.0),
         primary={"agility": 56, "stamina": 26}, secondary={"crit_chance_physical": 18, "hit_rating": 14}, effect=_thorn,
         flavor="There's a live shoot growing out of the bone. It turns to follow whatever you're looking at."),
]

QUESTS = [
    dict(id="clw_hunter_1", title="The Silent Bow", zone=WM, to="clw_eleri",
         asks="It's carved out of a single rib, and there's nothing alive that's got a rib as long as that. The grip's cracked, and there's no string. A whistle's been tied to it with a piece of red wool. It's the flat metal sort that shepherds use.\n\nYou blow it. Nothing happens here. A long way to the south, on the plains of Mulgore, a dog barks once.",
         do=[talk("clwq_silent_bow", "Follow the whistle to the shepherd by the East Road, in Western Mulgore")],
         yes="You hang it on your back, and every horse on the road turns its head to look.",
         done="That's my whistle.\n\nMy name's Eleri, and I'm from Wales, that's on Earth. I had four hundred sheep and one dog, and when the worlds came together I lost all of them in the one night. A wolf found me. He was as big as a barn, and you could see the stars through him. He said that his name was Fenrath, and that he was the last of his pack, and he let me sleep against his side until it was morning.\n\nHe came back every winter. This winter he didn't come, and somebody left that bow on my step. The wool's mine. I tied it around his leg, for luck."),
    dict(id="clw_hunter_2", title="The Dog on the Plains", zone=WM, frm="clw_eleri", to="clw_eleri",
         asks="There's something else. My dog's alive. Fly, her name is. The tauren say that the kodo out there have started walking in straight lines, and there's only one thing in the world that would do that to a kodo.\n\nShe won't come in to me. Something's got her frightened, and she won't leave the herd. I've got a bad hip, and I can't get to her. Go and see what she's looking at. If you read the ground right, she'll show you.",
         do=[look(WM, "Follow the dog's trail: the Ravaged Caravan, Kodo Rock, and Wildmane Water Well, in Western Mulgore", [
             (132, 130, 5, "Thirty kodo went through here, four abreast. There's a second set of tracks down both sides of them, small and very quick. It's one animal, and she's kept every one of them off the caravan road."),
             (160, 140, 6, "The bull that led this herd is lying behind the rock. Somebody's taken his hide off in one piece, and they've left all the rest. The calves are standing in a ring with their backs to it, and there are paw prints all the way around the ring."),
             (46, 130, 6, "There's a trap at the edge of the water, and it's made of iron and sinew, and it's big enough for a house. It's been sprung. There's a tuft of black fur in it, and a brass tag. \"Property of Oskul, Hidemaster.\"")])],
         yes="Don't stare at her, if you see her. It's rude, to a collie.",
         done="She got herself out of that? With that little foot?\n\nOskul, is it? The tauren have told me about him. He used to be a hunter, and he was a good one. He's stopped hunting for food and he's stopped hunting for sport. He only takes the one animal out of each country now, the greatest one, and all he wants is the skin.\n\nHe's killed Fenrath, hasn't he? That's a rib."),
    dict(id="clw_hunter_3", title="The Empty Rock", zone=WN, frm="clw_eleri", to="clw_dorrin",
         asks="We've got to know what he's making. Nobody needs that many skins.\n\nThere's a dwarf up in Winterspring called Dorrin Frostpeak, who watches the frostsabers. He's written to every camp there is, asking if anybody's lost something big. Go up and see him. Have a look at Frostsaber Rock on the way there, and tell him what you see. I don't think that he'll have wanted to go and look himself.",
         do=[look(WN, "Search Frostsaber Rock, in Winterspring North", [
             (45, 48, 6, "It ought to be covered in cats. There are three of them, right at the top, and they're all looking down at the same place in the snow."),
             (52, 42, 6, "The matriarch's here. She was as long as a wagon. He's taken her hide, and he's closed her eyes afterward, very neatly. There's a chalk mark on the ice beside her. It's a list, and she's the ninth thing on it.")])],
         yes="Wrap up warm. And take the bow with you. He'd have wanted to see the snow.",
         done="Aye, I thought as much. I heard them crying on Sunday, and I couldn't make myself go up.\n\nI'd known her for twenty-six years. She stole my lunch every spring.\n\nThe ninth, you said. I've had letters about eight. There's the thunder lizard from the Barrens, and the great bear of Ashenvale, and a hydra. If he's working south, then there's only one animal left that he'd want. She's a panther, and the trolls in Stranglethorn call her the Green Queen."),
    dict(id="clw_hunter_4", title="The Green Queen", zone=CS, frm="clw_dorrin", to="clw_zulkari",
         asks="There's a tracker down there called Zul'kari. She's looked after that panther since the both of them were small. Get to her before he does. Take this letter, so that she knows you're a friend. She's not fond of strangers with bows.\n\nAnd listen, hunter. If you get him in your sights, then don't you be thinking about the skins. You think about that old cat stealing my lunch.",
         do=[look(CS, "Follow the panther's trail from the Snapjaw Marsh to the Mosh'Ogg Shelf, in Central Stranglethorn", [
             (56, 150, 6, "She came through here at a run, and she wasn't being careful about it. There are boots behind her, about a dozen pairs, and one that's twice the size of the others."),
             (155, 40, 7, "There's been a fight here. Four of the boots stopped for good. The big ones went on. Under a fallen tree there's a hole with blood around it, and two very small green eyes looking out at you.")])],
         yes="You're going south, then. You'll be wanting a thinner coat.",
         done="It's all right. You can put the bow down, I know who you are.\n\nYou came a day too late, and so did I. She turned around and she fought all of them, so that he wouldn't look under that tree.\n\nThat's her daughter. She'll live, and I'm going to see to it.\n\nI put an arrow in one of his men, and he lived long enough to talk. Oskul has a skinning ground in the Tanaris desert, in the Bonefields. He's sewing them all together, hunter. He says that he's going to put the last breath of a ghost wolf in it, and then it'll get up."),
    dict(id="clw_hunter_5", title="The Hidemaster", zone=NT, frm="clw_zulkari", to="clw_eleri",
         asks="So it's Tanaris. I'd come with you, but this one has to be fed every two hours, and she bites.\n\nHe'll have his flayers with him, and he'll have his dogs. He's very strong, and he's not a coward. I'll give him that. Take your pack with you. He did all of this by himself, and I think that's how he got to be what he is.\n\nWhen it's finished, go back to the shepherd. She ought to hear it from you.",
         do=[fight("clw_skinning_ground", "Defeat Oskul the Hidemaster at the Bonefields, in Northern Tanaris")],
         yes="Aim for the hands. They're the only part of him that was ever any good.",
         done="He's dead, then. I'm not going to be sorry about that.\n\nWhat's the matter? What is it?\n\nIt wasn't there. The table was empty, and the ropes were broken from the inside. Oh, Lord, it got up."),
    dict(id="clw_hunter_6", title="Wood That Won't Bow", zone="Dire Maul: The Warpwood Quarter", frm="clw_eleri", to="clw_eleri",
         asks="I think that Fenrath knew what was going to happen, and he had that bow made out of himself, so that there'd be something left that could stop it. But it's cracked, and it hasn't got a voice.\n\nThe tauren say that a rib like that can only be mended with wood that's never given in to anybody. There's a tree in Dire Maul. A satyr called Alzzin has been trying to break it for a thousand years, and every morning it's standing up straight again. He tries hardest when the whole quarter's stirred up. That's when it'll be putting out new wood.",
         do=[boss_down("Alzzin the Wildshaper", "Dire Maul: The Warpwood Quarter", "dire_maul:_the_warpwood_quarter", heroic=True), fetch("clwq_unbowed_wood")],
         yes="Ask the tree first. I always asked the hazel.",
         done="Look, it's taking. It's growing into the crack all on its own.\n\nI saw Fly last night. She came up on the ridge, and she looked at me, and I whistled for her, and she wanted to come. She shook all over with wanting to. Then she looked back over her shoulder, and she went.\n\nIt's out there. It's found the herd, and she's the only thing that's standing in front of it."),
    dict(id="clw_hunter_7", title="The Huntress's String", zone="The Fallen Bluff", frm="clw_eleri", to="clw_eleri",
         asks="It needs a string. I've tried gut and I've tried wire, and it won't have either.\n\nThere was a huntress in Thunder Bluff called Nahari. They say that she'd walk for three days so as not to waste an arrow, and that she thanked every animal that she ever took. She died, and now there's something wearing her that doesn't thank anybody. But it's still her bow, and it's still her string. Go up the Bluff and let her rest, and ask her for it.",
         do=[boss_down("Nahari, the Huntress Who Rises", "The Fallen Bluff"), fetch("clwq_nahari_string")],
         yes="Say thank you to her, from me.",
         done="Go on, draw it back.\n\nDid you hear that? That was him. That was him, that's just how he sounded, coming down off the hill in the snow.\n\nAnd there, that's Fly. That's her barking. I had her for seven years, and I heard her bark twice. You've got to go now. You've got to go right now."),
    dict(id="clw_hunter_8", title="Gorrathul", zone=WM, frm="clw_eleri", to="clw_eleri",
         asks="It's at Kodo Rock. The tauren have seen it, and they've got a name for it already. They're calling it Gorrathul, the Thousand-Hide. It's the bull kodo, and the frostsaber, and the great bear, and that poor panther, and it's got a wolf's breath in the middle of it that it stole.\n\nIt starts slowly, and then it doesn't stop. When it charges, it goes through everybody. So don't let it reach you. Slow it, trap it, stun it, do whatever you can to make it lose ground, all of you, and shoot it while it's coming. When the seams go, bits of it will come loose and fight on their own.\n\nThat's all a sheepdog does, you know. She makes something that's bigger than she is go where she'd like it to. She's been doing it by herself for a month. Go and help her.",
         do=[fight("clw_gorrathul", "Defeat Gorrathul, the Thousand-Hide at Kodo Rock, in Western Mulgore")],
         yes="Take the whistle. When it's over, and only then, it's one long note, and it goes down at the end.",
         done="She's under the cart. She came in ten minutes ahead of you, and she put her chin on my boot, and she went to sleep.\n\nI said it to her. \"That'll do, Fly.\" She let out this great long breath, as if she'd been holding on to it for four years.\n\nHe was with her, wasn't he? At the end. I saw him go over the rise, and there were others running with him. There was a big white cat, and there was a black one. He said that he was the last of his pack. I don't think that he is now.\n\nIt's your bow. That's what he left it for. He'll answer to any of the three calls. Call him for the pack, or for the long shot, or for the hunt, and he'll know what you mean.\n\nAnd write to Dorrin. Somebody's been stealing his lunch again."),
]

DROPS = {
    "Alzzin the Wildshaper": ("clwq_unbowed_wood", "Unbowed Heartwood", "You can bend it to the ground, and it stands straight up again.", 1.0, "cb_living_seed"),
    "Nahari, the Huntress Who Rises": ("clwq_nahari_string", "Nahari's Bowstring", "It's been waxed every day for years by somebody who cared about it.", 1.0, "qi_gold_thread"),
}
CREATURES = {
    "Oskul the Hidemaster": ("humanoid_warrior", 60, 2.2, "na_stitched_brute", "boss", "physical", ["Skinning Blade", "Opens You From Hip to Shoulder", "Blood Up to the Elbows"], "One Clean Cut"),
    "Gorrathul, the Thousand-Hide": ("beast_large", 61, 2.4, "fb_hungering_pack", "boss", "physical", ["Too Many Jaws", "Seams Coming Loose", "Every Beast at Once"], "Rush of the Thousand-Hide"),
    "Hidemaster's Flayer": ("humanoid_warrior", 60, 1.0, "syndicate_rogue_2", "warrior", "physical", ["Flaying Hook", "Rubs Salt Into It", "Hide-Wrapped"], None),
    "Hidemaster's Cur": ("beast_basic", 60, 1.0, "az_timber_wolf", "beast", "physical", ["Curs Go for the Throat", "Hangs On and Shakes", "Ragged Bite"], None),
    "Torn Frostsaber": ("beast_basic", 60, 1.2, "saber_cat", "beast", "frost", ["Winter Claw", "Pounce From the Rock", "Icy Rake"], None),
    "Torn Jungle Queen": ("beast_basic", 60, 1.2, "panther_2", "beast", "nature", ["Green-Eyed Leap", "Paw Like a Rake", "Jungle Venom"], None),
}
#: (health, damage) of its own, on top of the fight's (tools/sim_trials.py)
TUNE = {"Oskul the Hidemaster": (1.7, 2.2), "Gorrathul, the Thousand-Hide": (2.1, 3.2)}
FIGHTS = [
    dict(id="clw_skinning_ground", zone=NT, at=(100, 88), radius=5, level=60, where="the Bonefields", tune={"health": 2.4, "damage": 7.4},
         waves=[["Hidemaster's Flayer", "Hidemaster's Cur", "Hidemaster's Flayer"], ["Hidemaster's Cur", "Hidemaster's Cur", "Hidemaster's Flayer", "Hidemaster's Flayer"], ["Oskul the Hidemaster", "Hidemaster's Cur"]],
         intro="There are hides hanging from the giant ribs, dozens of them, moving a little in the wind. A man with a hooked knife sees you, and he whistles for the dogs.",
         between=["\"Leave them standing,\" somebody calls from the big tent. \"I'd like to see how they move.\"", "He's enormous, and he's sewn into the skins of things that were bigger. He looks at your bow. \"So that's where the rib went,\" says Oskul."],
         won="Oskul sits down against one of the great ribs. \"You won't catch it,\" he says. \"It's the best work that I ever did.\" The long table behind him's empty, and the ropes are broken."),
    dict(id="clw_gorrathul", zone=WM, at=(160, 140), radius=5, level=60, trial="hunt", waves=[["Gorrathul, the Thousand-Hide"]], where="Kodo Rock", tune={"health": 3, "damage": 6},
         torn=["Torn Frostsaber", "Torn Jungle Queen"],
         intro="There's a black dog in front of the herd, flat to the grass, and she isn't moving an inch. Gorrathul's a long way behind her. You put an arrow into it, and every one of its heads comes around to you.",
         won="The seams go, all of them together, and there's nothing inside but wind. It smells of snow. A wolf that you can see the stars through shakes himself, and he runs, and a cat and a panther and a great bull kodo go after him over the rise. A small black dog watches them until they're out of sight, and then she turns around and goes home.",
         trial_words={"title": "Gorrathul is this many lengths off", "here": "On you", "bite": "It doesn't slow down. Gorrathul goes straight through all of you, and it's a while before it can turn around!",
                      "held": "Gorrathul stumbles, and it loses {n}!", "torn": ["A white hide tears loose from its back and lands on its feet!", "Something black pulls itself out through the stitches, and it's looking at you!"],
                      "lines": ["Behind you, the dog's got the whole herd on its feet.", "The bow's howling now, and something inside of Gorrathul howls back."]}),
]
