"""The Warmworks' mythic wing: who's in it, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/mythic_wings_data.py, which says how the rows read. The
map's tools/handbuilt_mythic_wings_22.py and the bosses' scripts are combat/encounters/mythic_wings_22.py."""
from tools import handbuilt_mythic_wings_22 as W
from tools.build_underforge_loot import pct

B, EC, BL = "elemental_bruiser", "elemental_caster", "beast_large"
(HOLD,) = W.FLOORS
BOSSES = {
    "The Flake That Didn't Land": (EC, "ey_wing_flake", None, "fire", ("Six Sharp Corners", "Turns in the Light", "Hangs There", "Drifts Across", "No Two Alike", "Lands on Your Eyelash", "Goes Straight Through"), True, 2.8),
    "The Quiet Before the Knock": (B, "ey_wing_quiet", None, "frost", ("Leans In", "Holds Its Breath", "Nobody Moves", "Cold All the Way Down", "One Long Look North", "Presses on Your Ears", "Waits for You to Speak"), True, 3.2),
}
TRASH_ROWS = {
    W.GU: (EC, "ey_wing_still", (HOLD,), "Let Go All at Once", "nature", "Takes Yours", "debuff"),
    W.NU: (EC, "ey_melt", (HOLD,), "Out Loud", "arcane", "You've Lost Your Place", "debuff"),
    W.WH: (BL, "ey_white_wolf", (HOLD,), "Cold Teeth", "frost", "Gets Under Your Coat", "bleed"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Flake That Didn't Land": [("One of Its Six Points", "main_hand", P, "dagger", "rogue_crit"), ("Collar of Standing Snow", "neck", A, None, "high_healer"), ("Leggings, Only Just Settled", "legs", A, "cloth", "arcane_crit"), ("Bracers of the Unfallen", "wrist", A, "plate", "strength_crit")],
    "The Quiet Before the Knock": [("Gap Between Two Numbers", "main_hand", P, "staff", "high_healer"), ("Nobody Said a Word", "head", A, "mail", "hunter"), ("Wall of Held Breath", "off_hand", P, "shield", "bulwark"), ("Gauntlets of the Four Hundredth", "hands", A, "plate", "strength_crit")],
}
TRINKETS = {
    "The Quiet Before the Knock": ("The Next One You Say", "s_haste", "It's a small red bead on a string. There's a great many of them on the string, and you've only got the one.",
        pct("on_weapon_swing", 12, 5, "my22_count", "Count With Me", 4, {"attack_power": 156, "haste": 47}, "Your attacks have a 12% chance to grant 156 Attack Power and 4% more haste for 4 turns. Can't happen again for 5 turns.")),
}
LORE = {HOLD: "They've all stood in a doorway and waited one out. Nobody's ever gone up and had a look at it from above. It isn't as if nothing's happening. It's more as if everything's just about to. You're standing in between one beat and the one that comes after, and there's a good deal more room in there than you'd have thought."}
BOSS_LORE = {
    "The Flake That Didn't Land": "It was the last one down when it stopped, and it was a yard off the ground. It's had a good long look at where it was going, and it's changed its mind. All the rest of them have been lying out there for forty years, being walked on. It's decided that it would sooner be the only one.",
    "The Quiet Before the Knock": "It's only what's there when the snow isn't. It's always been between one fall and the next, and you've never had the time to notice it. It's having a bit longer every week. It's very big, and it's very calm, and it doesn't see any reason why the next one should come at all.",
}
