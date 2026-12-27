"""The Crown's mythic wing: who's in it, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/mythic_wings_data.py, which says how the rows read. The
map's tools/handbuilt_mythic_wings_18.py and the bosses' scripts are combat/encounters/mythic_wings_18.py."""
from tools import handbuilt_mythic_wings_18 as W
from tools.build_underforge_loot import pct

B, UW, HM = "elemental_bruiser", "undead_warrior", "humanoid_warrior"
(NEXT,) = W.FLOORS
BOSSES = {
    "The Gardener's Shadow": (UW, "ud_shadow", None, "shadow", ("Long Rake", "Deadheads You", "Pinches Out the Tips", "Thins the Row", "Eighty Years of It", "Mulch", "You're in the Wrong Bed"), True, 2.8),
    "The Seed, Which Has Its Own Ideas": (B, "ud_boss_seed", None, "nature", ("Puts Out a Shoot", "Puts Out Another One", "Whichever Way It Likes", "Takes Root in You", "Has a Look Round", "Tall Already", "Doesn't Want Your Advice"), True, 3.2),
}
TRASH_ROWS = {
    W.CB: (B, "ud_cabbage", (NEXT,), "Rolls Into You", "nature", "Leaf Over the Eyes", "debuff"),
    W.SC: (HM, "scarecrow_golem", (NEXT,), "Pitchfork", "physical", "Straw Down Your Neck", "bleed"),
    W.WB: (B, "ud_strangler", (NEXT,), "Runner", "nature", "Got Here First", "stun"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Gardener's Shadow": [("Gardening Gloves, Eighty Years Old", "hands", A, "leather", "rogue_crit"), ("Kneeler", "legs", A, "plate", "bulwark"), ("Hat With a Hole for the Sun", "head", A, "cloth", "high_healer"), ("Twine Belt", "waist", A, "mail", "hunter")],
    "The Seed, Which Has Its Own Ideas": [("Very First Leaf", "off_hand", P, "shield", "bulwark"), ("Seed-Coat", "chest", A, "leather", "rogue_crit"), ("Staff That's Still Deciding", "main_hand", P, "staff", "arcane_crit"), ("Mantle of New Bark", "shoulder", A, "mail", "mail_caster")],
}
TRINKETS = {
    "The Seed, Which Has Its Own Ideas": ("Acorn, Point Up", "t_health", "You've put it in your pocket the other way round four times, and it's always turned over.",
        pct("on_damage_taken", 12, 5, "my18_acorn", "Stands Up Straight", 4, {"armor_pct": 14}, "When you're struck you have a 12% chance to stand up straight: 14% more armor for 4 turns. Can't happen again for 5 turns.")),
}
LORE = {NEXT: "If a tree grows down, and there's another one next to it, then they meet at the bottom. There are four of them here with their heads together. Somebody's been coming down to keep it tidy. She'd always say that she was only going to the shops."}
BOSS_LORE = {
    "The Gardener's Shadow": "She's eighty-six, and she can't manage the stairs any more. It turns out that her shadow can. It's been going down there by itself every morning since her knee went, and it does the rows, and it's back before she's put the kettle on. It doesn't know that the rest of her's stopped. It isn't going to be told by you.",
    "The Seed, Which Has Its Own Ideas": "There are always two in the shell. The one goes up, and everybody claps. The other one stays behind, and it's had eighty years of listening to people talk about which way it ought to grow, and it's thought about it very carefully, and it's going to do all of them.",
}
