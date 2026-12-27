"""The Well of Embers' mythic wing: who's in it, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/mythic_wings_data.py, which says how the rows read. The
map's tools/handbuilt_mythic_wings_21.py and the bosses' scripts are combat/encounters/mythic_wings_21.py."""
from tools import handbuilt_mythic_wings_21 as W
from tools.build_underforge_loot import pct

B, EC, BL = "elemental_bruiser", "elemental_caster", "beast_large"
(NOON,) = W.FLOORS
BOSSES = {
    "Your Own Two Feet": (B, "un_wing_feet", None, "shadow", ("Left, Same as You", "Right, Same as You", "Knows That Move", "Does It First", "Steps On Your Heel", "Won't Come Unstuck", "Pushes Back"), True, 2.8),
    "The Sun, From Behind": (EC, "un_wing_sun", None, "fire", ("White Heat", "No Shade", "Stands Straight Overhead", "Dries You Out", "Shows You Up", "The Whole Afternoon", "Doesn't Go Down"), True, 3.2),
}
TRASH_ROWS = {
    W.GR: (EC, "elemental_fire_2", (NOON,), "Catches", "fire", "Goes Through You", "bleed"),
    W.HE: (EC, "un_wing_sun", (NOON,), "Shimmer", "fire", "Mouth Like Paper", "debuff"),
    W.MI: (BL, "sk_golden_stag", (NOON,), "Kicks", "physical", "Both Back Hooves", "stun"),
}
A, P = "armor", "weapon"
LOOT = {
    "Your Own Two Feet": [("Boots on the Other Foot", "feet", A, "plate", "strength_crit"), ("Step You Were About to Take", "main_hand", P, "dagger", "rogue_crit"), ("Slippers, Sole Side Up", "feet", A, "cloth", "high_healer"), ("Matching Belt", "waist", A, "mail", "hunter")],
    "The Sun, From Behind": [("Longest Hour of the Day", "main_hand", P, "sword_2h", "strength_crit"), ("Broad-Brimmed Hat", "head", A, "cloth", "arcane_crit"), ("Shield You Can See Through", "off_hand", P, "shield", "bulwark"), ("Vest of Dry Gold Grass", "chest", A, "leather", "rogue_crit")],
}
TRINKETS = {
    "The Sun, From Behind": ("Small Patch of Shade", "t_dodge", "You keep it folded up in your pocket. It's the only one in there.",
        pct("on_damage_taken", 12, 5, "my21_shade", "Out of the Sun", 4, {"armor_pct": 14}, "When you're struck you have a 12% chance to step into the shade: 14% more armor for 4 turns. Can't happen again for 5 turns.")),
}
LORE = {NOON: "It's what the sun looks like from the back. They can all see it from the Other Crossroads, if they know where to stand. It's a small bright crack, a very long way down, and nobody goes. The light comes through people here, and it goes on through the floor, and it's the only place in either of the worlds where you're by yourself."}
BOSS_LORE = {
    "Your Own Two Feet": "It's been with you since you were born. It's gone up every stair that you've gone up, and it's never been thanked, and it's never had a look at your face. You've come out here where the light's behind you, and it's stood up. It isn't angry. It only wants to know what it's like to go first.",
    "The Sun, From Behind": "It isn't the same one. It's the one that's holding it up. It's stood with its arms over its head since there was a morning, and it's never put it down, and everything that's ever grown has got it to thank. It doesn't let anybody look at it from this side.",
}
