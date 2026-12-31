"""Evensong's mythic wing: who's in it, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/mythic_wings_data.py, which says how the rows read. The
map's tools/handbuilt_mythic_wings_19.py and the bosses' scripts are combat/encounters/mythic_wings_19.py."""
from tools import handbuilt_mythic_wings_19 as W
from tools.build_underforge_loot import pct

B, HM = "elemental_bruiser", "humanoid_warrior"
(STAIR,) = W.FLOORS
BOSSES = {
    "The Very Bottom Step": (B, "dn_stone_boss", None, "physical", ("Doorstep", "Boot-Scraper", "Two Hundred Years of Feet", "Wipe Them", "Mind the Edge", "Worn in the Middle", "Doesn't Budge"), True, 2.8),
    "The Last Step but One": (B, "dn_stair_boss", None, "holy", ("Kitchen Floor", "Front Path", "Somebody's Good Hearth", "Another One on Top", "Not Quite High Enough", "The Whole Flight", "Nearly There"), True, 3.2),
}
TRASH_ROWS = {
    W.NS: (B, "dn_mason", (STAIR,), "Hod, Swung", "physical", "Lime in Your Eyes", "debuff"),
    W.CR: (HM, "dn_warden", (STAIR,), "Crowbar", "physical", "Sets One Down on Your Foot", "stun"),
    W.HS: (B, "dn_slate_golem", (STAIR,), "Hot Brick", "fire", "Still Got a Coal in It", "bleed"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Very Bottom Step": [("Boot-Scraper Blade", "main_hand", P, "sword_1h", "bulwark"), ("Doormat Mantle", "shoulder", A, "leather", "rogue_crit"), ("Wiped-Clean Boots", "feet", A, "cloth", "high_healer"), ("Letterbox Visor", "head", A, "plate", "strength_crit")],
    "The Last Step but One": [("Village Door Shield", "off_hand", P, "shield", "bulwark"), ("Bishop's Plumb Mace", "main_hand", P, "mace_1h", "high_healer"), ("Hod-Carrier's Harness", "chest", A, "mail", "hunter"), ("Hundred-House Cord", "waist", A, "cloth", "arcane_crit")],
}
TRINKETS = {
    "The Last Step but One": ("Key to Number Fourteen", "c_crit", "There isn't a number fourteen. It still turns, if you hold it up in the air.",
        pct("on_damage_cast", 14, 5, "my19_key", "Somebody's In", 4, {"spell_power": 126}, "Your damaging spells have a 14% chance to find somebody in: 126 Spell Power for 4 turns. Can't happen again for 5 turns.")),
}
LORE = {STAIR: "They'd each brought the best thing that they had. It might be the hearth, or it might be the step that they'd scrubbed every Monday. Nobody'd had to be asked twice. If you go up it slowly, you can tell who was tidy, and who had a dog. It stops in the middle of the air, with a trowel left on it."}
BOSS_LORE = {
    "The Very Bottom Step": "It's off the front of a cottage in Tallow Street. It's been knelt on and scrubbed eleven thousand times, by the one woman. Then the Bishop laid his hand on it, and he said, 'This shall be the first.' It's taken that very much to heart. It's been stepped on all of its life, and it's not going to be stepped on by you.",
    "The Last Step but One": "Every stair's got one. It's the one where you think that you've arrived. It's ninety families' floors all in one piece, and it's come up a hundred and forty feet, and it can see the light, and it knows that there's only the one more to go. It's had a good look at you, and it thinks that you'd do.",
}
