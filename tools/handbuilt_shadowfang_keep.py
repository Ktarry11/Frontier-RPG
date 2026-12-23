"""
Hand-built SHADOWFANG KEEP: Arugal's castle over the Pyrewood road. Rethilgore, Razorclaw the Butcher, Baron Silverlaine, Fenrus the Devourer and
Archmage Arugal.

The Gatehouse, then the Outer Bailey with the Kennels one side and the Butcher's Yard the other, then the Great Hall. From the hall it's west by
Fenrus' Crypt or east by the Armoury, both of them come out on the Upper Landing, and Arugal's Sanctum is at the top. It had been drawn as caves.
Now it's a castle: walls you can see the top of, and a drop past them. Rebuilt 22 Dec 2026 on tools/cave_kit.py.

What you remember: the wall-walk. You come out of the dark on to the top of the castle with mist on both sides, and Arugal's tower's at the end
of it with moonlight all over the floor.

HARD CONTRACTS (world/portal_manager.py)
  portal (100,172) <-> Silverpine South (48,144); you arrive two north of it.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "Shadowfang Keep"
REGION = "Silverpine South"
BAKED = "assets/tiles/shadowfang_keep/baked"
PORTAL = (100, 172)
SLUG = {NAME: "shadowfang_keep"}
DESC = {NAME: "Arugal's castle, on its own rock over the Pyrewood road with nothing round it but mist. You go in under the gatehouse, up through the "
              "yards and the hall and along the wall-walk, to the tower where the moon comes in."}
EFFECTS = {}
DS, CG, SK, UD, GV = "desolace/ground/ds_", "caelora/ground/cs_", "sky/ground/", "underdark/materials/ud_", "glittervein/_materials/"
_quiet = dict(edge=[], bits=[])


def _ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


def _line(x0, y0, x1, y1, w=2.0):
    """A straight line on the floor, from one point to another."""
    far = math.hypot(x1 - x0, y1 - y0)
    dx, dy = (y1 - y0) / far * w / 2, -(x1 - x0) / far * w / 2
    return poly((x0 + dx, y0 + dy), (x1 + dx, y1 + dy), (x1 - dx, y1 - dy), (x0 - dx, y0 - dy))


KS = "durotar_caves/materials/"
_KENNEL = [("hg_kennel", 5), ("bbc_cage", 5), ("den_leg_bones", 3), ("kennel_cage_worg", 4)]
_BUTCHER = [("dw_carcass_heap", 5), ("vot_hide_rack", 5), ("uc_operating_table", 4), ("na_great_hook", 6)]
_ARMS = [("dh_weapon_rack", 5), ("sm_weapon_rack", 5), ("ab_armour_rack", 5), ("crate_stack", 4)]
#: every room, and the wall that stands round it
_HALLS = {"The Gatehouse": (84, 162, 116, 176), "The Outer Bailey": (56, 124, 144, 158), "The Kennels": (8, 122, 48, 154), "The Butcher's Yard": (152, 122, 192, 154), "The Great Hall": (52, 78, 148, 114), "Fenrus' Crypt": (8, 34, 54, 74), "The Armoury": (146, 40, 192, 74), "The Upper Landing": (58, 40, 142, 58), "Arugal's Sanctum": (72, 5, 128, 33),
          "The Hound Pens": (6, 92, 26, 110), "The Yard Store": (174, 92, 194, 110), "The Chapel of Sorrows": (32, 86, 46, 112), "The Wine Cellar": (154, 86, 168, 112)}
_FLOOR = {"The Outer Bailey": "cobble", "The Kennels": "straw", "The Butcher's Yard": "blood", "The Hound Pens": "straw", "Fenrus' Crypt": "crypt", "Arugal's Sanctum": "crypt", "The Wine Cellar": "boards", "The Yard Store": "boards", "The Armoury": "boards"}
_EDGE = {"The Kennels": _KENNEL, "The Butcher's Yard": _BUTCHER, "The Armoury": _ARMS, "Fenrus' Crypt": [("sm_sarcophagus", 5), ("dw_ossuary", 5), ("dw_iron_lamp", 6)]}
PLANS = {
    NAME: dict(
        seed=1201, size=(200, 180), start=(100, 167),
        rooms={"_under_a_mist": room(rect(2, 2, 197, 177, 8), "mist", **_quiet), **{f"_under_b{i}": room(rect(x0 - 4, y0 - 4, x1 + 4, y1 + 4, 3), "rampart", **_quiet) for i, (x0, y0, x1, y1) in enumerate(_HALLS.values())}, **{n: room(rect(*r, 2), _FLOOR.get(n, "flag"), edge=_EDGE.get(n, [])) for n, r in _HALLS.items()},
               "_run": room(rect(97, 80, 103, 112, 0), "carpet", **_quiet), "_moon": room(poly((94, 6), (106, 6), (114, 31), (86, 31)), "moon", **_quiet), **{f"_w{i}": room(poly((x, 41), (x + 5, 41), (x + 9, 57), (x + 1, 57)), "moon", **_quiet) for i, x in enumerate((64, 80, 114, 130))}},
        links=[([(100, 162), (100, 146)], 13, "flag"), ([(60, 138), (44, 138)], 11, "cobble"), ([(140, 138), (156, 138)], 11, "cobble"), ([(100, 128), (100, 108)], 13, "flag"), ([(56, 98), (42, 98)], 9, "flag"), ([(38, 90), (38, 70)], 9, "flag"), ([(144, 98), (158, 98)], 9, "flag"), ([(161, 90), (161, 70)], 9, "flag"), ([(50, 49), (62, 49)], 10, "flag"), ([(150, 49), (138, 49)], 10, "flag"), ([(100, 44), (100, 28)], 12, "flag"), ([(16, 126), (16, 106)], 8, "straw"), ([(184, 126), (184, 106)], 8, "boards"), ([(36, 101), (22, 101)], 7, "flag"), ([(164, 101), (178, 101)], 7, "flag")],
        solid_floors=("mist", "rampart"), hide_in=("rampart",), glows=[("moon", (150, 180, 255), 4.0, .20), ("mist", (110, 130, 180), 1.6, .08)],
        floors={"mist": (SK + "sk_cloud_shadow", .34), "rampart": (KS + "mh_wall_dgsl", .56), "flag": (KS + "mh_flag_dgsl", .74), "cobble": (KS + "strat_market_dgsl", .80), "straw": (KS + "mh_kennel_dgsl", .58), "blood": (KS + "strat_slaughter_dgsl", .86), "crypt": (KS + "strat_wall_dgsl", .66), "boards": (KS + "mh_library_dgsl", .80), "carpet": ("frontier_town/interiors/floor_carpet_red", .52), "moon": (KS + "mh_flag_dgsl", .90)}, walls={"wall": (KS + "mh_wall_dgsl", .44)}, cfg=dict(ao=0.40, lip_col=(0.54, 0.56, 0.66), deep_dark=0.40, foam_col=(90, 100, 135)),
        bosses=[(26, 138, "Rethilgore"), (174, 138, "Razorclaw the Butcher"), (100, 88, "Baron Silverlaine"), (28, 54, "Fenrus the Devourer"), (100, 17, "Archmage Arugal")], final="Archmage Arugal",
        dressing=[*_rows("worgen_gargoyle", 7, (91, 109), (163,)), *_rows("worgen_gargoyle", 8, (78, 122), (44,)), *_rows("dw_iron_lamp", 6, (66, 134), (129, 144)), ("dw_black_well", 84, 137, 6, "core"), ("cs_overturned_cart", 124, 146, 5, "core"), ("dw_dead_tree", 70, 137, 8, "core"), *_rows("ab_banquet_table", 6, (72, 128), (90, 104)), ("hg_throne", 100, 83, 7, "core"), *_rows("hg_banner", 6, (86, 114), (83,)), *_rows("sm_stone_column", 8, (62, 138), (86, 108)), *_rows("sm_candelabra", 5, (88, 112), (98,)), ("sm_sarcophagus", 28, 42, 6, "core"), *_rows("sm_pew", 3, (36, 42), (102, 108)), ("sm_altar", 39, 92, 5, "core"), *_rows("bs_wine_rack", 5, (157, 166), (91,)), ("dh_barrels", 157, 108, 4, "core"), ("dh_barrels", 180, 96, 4, "core"), ("ab_war_table", 168, 57, 5, "core"), ("bbc_cage", 11, 97, 4, "core"),
                  *_ring("sm_bookshelf", 6, 100, 19, 24, 11, (200, 160, 340, 20)), ("scholo_desk", 84, 11, 4, "core"), ("dw_containment_spire", 116, 11, 7, "core"), ("rf_summoning_circle", 100, 22, 7, False), *_rows("gob_cannon", 4, (68, 132), (54,)),
                  *[(n, x, y, h, "wall") for n, x, y, h in (("dw_crow_perch", 60, 66, 7), ("dw_dead_tree", 140, 68, 8), ("dw_dead_tree", 24, 168, 9), ("dw_dead_tree", 176, 170, 9), ("dw_crow_perch", 40, 20, 8), ("dw_dead_tree", 160, 18, 9))]],
        bits=[("bones_1", 1), ("den_leg_bones", 1)]),
}

CHESTS = [(107, 6), (122, 41), (147, 68), (9, 93), (179, 93), (35, 111), (165, 111), (45, 153), (184, 147)]
PACKS = [        # (level, [(x, y, who[, a level of their own])])
        (20, [(100, 141, "Keep Worg"), (99, 141, "Shadowfang Moonwalker", 21), (100, 139, "Keep Worg"), (100, 143, "Forsaken Warrior")]),
        (22, [(75, 130, "Wailing Guardsman", 20), (74, 130, "Wailing Guardsman"), (75, 128, "Wailing Guardsman"), (75, 132, "Tormented Officer")]),
        (19, [(120, 130, "Keep Worg"), (119, 130, "Forsaken Warrior"), (120, 128, "Keep Worg"), (120, 132, "Shadowfang Moonwalker", 21)]),
        (21, [(158, 133, "Wolfguard Worg"), (157, 133, "Worgen Warrior"), (158, 131, "Forsaken Knight"), (158, 135, "Slavering Worg")]),
        (20, [(16, 126, "Shadowfang Moonwalker", 21), (15, 126, "Keep Worg"), (16, 124, "Slavering Worg"), (16, 128, "Slavering Worg")]),
        (21, [(38, 133, "Shadowfang Moonwalker"), (37, 133, "Slavering Worg"), (38, 131, "Slavering Worg"), (38, 135, "Shadowfang Darksoul")]),
        (22, [(184, 125, "Worgen Warrior"), (183, 125, "Wolfguard Worg"), (184, 123, "Worgen Warrior"), (184, 127, "Forsaken Knight")]),
        (23, [(80, 89, "Tormented Officer"), (79, 89, "Tormented Officer"), (80, 87, "Haunted Servitor"), (80, 91, "Shadowfang Moonwalker", 22)]),
        (22, [(118, 89, "Wailing Guardsman"), (118, 87, "Haunted Servitor"), (118, 91, "Wailing Guardsman"), (119, 89, "Haunted Servitor", 23)]),
        (21, [(15, 147, "Slavering Worg"), (14, 147, "Keep Worg", 20), (15, 145, "Slavering Worg"), (15, 149, "Keep Worg")]),
        (22, [(157, 98, "Wolfguard Worg", 21), (157, 96, "Worgen Warrior"), (157, 100, "Worgen Warrior"), (158, 98, "Forsaken Knight")]),
        (22, [(43, 95, "Haunted Servitor"), (41, 95, "Wailing Guardsman"), (43, 97, "Tormented Officer", 23), (45, 96, "Wailing Guardsman")]),
        (23, [(152, 46, "Forsaken Knight"), (151, 46, "Deathsworn Captain"), (152, 44, "Deathsworn Captain"), (152, 48, "Deathsworn Captain")]),
        (24, [(18, 45, "Haunted Servitor", 23), (17, 45, "Son of Arugal"), (18, 43, "Shadowfang Darksoul"), (18, 47, "Son of Arugal")]),
        (23, [(40, 45, "Lupine Horror", 24), (39, 45, "Son of Arugal"), (40, 43, "Son of Arugal"), (40, 47, "Shadowfang Darksoul")]),
        (24, [(33, 66, "Lupine Horror"), (32, 66, "Son of Arugal"), (33, 64, "Lupine Horror"), (33, 68, "Son of Arugal")]),
        (23, [(180, 51, "Deathsworn Captain"), (179, 51, "Forsaken Knight"), (180, 49, "Arugal's Voidwalker", 24), (180, 53, "Forsaken Knight")]),
        (24, [(100, 40, "Arugal's Voidwalker"), (98, 40, "Shadowfang Darksoul", 25), (100, 41, "Tormented Officer"), (102, 40, "Deathsworn Captain")]),
        (24, [(64, 46, "Shadowfang Darksoul"), (63, 46, "Arugal's Voidwalker"), (64, 44, "Shadowfang Moonwalker"), (64, 48, "Tormented Officer")]),
        (25, [(85, 18, "Shadowfang Darksoul"), (84, 18, "Haunted Servitor", 24), (85, 16, "Arugal's Voidwalker"), (85, 20, "Arugal's Voidwalker")]),
]
PLANS[NAME].update(region=REGION, slug=SLUG[NAME], baked=BAKED, desc=DESC[NAME], effects=EFFECTS, packs=PACKS, chests=CHESTS, fixed_spawns=True,
                   door=PORTAL, size=(200, 180))
KIT = CaveKit("shadowfang_keep", PLANS)
SKIPPED = KIT.E.SKIPPED


def build(name=NAME):
    return KIT.build(name)


def generate_shadowfang_keep():
    return KIT.generate(NAME)


if __name__ == "__main__":
    z = generate_shadowfang_keep()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED])
