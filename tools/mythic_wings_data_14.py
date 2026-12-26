"""The Old Light's mythic wing: who's in it, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/mythic_wings_data.py, which says how the rows read. The map's
tools/handbuilt_mythic_wings_14.py and the bosses' scripts are combat/encounters/mythic_wings_14.py."""
from tools import handbuilt_mythic_wings_14 as W
from tools.build_underforge_loot import pct

B, BF, UW, UC = "elemental_bruiser", "beast_fast", "undead_warrior", "undead_caster"
(SLOW,) = W.FLOORS
BOSSES = {
    "The Runner, Nearly There": (UW, "pl_darrowshire_ghost", None, "physical", ("Shoulder, at a Run", "Doesn't Slow Down", "Blows the Shell", "Knotted Cord", "Goes Straight Through You", "Round the Lake by Nightfall", "She's Only Got the Two Hills Left"), True, 2.8),
    "What the Salt Has Kept": (B, "ol_salt_keeper", None, "physical", ("Long Clear Arm", "Lays It Flat on You", "Another Beam Comes Down", "Grows an Inch", "Puts You With the Others", "Rings Like a Glass", "It Hasn't Lost One of Them"), True, 3.2),
}
TRASH_ROWS = {
    W.KA: (UW, "az_ghost_guard", (SLOW,), "Walking Stick", "physical", "Asks You the Way", "stun"),
    W.KB: (B, "cs_shard_elemental_dim", (SLOW,), "Clean Edge", "physical", "Grows Into the Cut", "bleed"),
    W.KC: (BF, "sk_golden_stag", (SLOW,), "Antlers of Glass", "physical", "Bolts, Finally", "debuff"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Runner, Nearly There": [("Sandals of the Royal Road", "feet", A, "leather", "rogue_crit"), ("Conch Shell for the Next Post", "off_hand", P, "tome", "high_healer"), ("Runner's Feathered Band", "head", A, "mail", "hunter"), ("Sling-Stone Wraps", "wrist", A, "leather", "agility")],
    "What the Salt Has Kept": [("Beam Off the Slow Room", "main_hand", P, "staff", "frost"), ("Gauntlets Grown to Fit", "hands", A, "plate", "bulwark"), ("Clear-Salt Legguards", "legs", A, "mail", "mail_caster"), ("Mantle of Four Hundred Years", "shoulder", A, "cloth", "arcane_crit")],
}
TRINKETS = {
    "What the Salt Has Kept": ("Message in Knots", "a_crit", "It's a string with forty more strings tied to it. Nobody's left who can read it. She said it out loud to you, though, before she went on.",
        pct("on_crit", 16, 4, "my14_knots", "Two Hills to Go", 3, {"attack_power": 268}, "Your critical strikes have a 16% chance to grant 268 Attack Power for 3 turns. Can't happen again for 4 turns.")),
}
LORE = {SLOW: "People have been crossing the salt for as long as there's been any. Most of them got to the other side. It closes over by the morning, and it doesn't make any noise about it. Eusebio's grandfather used to say that nobody's ever been lost on it. He said that it only depends on who you ask."}
BOSS_LORE = {
    "The Runner, Nearly There": "There was a road from one end of the mountains to the other, and there was a runner's hut every few miles of it, and a message could go a hundred and fifty miles in a day. She'd got the last leg. She knew that the short way was over the salt. She's got it by heart, and she's had it by heart for five hundred years, and she'd like you to get out of the way.",
    "What the Salt Has Kept": "It started as one crystal, no longer than a finger. It's hot down here, and it's wet, and nobody's ever hurried it. When something fell through, it would grow around it, very carefully, so as not to break anything. It's got a runner, and a priest on a mule, and a man with a truck full of oranges. It's kept them all exactly as they were. It thinks that you've come to be put away.",
}
