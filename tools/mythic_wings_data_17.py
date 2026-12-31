"""Full Fathom Five's mythic wing: who's in it, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/mythic_wings_data.py, which says how the rows read. The
map's tools/handbuilt_mythic_wings_17.py and the bosses' scripts are combat/encounters/mythic_wings_17.py."""
from tools import handbuilt_mythic_wings_17 as W
from tools.build_underforge_loot import pct

B, C, BL = "elemental_bruiser", "elemental_caster", "beast_large"
(CHANGE,) = W.FLOORS
BOSSES = {
    "The Loose Whirlpool": (B, "pt_boss_whirl", None, "frost", ("Round Once", "Pulls Your Feet Out", "Round Again", "Everything It Ever Took", "Down the Middle", "Spits You Out", "It's Got Going Now"), True, 2.8),
    "Something Rich and Strange": (C, "pt_boss_tide", None, "arcane", ("Knows Your Bones", "Coral Hand", "Changes Its Mind", "Those Were Your Eyes", "Closes Over", "Nothing of You Fades", "Ding, Dong"), True, 3.2),
}
TRASH_ROWS = {
    W.PE: (C, "pt_jelly", (CHANGE,), "Pale Lash", "arcane", "Looks at You", "debuff"),
    W.RI: (B, "pt_crab", (CHANGE,), "Rib Hook", "physical", "Shuts Round You", "stun"),
    W.GL: (C, "pt_polyp", (CHANGE,), "Bright Edge", "nature", "Green, and Then Red", "bleed"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Loose Whirlpool": [("Hood Turned Inside Out", "head", A, "leather", "rogue_crit"), ("Round-and-Round Cord", "waist", A, "cloth", "frost"), ("Spun Cuffs", "wrist", A, "mail", "hunter"), ("Bilge-Black Legplates", "legs", A, "plate", "bulwark")],
    "Something Rich and Strange": [("Death Knell", "main_hand", P, "mace_1h", "high_healer"), ("Coral Spaulders", "shoulder", A, "mail", "mail_caster"), ("Sailcloth Vestment", "chest", A, "cloth", "high_healer"), ("Pearl-Sewn Slippers", "feet", A, "cloth", "arcane_crit")],
}
TRINKETS = {
    "Something Rich and Strange": ("Drowned Man's Pearls", "c_big", "There are two of them, and they're very well matched. You keep them in different pockets, because of how they look at each other.",
        pct("on_damage_cast", 14, 5, "my17_pearls", "Sea-Change", 4, {"spell_power": 128}, "Your damaging spells have a 14% chance to grant 128 Spell Power for 4 turns. Can't happen again for 5 turns.")),
}
LORE = {CHANGE: "There's an old song about a drowned man. It says that nothing of him's gone, it's only been changed. His bones are coral, and his eyes are pearls, and somebody rings a bell for him every hour. The sailors in Dead Reckoning all know it, and they've all got a different tune. This is where it happens. It's still going on."}
BOSS_LORE = {
    "The Loose Whirlpool": "You've walked round the top of it. That part's stone. Down here, at the very bottom end, it never set, and it's been holding all of that up by itself for a thousand years, going round. It had thought that nobody was ever going to come and ask it to stop.",
    "Something Rich and Strange": "It was a crew of two hundred and eleven. They went down in the storm, and the sea was turning, and it turned them as well, and it was in too much of a hurry to keep them apart. It isn't unhappy. It's got two hundred and eleven birthdays. It looks at you, and it thinks that you'd make a lovely green.",
}
