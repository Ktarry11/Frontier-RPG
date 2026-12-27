"""The Round Road's mythic wing: who's in it, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/mythic_wings_data.py, which says how the rows read. The
map's tools/handbuilt_mythic_wings_15.py and the bosses' scripts are combat/encounters/mythic_wings_15.py."""
from tools import handbuilt_mythic_wings_15 as W
from tools.build_underforge_loot import pct

B, BF, UW = "elemental_bruiser", "beast_fast", "undead_warrior"
(OTHER,) = W.FLOORS
BOSSES = {
    "The Man Who Turned Round": (UW, "rr_turned_round", None, "physical", ("Takes You by the Collar", "Looks Under Your Hat", "Twenty Times Round", "Staff Across the Shins", "Asks You One More Time", "His Breath in the Cold", "It Has to Be You"), True, 2.8),
    "The Road, Coming the Other Way": (B, "rr_the_road", None, "physical", ("Every Foot at Once", "Seven Hundred Miles of It", "Puts Its Heel Down", "Uphill", "Straw and Mud", "Doesn't Stop for the Night", "Walks On You for a Change"), True, 3.2),
}
TRASH_ROWS = {
    W.WG: (UW, "rr_heading_home", (OTHER,), "Bare Staff", "physical", "Hasn't Got Far to Go", "debuff"),
    W.LB: (B, "rr_night_lantern", (OTHER,), "Granite Elbow", "physical", "Leans Down to See Who You Are", "stun"),
    W.CN: (BF, "rr_night_crow", (OTHER,), "Hooked Beak", "physical", "Goes for the Eyes First", "bleed"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Man Who Turned Round": [("Hat He Never Took Off", "head", A, "mail", "hunter"), ("Straps for the Wrong Direction", "wrist", A, "leather", "rogue_crit"), ("Twentieth Pair of Sandals", "feet", A, "cloth", "high_healer"), ("Collar He Took You By", "shoulder", A, "plate", "bulwark")],
    "The Road, Coming the Other Way": [("Waymarker, Pulled Up", "main_hand", P, "staff", "frost"), ("Greaves of Seven Hundred Miles", "legs", A, "plate", "bulwark"), ("Lantern-Lit Vestment", "chest", A, "cloth", "arcane_crit"), ("Mud-Cord Belt", "waist", A, "mail", "mail_caster")],
}
TRINKETS = {
    "The Road, Coming the Other Way": ("Stamp Book, Filled In Backwards", "a_crit", "There are eighty-eight pages, and a red stamp on every one, and they go from the last to the first. There's one more page at the front of it. It's been stamped too.",
        pct("on_crit", 16, 4, "my15_book", "Halfway Home", 3, {"attack_power": 276}, "Your critical strikes have a 16% chance to grant 276 Attack Power for 3 turns. Can't happen again for 4 turns.")),
}
LORE = {OTHER: "You can walk the road backwards. Nearly nobody does, because all the signs are on the wrong side and it's uphill the whole way. They say that the first one who ever walked it's still out there, going round, and that he's always a little way ahead of you. So if you want to meet him, then you've got to turn round."}
BOSS_LORE = {
    "The Man Who Turned Round": "He was rich once, and he sent a beggar away from his door, and he found out afterwards who the beggar was. He's been trying to say sorry ever since. He went round the road twenty times after him and he never caught him up. So he turned round. He's stopped every single person that he's met, and he's looked under their hat, and it's never been them. He's quite sure about you.",
    "The Road, Coming the Other Way": "People have been walking on it for twelve hundred years. Every one of them wore out a pair of sandals or two, and left them by the side, and the road's got them all. It's never minded. It did always wonder where everybody was going. It's got enough feet now to go and see, and you're standing in the way.",
}
