"""
Hand-built Hearthglen, levels 58-60 (docs/plaguelands_design.md: "Town and citadel: fight up through the occupied
streets of Hearthglen, then Mardenholde Keep. Ten or more bosses."). STRUCTURE ONLY, like tools/handbuilt_stratholme.py:
nothing is wired in until Kyle's dungeon tiles land.

Kyle, 16 Nov 2026: "Hearthglen can be 2 layers as well". Two maps: the town, climbing the hill in terraces, and the
keep at the top. The feet token of the T0 set drops here (20% a boss, always from the last). Scarlet kills pay the
Order of the Pale Flame with no cap. The last boss is the Earth-born Grand Crusader, Victor Hale, and he can take a
second form with the boss phases (entities/monster.py) when Kyle decides what it is.

HEARTHGLEN (140x112), 58-59: the town. In at the gate at the bottom of the hill (from North WPL's road), along the
lower street to the kennels and the infirmary, up to the square and the chapel, and across to the barbican.
        the Hearthglen Gate           1 High Protector Tarsen         holds the gate behind a shield wall
        the Kennels                   2 Huntsman Radley               his hounds come first, and keep coming
        the Infirmary                 3 Chirurgeon Maeve Ostrowski    an Earth-born field surgeon; her saws bleed
        the Chapel of the Flame       4 High Clerist Hendrick         burns the floor and heals himself through it
        the Barbican                  5 High Protector Lorik          the keep's gate: a hammer and a stun

MARDENHOLDE KEEP (120x100), 59-60: the citadel. Through the keep gate into the muster yard, the armoury and the
barracks off it, the great hall, and the stair up the tower.
        the Muster Yard               6 Scarlet Commander Marjhan     drills the yard's soldiers on you
        the Armoury                   7 Armsmaster Grell              changes weapons as the fight goes
        the Barracks                  8 Drillmaster Osric Pell        a whistle, and the barracks empties
        the Great Hall                9 High General Abbendis         the general who let Hale take her keep
        the Tower Top                10 Grand Crusader Victor Hale    the last boss; past him, the fast exit (one way)

Rebuilt 22 Dec 2026 (Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible") on
tools/cave_kit.py: the same places, bosses, fights, loot and quests, and it's a town now, with streets and houses. What you remember: there's a
Scarlet banner outside every house in Hearthglen but one, and that one's been burned down. Up at the keep the general's sleeping on a camp bed behind
the throne, because he's got her rooms.
"""
from tools.cave_kit import CaveKit, lobes, rect, room

TOWN = "Hearthglen"
KEEP = "Hearthglen: Mardenholde Keep"
FLOORS = (TOWN, KEEP)
REGION = "Western Plaguelands North"
BAKED = {TOWN: "assets/tiles/hearthglen/baked_town", KEEP: "assets/tiles/hearthglen/baked_keep"}
LEVELS = {TOWN: [58, 59], KEEP: [59, 60]}
#: the door in North WPL (tools/handbuilt_wpl_north.LATER_PORTALS)
OUTSIDE = {TOWN: (100, 6)}
D = "durotar_caves/materials/"

#: the houses, and a banner by every door but one
_HOUSES = [("sc_town_house", 37, 95), ("ek_townhouse", 95, 95), ("sc_town_house", 104, 95), ("sc_barracks", 113, 96), ("ek_village_inn", 28, 96), ("sc_town_house", 27, 47), ("ek_townhouse", 36, 47), ("sc_town_house", 104, 47), ("ek_trading_post", 113, 47)]
_houses = [(n, x, y, 7, "core") for n, x, y in _HOUSES] + [("hg_banner", x + 5, y, 4, "core") for _n, x, y in _HOUSES] + [("ek_burnt_cottage", 47, 95, 6, "core"), ("strat_rubble", 51, 98, 2, "core")]
PLANS = {
    TOWN: dict(
        region=REGION, slug="hg_town", baked=BAKED[TOWN], seed=926, size=(140, 112), door=(70, 111), start=(70, 105), more_doors=[(112, 12)],
        desc="Hearthglen, the Scarlet Crusade's town on the hill: the lower street, the kennels and the infirmary, the square and the chapel, and the barbican under the keep.",
        rooms={"_lower_street": room(rect(6, 88, 134, 108, 3), "cobble", edge=[]), "The Hearthglen Gate": room(rect(56, 89, 84, 110, 2), "gravel", edge=[]),
               "The Kennels": room(rect(3, 61, 35, 82, 2), "kennel", edge=[("hg_kennel", 3), ("hg_kennel", 3), ("sm_supply_crates", 3)]), "The Infirmary": room(rect(105, 61, 137, 82, 2), "wood", edge=[("scholo_specimen_jars", 3), ("sm_supply_crates", 3), ("sm_bookshelf", 4)]),
               "_upper_street": room(rect(18, 40, 122, 56, 3), "cobble", edge=[]), "The Town Square": room(rect(46, 36, 94, 60, 3), "square", edge=[]),
               "The Chapel of the Flame": room(rect(50, 7, 90, 31, 2), "chapel", edge=[]), "The Barbican": room(rect(98, 6, 134, 29, 2), "flag", edge=[("sm_weapon_rack", 3), ("hg_banner", 4), ("sm_supply_crates", 3)])},
        links=[([(18, 96), (18, 74)], 11, "cobble"), ([(122, 96), (122, 74)], 11, "cobble"), ([(20, 68), (28, 50)], 11, "cobble"), ([(120, 68), (112, 50)], 11, "cobble"), ([(70, 44), (70, 24)], 12, "square"), ([(94, 46), (106, 36), (114, 22)], 11, "cobble")],
        floors={"cobble": (D + "hg_cobble_dgsl", .92), "gravel": (D + "hg_gravel_dgsl", .92), "kennel": (D + "mh_kennel_dgsl", .95), "wood": (D + "hg_barracks_dgsl", .92), "square": (D + "strat_market_dgsl", .95), "chapel": (D + "hg_chapel_dgsl", .95), "flag": (D + "mh_flag_dgsl", .92)},
        walls={"wall": (D + "mh_wall_dgsl", .90)}, cfg=dict(ao=0.42, lip_col=(0.62, 0.56, 0.52), deep_dark=0.46),
        bosses=[(70, 97, "High Protector Tarsen"), (18, 70, "Huntsman Radley"), (122, 70, "Chirurgeon Maeve Ostrowski"), (70, 20, "High Clerist Hendrick"), (118, 19, "High Protector Lorik")], final="High Protector Lorik",
        chests=[(7, 79), (133, 79), (86, 12)], bits=[("den_rock_rubble", 1)],
        packs=[
            (58, [(62, 104, "Hearthglen Templar"), (78, 104, "Hearthglen Arbalest")]),
            (58, [(44, 94, "Hearthglen Zealot"), (36, 92, "Hearthglen Templar"), (40, 95, "Hearthglen Mastiff")]),
            (58, [(96, 94, "Hearthglen Cleric"), (104, 92, "Hearthglen Arbalest")]),
            (58, [(8, 80, "Hearthglen Mastiff"), (26, 80, "Hearthglen Mastiff")]),
            (58, [(114, 80, "Hearthglen Field Medic"), (132, 78, "Hearthglen Templar")]),
            (59, [(30, 58, "Hearthglen Zealot"), (40, 54, "Hearthglen Arbalest")]),
            (59, [(108, 58, "Hearthglen Cleric"), (100, 54, "Hearthglen Zealot")]),
            (59, [(56, 44, "Hearthglen Templar"), (84, 56, "Hearthglen Cleric")]),
            (59, [(60, 30, "Hearthglen Zealot"), (80, 30, "Hearthglen Cleric")]),
            (59, [(104, 22, "Hearthglen Templar"), (120, 22, "Hearthglen Arbalest")]),
        ],
        dressing=_houses + [("ek_scarlet_banner", 60, 93, 5, "core"), ("ek_scarlet_banner", 80, 93, 5, "core"), ("dw_iron_lamp", 58, 106, 4, "core"), ("dw_iron_lamp", 82, 106, 4, "core"), *[("dw_iron_lamp", x, 106, 4, "core") for x in (22, 42, 98, 118)], ("strat_grain_cart", 32, 105, 3, "core"), ("sc_supply_cart", 108, 105, 4, "core"),
                            ("ek_farm_well", 12, 99, 4, "core"), ("ek_pillory", 128, 100, 4, "core"), ("sc_stable", 26, 66, 6, "core"),
                            # the wards: beds in rows
                            *[("mw_letter_bedroll", x, y, 2, "core") for x in (112, 118, 126, 132) for y in (68, 77)], ("scholo_alchemy_table", 122, 65, 3, "core"),
                            ("strat_fountain", 70, 50, 6, "core"), *[("strat_stall_burned", x, y, 4, "core") for x, y in ((52, 57), (88, 57))], *[("dw_iron_lamp", x, y, 4, "core") for x in (56, 84) for y in (41, 57)], ("sc_pyre", 58, 48, 5, "core"), ("sc_pyre", 83, 48, 5, "core"),
                            ("hg_organ", 70, 13, 5, "core"), ("sm_altar", 70, 17, 3, "core"), ("sm_glass_window", 58, 11, 5, "wall"), ("sm_glass_window", 82, 11, 5, "wall"), ("hg_reliquary", 62, 13, 4, "core"), ("hg_choir_stall", 78, 13, 3, "core"),
                            *[("sm_pew", x, y, 3, "core") for x in (58, 82) for y in (20, 24, 28)], *[("sm_candelabra", x, 16, 4, "core") for x in (65, 75)], ("hg_war_table", 106, 14, 4, "core")]),
    KEEP: dict(
        region=REGION, slug="hg_keep", baked=BAKED[KEEP], seed=927, size=(120, 100), door=(60, 99), start=(60, 93), more_doors=[(108, 10)],
        desc="Mardenholde Keep, the citadel at the top of Hearthglen: the muster yard, the armoury and the barracks, the great hall, and the tower where the Grand Crusader keeps his rooms.",
        rooms={"The Keep Gate": room(rect(44, 85, 76, 98, 2), "flag", edge=[]), "The Muster Yard": room(rect(20, 49, 100, 81, 3), "gravel", edge=[]), "The Armoury": room(rect(1, 51, 15, 81, 1), "ash", edge=[("sm_weapon_rack", 4), ("cs_armour_pile", 3), ("sm_supply_crates", 3)]),
               "The Barracks": room(rect(105, 51, 119, 81, 1), "wood", edge=[]), "The Great Hall": room(rect(22, 13, 80, 42, 2), "carpet", edge=[]), "The Tower Top": room(lobes((102, 13, 15, 12)), "mosaic", edge=[])},
        links=[([(60, 90), (60, 72)], 15, "flag"), ([(10, 66), (26, 66)], 9, "flag"), ([(110, 66), (94, 66)], 9, "flag"), ([(60, 56), (60, 36)], 15, "flag"), ([(74, 34), (94, 34), (102, 18)], 9, "flag")],
        floors={"flag": (D + "mh_flag_dgsl", .92), "gravel": (D + "hg_gravel_dgsl", .90), "ash": (D + "strat_ash_dgsl", .95), "wood": (D + "hg_barracks_dgsl", .92), "carpet": (D + "mh_throne_carpet_dgsl", .92), "mosaic": (D + "hg_mosaic_dgsl", .95)},
        walls={"wall": (D + "mh_wall_dgsl", .90)}, cfg=dict(ao=0.42, lip_col=(0.62, 0.56, 0.52), deep_dark=0.46),
        bosses=[(60, 75, "Scarlet Commander Marjhan"), (8, 62, "Armsmaster Grell"), (112, 72, "Drillmaster Osric Pell"), (50, 26, "High General Abbendis"), (99, 12, "Grand Crusader Victor Hale")], final="Grand Crusader Victor Hale",
        chests=[(5, 78), (115, 55), (26, 39)], bits=[("den_rock_rubble", 1)],
        packs=[
            (59, [(54, 90, "Mardenholde Halberdier"), (66, 90, "Mardenholde Halberdier")]),
            (59, [(30, 60, "Mardenholde Knight"), (36, 78, "Mardenholde Crossbowman")]),
            (59, [(90, 60, "Mardenholde Knight"), (84, 78, "Mardenholde Battle Priest")]),
            (59, [(46, 58, "Mardenholde Crossbowman"), (74, 58, "Mardenholde Halberdier")]),
            (60, [(6, 72, "Mardenholde Knight"), (12, 56, "Mardenholde Halberdier")]),
            (60, [(114, 62, "Mardenholde Crossbowman"), (108, 78, "Mardenholde Knight")]),
            (60, [(36, 30, "Mardenholde Battle Priest"), (44, 40, "Mardenholde Knight")]),
            (60, [(84, 30, "Mardenholde Halberdier"), (76, 40, "Mardenholde Battle Priest")]),
            (60, [(96, 22, "Mardenholde Knight"), (104, 16, "Mardenholde Crossbowman")]),
        ],
        dressing=[("hg_banner", 50, 89, 4, "core"), ("hg_banner", 70, 89, 4, "core"), ("den_torch", 47, 95, 3, "core"), ("den_torch", 73, 95, 3, "core"),
                  # the yard: drawn up in ranks, and the straw ones they practise on
                  *[("sm_training_dummy", x, y, 4, "core") for x in (28, 36, 44) for y in (59, 69)], *[("sm_training_dummy", x, 59, 4, "core") for x in (78, 86, 94)], ("tl_sparring_ring", 84, 74, 6, "core"), ("sm_weapon_rack", 24, 54, 3, "core"), ("sm_weapon_rack", 96, 54, 3, "core"), ("sm_saint_statue", 60, 63, 6, "core"),
                  *[("ek_scarlet_banner", x, 53, 5, "core") for x in (48, 72)], ("sc_supply_cart", 28, 79, 4, "core"), ("dw_iron_lamp", 40, 79, 4, "core"), ("dw_iron_lamp", 80, 79, 4, "core"), ("dw_iron_lamp", 40, 53, 4, "core"), ("dw_iron_lamp", 80, 53, 4, "core"),
                  # the armoury
                  *[("sm_weapon_rack", x, y, 3, "core") for x in (4, 12) for y in (55, 71, 76)], ("bbc_weapon_rack", 4, 67, 3, "core"),
                  # bunks
                  *[("mw_letter_bedroll", x, y, 2, "core") for x in (108, 116) for y in (56, 60, 78)], ("sm_supply_crates", 116, 66, 3, "core"),
                  # the great hall: the council's table, the throne, and her bed behind it
                  ("hg_throne", 50, 21, 5, "core"), ("mw_letter_bedroll", 41, 17, 2, "core"), ("sm_candelabra", 37, 18, 3, "core"), ("dm_tribute_chest", 45, 17, 2, "core"), ("bbc_weapon_rack", 34, 17, 3, "core"),
                  ("hg_war_table", 66, 24, 5, "core"), ("hg_war_table", 36, 30, 5, "core"), *[("sm_stone_column", x, y, 6, "core") for x in (28, 44, 72) for y in (24, 38)], *[("hg_banner", x, 17, 4, "core") for x in (56, 64, 72)], ("sm_candelabra", 44, 23, 4, "core"), ("sm_candelabra", 57, 23, 4, "core"),
                  # his rooms
                  ("ae_captain_chair", 94, 8, 3, "core"), ("sm_bookshelf", 100, 6, 4, "core"), ("scholo_desk", 90, 13, 3, "core"), ("sm_candelabra", 112, 17, 4, "core"), ("dm_tribute_chest", 107, 20, 3, "core"), ("si_rug_cushions", 95, 17, 3, False), ("hg_banner", 90, 19, 4, "core")]),
}
KIT = CaveKit("hearthglen", PLANS)
BOSSES = KIT.BOSSES
#: what the content builders ask about each floor
FLOOR = {n: dict(size=p["size"], bosses=p["bosses"], final=p["final"], trash=[[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in p["packs"]],
                 rooms={k: r["shape"] for k, r in p["rooms"].items() if not k.startswith("_")}) for n, p in PLANS.items()}


def build(name):
    return KIT.build(name)


build_baked = build


def generate(name):
    """The floor as the game loads it (world/zone_generator.py)."""
    return KIT.generate(name)


if __name__ == "__main__":
    for n in FLOORS:
        z = generate(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in KIT.E.SKIPPED if k[0] == n])
