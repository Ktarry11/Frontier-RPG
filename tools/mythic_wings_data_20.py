"""The Long Bone's mythic wing: who's in it, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/mythic_wings_data.py, which says how the rows read. The
map's tools/handbuilt_mythic_wings_20.py and the bosses' scripts are combat/encounters/mythic_wings_20.py."""
from tools import handbuilt_mythic_wings_20 as W
from tools.build_underforge_loot import pct

B, EC, BF = "elemental_bruiser", "elemental_caster", "beast_fast"
(DREAM,) = W.FLOORS
BOSSES = {
    "The Hand That's Still Holding On": (B, "bn_wing_hand", None, "physical", ("Thumb, Back and Forth", "Closes Round Your Wrist", "Swings Your Arm", "Pulls You Along", "Doesn't Want to Go In Yet", "Squeezes Twice", "Hasn't Let Go"), True, 2.8),
    "What He's Dreaming About": (EC, "bn_wing_dream", None, "holy", ("Walks On Ahead", "Looks Back", "The Light Behind Her", "Calls Him by His Name", "Up to the Knees", "The Tide", "Go On, Then"), True, 3.2),
}
TRASH_ROWS = {
    W.WG: (EC, "cv_boss_last_wave", (DREAM,), "Comes In", "frost", "Goes Out With Your Feet", "debuff"),
    W.TI: (B, "bn_rare_splinter", (DREAM,), "Left Foot", "physical", "Right Foot", "stun"),
    W.GO: (BF, "cs_stormcrest_gull", (DREAM,), "Dives", "physical", "Same Gull, Every Time", "bleed"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Hand That's Still Holding On": [("Glove for the Other Hand", "hands", A, "plate", "strength_crit"), ("Cuff, Tugged", "wrist", A, "cloth", "high_healer"), ("Finger-Laced Grips", "main_hand", P, "fist_weapon", "rogue_crit"), ("Arm's-Length Girdle", "waist", A, "mail", "mail_caster")],
    "What He's Dreaming About": [("Staff of the Last Warm Evening", "main_hand", P, "staff", "high_healer"), ("Sandals, Carried", "feet", A, "leather", "rogue_crit"), ("Shell She Picked Up", "off_hand", P, "shield", "bulwark"), ("Shawl the Color of the Sky", "shoulder", A, "cloth", "arcane_crit")],
}
TRINKETS = {
    "What He's Dreaming About": ("Smooth Flat Stone", "c_big", "It's a very good one. You'd get six or seven out of that. He never threw it.",
        pct("on_damage_cast", 14, 5, "my20_stone", "One More Skip", 4, {"spell_power": 126}, "Your damaging spells have a 14% chance to skip one more time: 126 Spell Power for 4 turns. Can't happen again for 5 turns.")),
}
LORE = {DREAM: "Everybody in Brow's got a theory about what he dreams. It's food, or it's his mother, or it's falling. It's an evening. Nothing happened in it. They'd walked a long way, and it was still light, and neither of them had wanted to be the one to say that it was time to go home."}
BOSS_LORE = {
    "The Hand That's Still Holding On": "It isn't his. It's a hand, all the same, and it's about the right size. It's what a hand's like when it's been remembered for three thousand years, by somebody who only ever thought about the one side of it. It's got you mixed up with him, and it isn't going to let you go in without him.",
    "What He's Dreaming About": "He's never seen her face, in the dream, or he can't get it back. She's got the sun behind her. The other footsteps go on down to the water, and they go in, and they don't come out. He's never been able to dream the next bit. He's got as far as this ten thousand times, and he always says the same thing, and you can't quite hear it.",
}
