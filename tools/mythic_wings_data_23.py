"""The Long Evening's mythic wing: who's in it, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/mythic_wings_data.py, which says how the rows read. The
map's tools/handbuilt_mythic_wings_23.py and the bosses' scripts are combat/encounters/mythic_wings_23.py."""
from tools import handbuilt_mythic_wings_23 as W
from tools.build_underforge_loot import pct

B, EC, BL = "elemental_bruiser", "elemental_caster", "beast_large"
(SHELVES,) = W.FLOORS
BOSSES = {
    "The Week Nobody Went Out": (EC, "ar_wing_week", None, "nature", ("Drizzle", "Drip in the Hall", "Wet Socks", "Seven Gray Mornings", "Cards Again", "Rattles the Shutters", "Sheets of It"), True, 2.8),
    "The Two Hundred and Six": (B, "ar_wing_all", None, "fire", ("Two Hundred and Six Good Nights", "Somebody's Birthday", "Somebody's Last", "Red Over Gold Over Green", "First Star", "Dinner's Ready", "Everybody Look"), True, 3.2),
}
TRASH_ROWS = {
    W.JAR: (EC, "ar_loose", (SHELVES,), "Spills Over You", "fire", "Didn't Want to Go Home", "debuff"),
    W.LOT: (EC, "ar_rare_dust", (SHELVES,), "No Bids", "arcane", "Wasn't Pretty Enough", "debuff"),
    W.PROWL: (BL, "ar_wing_keeper", (SHELVES,), "Knocks You Off the Ladder", "shadow", "Claws in the Dark Aisle", "bleed"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Week Nobody Went Out": [("Umbrella Handle", "main_hand", P, "mace_1h", "high_healer"), ("Galoshes of the Seventh Day", "feet", A, "mail", "hunter"), ("Rain-Gray Shoulders", "shoulder", A, "cloth", "arcane_crit"), ("Wrists That Held the Shutters", "wrist", A, "plate", "bulwark")],
    "The Two Hundred and Six": [("Edge Where the Red Meets the Gold", "two_hand", P, "sword_2h", "strength_crit"), ("Two Hundred and Six Colors", "back", A, None, "high_healer"), ("Hat Tipped to the Sun", "head", A, "leather", "rogue_crit"), ("Girdle of the Whole Collection", "waist", A, "plate", "strength_crit")],
}
TRINKETS = {
    "The Two Hundred and Six": ("Jar With Yours In", "c_haste", "You don't remember which evening it was. You take the lid off, and you do.",
        pct("on_damaging_spell", 12, 5, "my23_yours", "One of the Good Ones", 4, {"spell_power": 118, "haste": 47}, "Your damaging spells have a 12% chance to grant 118 Spell Power and 4% more haste for 4 turns. Can't happen again for 5 turns.")),
}
LORE = {SHELVES: "She only put the good ones in the long room. There were others that came up with them, gray ones, and brown ones, and one with a dog being sick in it. She'd paid for the digging, so she wouldn't throw them out. She had them put down here, and she locked the door. They'd been somebody's too. Now the seals have gone, and none of them ever got to finish."}
BOSS_LORE = {
    "The Week Nobody Went Out": "It rained on the Monday. By the Thursday they'd played every game in the cupboard, and somebody'd thrown the board at somebody else. There were nine of them in the one house, and they've told the story every winter since, and they cry with laughing. She'd had it valued. It came to nothing.",
    "The Two Hundred and Six": "You're only meant to have the one. It comes, and it's lovely, and it goes, and you have your dinner. Nobody was ever meant to stand in front of two hundred and six. They've all run together, and they've stood up, and every one of them's trying to be looked at before it's too late.",
}
