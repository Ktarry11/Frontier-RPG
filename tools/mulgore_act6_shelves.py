"""
What Act 6's choices put on sale (docs/mulgore_act6_plan.md, the two choices). Read by tools/build_mulgore_people.py
(the stalls' stock and barter prices) and tools/build_mulgore_act6_quests.py (which writes the uniques both barter
stalls sell into data/items/mulgore_rewards.json).

Kyle, 6 Dec 2026: "we need to be logical unless we build new systems". Every payoff here is a system the game has:
  * a BARTER SHELF (Squeak's cheese shelf, ui/screens/vendor_screen): Gazzik's if you spared him, Ines's if you didn't.
    Same stall, same currency (Eclipse Scrap, which every creature in Western Mulgore drops), different stock. Gazzik
    charges more scrap, which is the only markup a barter shelf can carry (price_mult is gold only).
  * a gold vendor: the Conclave's quartermaster in Eclipsed Taurajo (the hand-over path) or the Liquidators' seal crew
    in Bloodhoof (the bury path), each selling enchanting recipes nobody else sells, the seal crew wards as well.
Players are loot whores (Kyle, 5 Dec 2026): each side of each choice sells as much as the other.
"""

#: unique id -> (name, slot, kind, armour or weapon type, identity, flavour). Item level 68, rare (both stalls).
GAZZIK_UNIQUES = {
    "mw_gz_foremans_cleaver": ("Foreman's Cleaver", "main_hand", "weapon", "axe_1h", "strength_crit",
                               "Gazzik says it's for opening crates. It's very clean."),
    "mw_gz_sappers_bandolier": ("Sapper's Bandolier", "waist", "armor", "leather", "agility",
                                "Every loop filled, and none of them with anything you'd want to drop."),
    "mw_gz_barricade_plate": ("Barricade Plate", "chest", "armor", "plate", "tank_any",
                              "Cut from the mine's own barricade. It held for three years."),
    "mw_gz_ledger_keepers_cuffs": ("Ledger-Keeper's Cuffs", "wrist", "armor", "cloth", "arcane",
                                   "Ink-stained at the seams. Gazzik won't say whose ink."),
    "mw_gz_overseers_goggles": ("Overseer's Goggles", "head", "armor", "mail", "hunter_precise",
                                "One lens cracked. He says he sees better that way."),
    "mw_gz_paymasters_mantle": ("Paymaster's Mantle", "shoulder", "armor", "cloth", "spirit_caster",
                                "The clasp is the payroll seal, the same one at the bottom of every ledger page."),
}
INES_UNIQUES = {
    "mw_in_welders_maul": ("Welder's Maul", "main_hand", "weapon", "mace_2h", "strength",
                           "Ines made it out of a drill bit and a grudge."),
    "mw_in_gallery_wraps": ("Gallery Wraps", "hands", "armor", "leather", "bear",
                            "Stitched in the dark at the far end of the mine, by people counting bunks."),
    "mw_in_rivet_hauberk": ("Rivet Hauberk", "chest", "armor", "mail", "healer",
                            "Every rivet set by hand. She checked each one twice."),
    "mw_in_lamp_lit_cowl": ("Lamp-Lit Cowl", "head", "armor", "cloth", "storm",
                            "A miner's lamp worked into the brow, still faintly warm."),
    "mw_in_drift_greaves": ("Drift Greaves", "legs", "armor", "plate", "strength_crit",
                            "Made for walking the side drift without making a sound."),
    "mw_in_fourteen_stitch_cloak": ("Fourteen-Stitch Cloak", "back", "armor", "cloth", "sturdy_caster",
                                    "Fourteen stitches in the hem, one for each of them who walked out."),
}

#: what each stall sells (vendors.json "sells"); the barter shelves list their uniques as unique:<id>
SHELVES = {
    "bt_gazzik": [f"unique:{u}" for u in GAZZIK_UNIQUES] + ["bomb_dark_iron", "bomb_arcanite"],
    "bt_ines": [f"unique:{u}" for u in INES_UNIQUES] + ["whetstone", "flux_strong"],
    "bt_seal_crew": ["alch_x16_fire_protection_55", "alch_x16_frost_protection_55", "alch_x16_nature_protection_55",
                     "alch_x16_shadow_protection_55", "alch_x16_arcane_protection_55", "flask_x16_chromatic",
                     # their own formulas (tools/build_act6_enchants.py, Kyle 14 Dec 2026): the rep patterns that
                     # stood here were the quartermasters', and stay theirs
                     "ench_act6_cloak_sealed_seams", "ench_act6_weapon_gravediggers_swing", "ench_act6_2h_gravediggers_heft",
                     "ench_act6_weapon_fence_runners_edge", "ench_act6_2h_long_shift", "ench_act6_gloves_steady_hands"],
    "et_conclave_qm": ["ench_act6_weapon_dawnquill", "ench_act6_boots_sunwalkers_stride", "ench_act6_weapon_eclipse_focus",
                       "ench_act6_2h_eclipse_focus", "ench_act6_weapon_heart_handed_over", "ench_act6_bracer_quill_hand",
                       "ench_act6_boots_long_road_home"],
}

#: Gazzik's prices are his own (a third more); Ines charges what it costs
GAZZIK_PRICE, INES_PRICE = 40, 30
BARTER = {
    "bt_gazzik": {"currency": "eclipse_scrap", "name": "Eclipse Scrap", "default": 4,
                  "prices": {**{f"unique:{u}": GAZZIK_PRICE for u in GAZZIK_UNIQUES},
                             "bomb_dark_iron": 3, "bomb_arcanite": 4}},
    "bt_ines": {"currency": "eclipse_scrap", "name": "Eclipse Scrap", "default": 2,
                "prices": {**{f"unique:{u}": INES_PRICE for u in INES_UNIQUES}, "whetstone": 1, "flux_strong": 1}},
}
