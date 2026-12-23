"""
Hand-built THE ROTROOT DEEPS (200x180), levels 55-58: the dungeon under Timbermaw Hold (docs/azshara_brief.md).

Kyle, 17 Nov 2026: "timbermaw hold is going to look like an actual capital city and it will have the dungeon under
it. This is similar to how org is." The brief: whatever turned the Deadwood came up from below the Hold itself, so
it's a satyr-and-demon dungeon under the furbolgs' feet, and every boss pays Timbermaw. Kyle named it and kept the
art sheet's five bosses on 18 Nov 2026 ("The Rotroot Deeps", "Keep all five"), then: "feel free to make the dungeons
more exciting than....that". So the first draft (five rooms on a line of passages) was thrown out for this.

THE SHAPE: A DESCENT INTO A ROTTING LAKE. You come down through the Hold's sealed deep gate into the furbolgs' own
burial halls, and every level after that the fel ooze has eaten more of the floor, until the last hall is an island
in it. The ooze is real collision (lava under the hood, painted as fel water), so the floor is roots and islands.

    1 THE BURIAL HALLS     built by the Timbermaw: a pillared nave with burial niches down both sides and Old Mossjaw,
                           the chieftain the rot took first, on his bier at the far end
    2 THE SPOREGARDEN      the first of the ooze: a cavern whose floor has gone to fel pools, fungus islands joined by
                           spore-crusted spits, Mother Sporeheart on the biggest island
    3 THE WARDEN'S GAUNTLET the satyrs' long cage hall: cage alcoves down both sides, a run past every one of them to
                           Rotwarden Kaz'thul at the end
    4 THE ROOT CATHEDRAL   a vast cavern over a fel lake, the Hold's own roots come down through the roof as bridges
                           between three root knots; Thornblight on the middle knot, the lake on every side
    5 THE GLOOMHOLLOW      the bottom: a fel lake in a ring of ledge, ritual platforms round it, and one long root
                           causeway out to Xavras the Gloomtender's throne island in the middle
    THE ROTTING STAIR      a ledge down the west wall beside a fel fall, from the Sporegarden to the Gloomhollow's ring:
                           the way back up after Xavras, and a way past the middle for a party that wants it (Kyle:
                           "if people want to skip bosses they can")

Trash comes in packs: four or five from level 30 up (world/dungeon_packs).

Rebuilt 22 Dec 2026 on tools/cave_kit.py. What you remember: the floor goes. It's a stone hall at the top, then a cavern with holes in it, then
roots over a lake, and by the time you get to Xavras he's on the only bit of ground there is.

HARD CONTRACTS (world/portal_manager.py)
  (22, 3) <-> Timbermaw Hold's deep gate (130, 92)
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "The Rotroot Deeps"
BAKED = "assets/tiles/azshara/baked_rotroot_deeps"
REGION = "Timbermaw Hold"
PORTAL = (22, 3)
SLUG = {NAME: "rotroot_deeps"}
DESC = {NAME: "Under Timbermaw Hold, where the rot that took the Deadwood came from. The furbolgs' burial halls first, then a floor the fel ooze has "
              "eaten, until the last hall is an island in it."}
EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.34}, light={"layer": "light_crystal_cave", "strength": 0.12, "breathe": 0.3},
               particles={"sprites": ["p_spore_fel"], "count": 5, "size": 0.35, "fall": -1, "wind": 1, "sway": 6, "spin": 0})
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


_SPORES = [("fr_fel_mushrooms", 4), ("fr_spore_vent", 4), ("fw_fel_mushrooms", 5), ("dw_eye_mushrooms", 4)]
_ROOTS = [("fr_root_wall", 6), ("fr_root_cage", 5), ("fr_fel_mushrooms", 4)]
#: the Hold's roots, come down through the roof and across the lake
_ROOT = [((172, 104), (170, 120), (168, 134)), ((168, 134), (158, 130), (146, 126)), ((146, 126), (136, 118), (126, 114)), ((126, 114), (120, 128), (118, 144)), ((146, 126), (142, 140), (132, 150)), ((132, 150), (124, 150), (118, 146)), ((118, 146), (106, 148), (98, 142))]
PLANS = {
    NAME: dict(
        seed=1551, size=(200, 180), door=PORTAL, start=(22, 7),
        rooms={"_under_lake": room(lobes((146, 126, 46, 36), (76, 146, 54, 31), (110, 140, 40, 26), (60, 112, 14, 22), (88, 72, 26, 17)), "ooze", **_quiet), "The Burial Halls": room(rect(8, 8, 60, 54, 5), "flags", edge=[]),
               "The Sporegarden": room(poly((66, 50), (88, 44), (112, 48), (122, 60), (120, 74), (112, 70), (100, 60), (86, 58), (74, 64), (70, 76), (78, 86), (92, 90), (88, 95), (70, 94), (58, 84), (56, 64)), "moss", edge=_SPORES), "_isl": room(lobes((92, 74, 13, 10)), "moss", **_quiet), "_is2": room(lobes((112, 82, 7, 5)), "moss", **_quiet),
               "The Warden's Gauntlet": room(rect(120, 60, 186, 88, 4), "boards", edge=[]), "The Root Cathedral": room(lobes((146, 126, 15, 11)), "root", edge=[]), "_k1": room(lobes((170, 106, 14, 10)), "root", **_quiet), "_k2": room(lobes((168, 134, 11, 8)), "root", **_quiet), "_k3": room(lobes((126, 114, 11, 8)), "root", **_quiet), "_k4": room(lobes((118, 146, 11, 8)), "root", **_quiet), "_k5": room(lobes((134, 150, 9, 7)), "root", **_quiet),
               "The Gloomhollow": room(lobes((72, 150, 17, 12)), "rune", edge=[]), **{f"_g{i}": room(lobes(g), "dark", **_quiet) for i, g in enumerate([(98, 142, 11, 8), (92, 168, 10, 7), (50, 168, 10, 7), (34, 148, 10, 8), (50, 128, 11, 8)])},
               "_c1": room(rect(3, 60, 13, 68, 2), "flags", **_quiet), "_c2": room(lobes((190, 150, 7, 6)), "root", **_quiet), "_c3": room(lobes((16, 170, 8, 6)), "dark", **_quiet)},
        links=[([(50, 48), (64, 60)], 11, "flags"), ([(76, 60), (86, 70)], 7, "root"), ([(98, 78), (110, 82)], 6, "root"), ([(112, 80), (118, 72)], 6, "root"), ([(114, 62), (126, 70)], 11, "moss"), ([(174, 84), (172, 100)], 11, "boards"), *[(list(r), 7, "root") for r in _ROOT], ([(98, 142), (84, 148)], 7, "root"), ([(96, 148), (94, 164)], 6, "dark"), ([(88, 170), (54, 170)], 6, "dark"), ([(46, 164), (36, 152)], 6, "dark"), ([(36, 144), (48, 132)], 6, "dark"), ([(56, 128), (66, 142)], 6, "root"), ([(66, 90), (62, 108), (54, 124)], 7, "dark"), ([(12, 50), (8, 62)], 5, "flags"), ([(176, 138), (188, 149)], 6, "root"), ([(44, 170), (18, 170)], 6, "dark")],
        solid_floors=("ooze",), glows=[("ooze", (150, 235, 60), 3.4, .22), ("rune", (150, 235, 60), 2.0, .12)],
        floors={"flags": ("deadwind/ground/dw_grave_flags", 1.0), "moss": ("deadwind/ground/dw_sick_moss", 1.1), "boards": ("ashenvale/materials/av_horde_planks", .84), "root": ("ashenvale/materials/av_root_earth", .96), "dark": ("deadwind/ground/dw_black_rock", 1.15), "rune": ("deadwind/ground/dw_glow_roots", 1.15), "ooze": ("deadwind/ground/dw_toxic_water", .56)}, walls={"wall": ("deadwind/ground/dw_rock_wall", .92)}, cfg=dict(ao=0.42, lip_col=(0.62, 0.58, 0.40), deep_dark=0.40, foam_col=(200, 240, 120)),
        bosses=[(34, 44, "Old Mossjaw"), (92, 74, "Mother Sporeheart"), (178, 74, "Rotwarden Kaz'thul"), (146, 126, "Thornblight"), (72, 150, "Xavras the Gloomtender")], final="Xavras the Gloomtender", chests=[(7, 64), (191, 151), (15, 171)],
        dressing=[*_rows("fr_burial_niche", 6, (12, 56), (16, 26, 36)), *_rows("sm_stone_column", 7, (24, 44), (18, 30)), *_rows("dw_iron_lamp", 5, (28, 40), (24,)), ("sm_sarcophagus", 34, 36, 6, "core"), ("fr_corrupt_totem", 26, 46, 6, "core"), ("fr_corrupt_totem", 42, 46, 6, "core"), ("fe_giant_mushrooms", 92, 67, 9, "core"), ("fr_fungus_gate", 118, 64, 8, "core"), *_rows("fr_root_cage", 5, (128, 138, 148, 158, 168), (64, 86)), ("bbc_chains", 180, 64, 5, "core"), ("fw_demon_bones", 152, 78, 3, False),
                  ("cs_root_wall", 146, 118, 9, "core"), ("cs_root_arch", 170, 102, 7, "core"), ("fr_root_throne", 72, 142, 10, "core"), ("fr_ritual_circle", 98, 142, 5, False), ("fr_ritual_circle", 92, 168, 5, False), ("fr_ritual_circle", 50, 168, 5, False), ("fr_ritual_circle", 34, 148, 5, False), ("fr_ritual_circle", 50, 128, 5, False), *[("fw_fel_obelisk", x, y, 6, "core") for x, y in ((60, 144), (84, 144), (60, 156), (84, 156))],
                  *[(n, x, y, h, "wall") for n, x, y, h in (("cs_colossal_trunk", 158, 112, 12), ("cs_colossal_trunk", 134, 134, 11), ("cs_colossal_trunk", 108, 130, 11), ("fw_corrupted_tree", 182, 122, 9), ("fr_fel_mushrooms", 72, 128, 4), ("fw_corrupted_tree", 30, 130, 9), ("fr_fel_mushrooms", 72, 164, 4), ("fw_corrupted_log", 112, 160, 5), ("fr_ooze_pool", 156, 146, 4))]],
        bits=[("den_leg_bones", 1), ("fr_fel_mushrooms", 2)]),
}
PACKS = {
    NAME: [
            (55, [(20, 18, "Rotroot Furbolg"), (25, 19, "Rotroot Furbolg"), (21, 23, "Rotroot Mystic")]),
            (55, [(48, 18, "Rotroot Furbolg"), (43, 19, "Rotroot Furbolg"), (47, 23, "Rotroot Mystic")]),
            (55, [(31, 29, "Rotroot Mauler"), (37, 29, "Rotroot Furbolg"), (34, 26, "Drifting Sporecloud")]),
            (55, [(14, 36, "Rotroot Furbolg"), (19, 40, "Rotroot Mystic"), (21, 44, "Rotroot Furbolg")]),
            (55, [(53, 40, "Rotroot Furbolg"), (49, 42, "Drifting Sporecloud"), (48, 38, "Rotroot Mauler")]),
            (56, [(57, 53, "Rotroot Furbolg"), (61, 57, "Rotroot Mystic"), (56, 52, "Drifting Sporecloud")]),
            (56, [(60, 72, "Drifting Sporecloud"), (62, 76, "Drifting Sporecloud"), (64, 80, "Rotroot Mauler")]),
            (56, [(84, 50, "Rotroot Mystic"), (86, 49, "Rotroot Furbolg"), (82, 50, "Drifting Sporecloud")]),
            (56, [(77, 62, "Drifting Sporecloud"), (79, 62, "Rotroot Furbolg")]),
            (56, [(111, 82, "Rotroot Mauler"), (113, 82, "Drifting Sporecloud")]),
            (56, [(116, 65, "Rotroot Mauler"), (118, 61, "Drifting Sporecloud"), (114, 54, "Rotroot Mystic")]),
            (57, [(129, 71, "Satyr Rot-Tender"), (132, 75, "Gloomhollow Satyr"), (129, 76, "Gloomhollow Satyr")]),
            (57, [(145, 71, "Gloomhollow Satyr"), (148, 75, "Rotroot Bodyguard"), (145, 76, "Satyr Rot-Tender")]),
            (57, [(166, 76, "Satyr Rot-Tender"), (165, 79, "Gloomhollow Satyr"), (155, 73, "Rootbound Horror")]),
            (57, [(157, 68, "Rootbound Horror"), (151, 68, "Rotroot Bodyguard")]),
            (57, [(179, 82, "Rotroot Bodyguard"), (177, 86, "Satyr Rot-Tender")]),
            (58, [(171, 108, "Rotroot Bodyguard"), (174, 106, "Satyr Rot-Tender"), (172, 104, "Gloomhollow Satyr")]),
            (58, [(168, 132, "Rootbound Horror"), (166, 136, "Gloomhollow Satyr"), (170, 134, "Drifting Sporecloud")]),
            (58, [(126, 114, "Rootbound Horror"), (124, 116, "Drifting Sporecloud"), (128, 112, "Satyr Rot-Tender")]),
            (58, [(118, 146, "Gloomhollow Satyr"), (116, 148, "Rotroot Bodyguard"), (120, 145, "Satyr Rot-Tender")]),
            (58, [(100, 140, "Gloomhollow Satyr"), (96, 142, "Satyr Rot-Tender"), (98, 144, "Rotroot Bodyguard")]),
            (58, [(94, 165, "Rotroot Bodyguard"), (92, 169, "Gloomhollow Satyr"), (90, 170, "Satyr Rot-Tender")]),
            (58, [(33, 148, "Rootbound Horror"), (37, 152, "Rotroot Mystic"), (32, 144, "Gloomhollow Satyr")]),
            (58, [(46, 168, "Gloomhollow Satyr"), (51, 168, "Satyr Rot-Tender"), (53, 168, "Rotroot Bodyguard")]),
            (58, [(46, 128, "Gloomhollow Satyr"), (50, 128, "Rotroot Bodyguard"), (54, 128, "Satyr Rot-Tender")]),
            (57, [(64, 95, "Rotroot Mauler"), (64, 101, "Rotroot Furbolg")]),
            (57, [(59, 114, "Rootbound Horror"), (57, 118, "Rotroot Mystic")]),
    ],
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED, desc=DESC[_n], effects=EFFECTS, packs=PACKS[_n])
KIT = CaveKit("rotroot_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED
SPEC = PLANS[NAME]
BOSSES = {}


def build(name=NAME):
    zone, b = KIT.build(name)
    BOSSES.clear()
    BOSSES.update({n: (x, y) for (x, y, n) in zone.boss_positions + zone.heroic_boss_positions})
    return zone, b


def generate(name=NAME):
    return KIT.generate(name)


def trash():
    """The packs as (x, y, creature, level)."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in SPEC["packs"]]


def _trash():
    return trash()


def build_rotroot():
    return build()


def generate_rotroot_deeps():
    return generate()


def trash_names():
    return {m for p in trash() for (_x, _y, m, _l) in p}


if __name__ == "__main__":
    for n in PLANS:
        z = KIT.generate(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED if k[0] == n])
