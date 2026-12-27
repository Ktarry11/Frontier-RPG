"""The Vat House's mythic wing: who's in it, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/mythic_wings_data.py, which says how the rows read. The
map's tools/handbuilt_mythic_wings_16.py and the bosses' scripts are combat/encounters/mythic_wings_16.py."""
from tools import handbuilt_mythic_wings_16 as W
from tools.build_underforge_loot import pct

B, C, HM = "elemental_bruiser", "elemental_caster", "humanoid_warrior"
(FULLING,) = W.FLOORS
BOSSES = {
    "The Fuller, Who Gets Everything Clean": (B, "cc_boss_fuller", None, "physical", ("Mallet in Each Hand", "Wrings You", "Over and Over", "Thumb on the Collar", "Holds You Up to the Light", "Lye", "There's a Spot on You"), True, 2.8),
    "Plain Linen": (C, "cc_boss_linen", None, "holy", ("White Sleeve", "Goes Over Your Head", "Forty Yards and Not a Mark", "Tucks You In", "Starch", "Folds in Half, and in Half Again", "There Was Somebody Here"), True, 3.2),
}
TRASH_ROWS = {
    W.FH: (HM, "cc_fuller_hand", (FULLING,), "Paddle", "physical", "Rubs It In", "debuff"),
    W.BR: (B, "cc_flint_back", (FULLING,), "Drop", "physical", "Up, and Then Down", "stun"),
    W.SU: (B, "cc_runoff", (FULLING,), "Slap of Suds", "nature", "In Your Eyes", "dot"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Fuller, Who Gets Everything Clean": [("Fuller's Mallet", "main_hand", P, "mace_1h", "mail_caster"), ("Mitts, Boiled Thin", "hands", A, "cloth", "high_healer"), ("Tenterhook Girdle", "waist", A, "leather", "rogue_crit"), ("Scoured Pauldrons", "shoulder", A, "plate", "bulwark")],
    "Plain Linen": [("Cowl With Nothing on It", "head", A, "cloth", "frost"), ("Selvage Stave", "main_hand", P, "staff", "high_healer"), ("Forty-Yard Legwraps", "legs", A, "leather", "rogue_crit"), ("Pressed Hauberk", "chest", A, "mail", "hunter")],
}
TRINKETS = {
    "Plain Linen": ("One White Corner", "w_crit", "It's the last bit, the bit that she never got to. You could put anything on it.",
        pct("on_heal_cast", 14, 5, "my16_corner", "Anything You Like", 4, {"spell_power": 118}, "Your heals have a 14% chance to grant 118 Spell Power for 4 turns. Can't happen again for 5 turns.")),
}
LORE = {FULLING: "Before you can put a color in, you've got to get everything else out. You soak the cloth, and you beat it for a day, and you stretch it on hooks, and then you lay it on the grass and leave it for a month to look at the sky. There were six people who worked in here, and they used to say that theirs was the real job. Anybody could do red."}
BOSS_LORE = {
    "The Fuller, Who Gets Everything Clean": "It was built to lift two hammers and drop them again. Isaure had it brought in the first winter, so that there'd always be white cloth ready, and nobody ever told it when a thing was clean enough. It's done the walls. It's done the floor. It did the six people who worked here, and they came up lovely.",
    "Plain Linen": "Everybody's frightened of the one on the loom. This is what that one was, before. It's never had anything on it at all, and it's seen what happened to the other one, and it's made up its mind that nothing's ever going to. It isn't angry with you. You've only got such a lot of marks.",
}
