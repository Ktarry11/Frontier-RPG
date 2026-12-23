"""
Hand-built The Black Ordu, the Burning Steppes' home-brew dungeon (55-58), two floors, eleven bosses, off the West
Steppes' black grass (docs/burning_steppes_build_log.md).

Kyle, 9 Dec 2026: "One frontier zone and one home brew for it as well. Maybe one to help nine banner rep", then a
home-brew dungeon at 55-58, "11 boss 2 floor dungeon". Nothing here is a WoW dungeon. The Nine Banners used to be
ten. When the black dragonflight came down on the steppe, one clan made a bargain: ride for the dragons and keep
your herds. That clan is the Tenth Banner, in black felt and black horsehair, and the burners always know where the
herders' camps are because the Tenth Banner tells them. Their ordu, a khan's moving camp that stopped moving, stands
in a burned hollow in the black grass. Under it the dragons dug a kiln, and that's where the riders are remade.

THE BLACK ORDU (190x140, 55-57), in at the bottom from the West Steppes' black grass
    the Ash Gate -> west, the Horse Lines (Ongar the Herd-Burner) and east, the Felt Press (Mother Saran) -> both
    climb to the Archery Field (Arslan the Black Bow at its far end) -> north-west, the Eagle Mews (Burnfeather) and
    north-east, the Shaman's Ring (Tulga the Black Drum) -> both join the Khan's Great Ger (Khan Temir) -> the way
    down behind it
THE BLACK ORDU: THE KILN BELOW (170x140, 57-58)
    the Smoke Shaft -> the Branding Pens (Pyrestoker Vaegrim) -> east, the Brood Cells (Ashmaw the Broodguard) or
    south, the Remaking Kiln (the Remade) -> south-west, the Witch's Hollow (Altani, the Dragon's Voice) -> the
    Bargain Hall (Ghazrath the Patient) -> the fast exit up to the West Steppes

Nothing is forced: every boss but each floor's way down can be walked past (Kyle: "if people want to skip bosses they
can").

Rebuilt 22 Dec 2026 on tools/cave_kit.py. What you remember: one track runs through the whole camp, beaten flat by hundreds of horses, and it
goes past the khan's ger and down a hole. All the hoofprints point the same way.

HARD CONTRACTS (world/portal_manager.py)
  The Ordu (95,138) <-> the West Steppes (100,164); its STAIR_DOWN <-> the Kiln's STAIR_UP; the Kiln's FAST_EXIT ->
  the West Steppes.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

ORDU = "The Black Ordu"
KILN = "The Black Ordu: The Kiln Below"
FLOORS = (ORDU, KILN)
REGION = "The West Steppes"
SLUG = {ORDU: "black_ordu", KILN: "kiln_below"}
BAKED = {ORDU: "assets/tiles/burning_steppes/baked_black_ordu", KILN: "assets/tiles/burning_steppes/baked_kiln_below"}
DESC = {
    ORDU: "A khan's camp in a burned hollow, every ger in it black felt and every standard black horsehair. It was a "
          "moving camp once. It hasn't moved since the dragons came, and the ash round it is ankle-deep.",
    KILN: "Under the ordu the black dragonflight dug down into the old burned plain, and the heat never leaves. There are "
          "pens down here, and cells full of eggs, and a kiln where riders go in and come out as something else.",
}

DOOR = {ORDU: (95, 138)}
STAIR_DOWN = {ORDU: (118, 4)}
STAIR_UP = {KILN: (20, 2)}
FAST_EXIT = {KILN: (166, 126)}

EFFECTS = {f: dict(shade={"layer": "shade_cave_vignette", "strength": 0.30}, light={"layer": "light_ember_underglow", "strength": 0.14, "breathe": 0.2},
                   particles={"sprites": ["p_ash"], "count": 5, "size": 0.35, "fall": 3, "wind": 4, "sway": 6, "spin": 12}) for f in FLOORS}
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


_CAMP = [("tb_ger_black_small", 7), ("tb_black_standard", 6), ("tb_cart_charred", 4), ("nb_felt_rack", 5), ("tb_ger_black", 9)]
_FORGE = [("bbc_obsidian_spikes", 5), ("rf_lava_stalagmite", 5), ("rf_skull_spears", 4), ("bbc_red_stalagmites", 5)]
PLANS = {
    ORDU: dict(
        seed=1555, size=(190, 140), door=DOOR[ORDU], start=(95, 134), more_doors=[STAIR_DOWN[ORDU]],
        rooms={"The Ash Gate": room(lobes((95, 126, 26, 13)), "ash", edge=[("tb_black_standard", 7), ("tb_cart_charred", 4)]), "The Horse Lines": room(lobes((40, 108, 32, 18), (22, 92, 16, 12)), "ash", edge=_CAMP), "The Felt Press": room(lobes((150, 108, 32, 18), (168, 92, 16, 12)), "ash", edge=_CAMP), "The Archery Field": room(poly((24, 60), (166, 60), (172, 68), (166, 82), (24, 82), (18, 72)), "burnt", edge=[]),
               "The Eagle Mews": room(lobes((34, 32, 26, 18), (16, 22, 12, 11)), "ash", edge=[("nb_eagle_perch", 7), ("sn_rib_bones", 4), ("nb_eagle_perch", 6), ("sn_kodo_skull", 4)]), "The Shaman's Ring": room(lobes((156, 32, 26, 18), (174, 22, 12, 11)), "ash", edge=[("tb_black_standard", 6), ("rf_skull_spears", 4), ("bbc_obsidian_spikes", 5)]), "The Khan's Great Ger": room(lobes((95, 27, 34, 21), (112, 14, 16, 10)), "ash", edge=_CAMP),
               "_felt": room(lobes((95, 26, 17, 11)), "felt", **_quiet), "_trk1": room(poly((90, 139), (101, 139), (99, 118), (103, 100), (99, 82), (92, 82), (95, 100), (91, 118)), "hoof", **_quiet), "_trk2": room(poly((92, 84), (99, 84), (104, 66), (118, 48), (124, 30), (122, 4), (114, 4), (116, 30), (110, 44), (96, 62)), "hoof", **_quiet), "_ring": room(lobes((156, 32, 10, 7)), "ember", **_quiet),
               "_c1": room(lobes((9, 50, 7, 6)), "ash", **_quiet), "_c2": room(lobes((181, 50, 7, 6)), "ash", **_quiet), "_c3": room(lobes((62, 46, 8, 5)), "ash", **_quiet)},
        links=[([(76, 124), (60, 116)], 13, "ash"), ([(114, 124), (130, 116)], 13, "ash"), ([(96, 118), (99, 78)], 15, "ash"), ([(30, 96), (34, 78)], 12, "ash"), ([(160, 96), (156, 78)], 12, "ash"), ([(36, 64), (34, 44)], 12, "burnt"), ([(154, 64), (156, 44)], 12, "burnt"), ([(98, 66), (116, 44)], 15, "ash"), ([(56, 30), (66, 28)], 12, "ash"), ([(134, 30), (124, 28)], 12, "ash"), ([(118, 12), (118, 4)], 11, "ash"), ([(12, 28), (9, 48)], 6, "ash"), ([(178, 28), (181, 48)], 6, "ash"), ([(66, 62), (63, 48)], 6, "burnt")],
        glows=[("ember", (255, 110, 40), 2.4, .24)],
        floors={"ash": ("deadwind/ground/dw_ash_floor", .66), "burnt": ("ashenvale/materials/av_scorched", .92), "hoof": (DS + "hoof_trampled", 1.12), "felt": ("frontier_town/interiors/floor_carpet_red", .52), "ember": ("ashenvale/materials/av_ember_ash", 1.1)}, walls={"wall": ("deadwind/ground/dw_rock_wall", .88)}, cfg=dict(ao=0.40, lip_col=(0.56, 0.46, 0.38), deep_dark=0.40),
        bosses=[(20, 92, "Ongar the Herd-Burner"), (170, 92, "Mother Saran, the Felt-Presser"), (154, 72, "Arslan the Black Bow"), (18, 24, "Burnfeather"), (162, 32, "Tulga the Black Drum"), (92, 27, "Khan Temir of the Tenth Banner")], final="Khan Temir of the Tenth Banner", chests=[(8, 50), (182, 50), (61, 46)],
        dressing=[("tb_black_standard", 86, 118, 8, "core"), ("tb_black_standard", 107, 118, 8, "core"), *_rows("nb_corral", 9, (34, 52), (100, 114)), ("sn_cook_fire", 24, 104, 4, "core"), *_rows("nb_felt_rack", 6, (138, 148, 158), (104, 114)), ("dw_wash_trough", 166, 104, 4, "core"), *_rows("vy_archery_range", 6, (30,), (66, 78)), *_rows("tb_black_standard", 6, (52, 74, 122, 144), (62,)), *_rows("bbc_weapon_rack", 4, (62, 84, 132), (80,)), ("tb_ger_black", 92, 15, 14, "core"), ("tb_black_standard", 76, 22, 9, "core"), ("tb_black_standard", 108, 22, 9, "core"), *_rows("di_brazier", 4, (80, 106), (34,)),
                  ("nb_ovoo", 156, 28, 9, "core"), *_ring("sn_cook_fire", 4, 156, 32, 15, 11, (30, 90, 150, 210, 270, 330)), ("na_wired_drum", 168, 36, 5, "core"), ("nb_eagle_perch", 34, 26, 9, "core"), ("sn_rib_bones", 26, 38, 5, "core")],
        bits=[("den_leg_bones", 1)]),
    KILN: dict(
        seed=1575, size=(170, 140), door=STAIR_UP[KILN], start=(20, 7), more_doors=[FAST_EXIT[KILN]],
        rooms={"The Smoke Shaft": room(lobes((22, 14, 18, 12)), "ash", edge=[("tb_cart_charred", 4), ("tb_black_standard", 6)]), "The Branding Pens": room(rect(6, 34, 76, 58, 4), "burnt", edge=[]), "The Brood Cells": room(lobes((122, 40, 22, 14), (142, 24, 14, 11), (146, 52, 14, 11), (158, 38, 11, 11)), "rock", edge=[("mu_qb_egg_nest", 6), ("den_eggshell_pile", 4), ("bbc_obsidian_spikes", 5)]), "The Remaking Kiln": room(lobes((86, 86, 33, 22)), "slag", edge=[]),
               "The Witch's Hollow": room(lobes((28, 110, 21, 15), (16, 122, 12, 9)), "ash", edge=[("tb_ger_black_small", 6), ("nb_felt_rack", 5), ("dw_candle_shrine", 5)]), "The Bargain Hall": room(poly((112, 92), (146, 88), (162, 98), (166, 114), (158, 130), (128, 134), (108, 124), (104, 106)), "rock", edge=_FORGE), "_fire": room(lobes((86, 86, 13, 9)), "lava", **_quiet), "_riv1": room(poly((98, 82), (112, 74), (128, 70), (148, 72), (169, 66), (169, 74), (148, 80), (128, 78), (114, 82), (98, 90)), "lava", **_quiet), "_hoard": room(lobes((142, 104, 13, 8)), "gold", **_quiet),
               "_riv2": room(poly((74, 84), (60, 78), (40, 74), (18, 76), (1, 70), (1, 78), (18, 84), (40, 82), (60, 86), (74, 90)), "lava", **_quiet), "_br1": room(rect(57, 74, 65, 94, 0), "slag", **_quiet), "_br2": room(rect(105, 70, 113, 94, 0), "slag", **_quiet), "_c1": room(lobes((160, 10, 8, 6)), "rock", **_quiet), "_c2": room(lobes((9, 94, 7, 5)), "ash", **_quiet), "_c3": room(lobes((78, 130, 9, 6)), "ash", **_quiet)},
        links=[([(22, 20), (22, 40)], 11, "ash"), ([(72, 46), (106, 42)], 12, "burnt"), ([(58, 54), (74, 72)], 11, "burnt"), ([(118, 50), (104, 74)], 11, "rock"), ([(64, 96), (44, 106)], 11, "slag"), ([(104, 96), (116, 102)], 12, "slag"), ([(44, 114), (78, 118), (110, 116)], 10, "ash"), ([(160, 122), (166, 126)], 7, "rock"), ([(152, 20), (159, 12)], 6, "rock"), ([(16, 104), (10, 95)], 6, "ash"), ([(78, 118), (78, 128)], 6, "ash")],
        solid_floors=("lava",), glows=[("lava", (255, 120, 30), 4.0, .46), ("gold", (255, 200, 90), 2.4, .22)],
        floors={"ash": ("deadwind/ground/dw_ash_floor", .84), "burnt": ("ashenvale/materials/av_scorched", 1.10), "rock": ("deadwind/ground/dw_black_rock", 1.15), "slag": (SK + "ab_slag_stone", .62), "lava": (SK + "ab_molten_crystal", .92), "gold": (SK + "ae_gold_floor", .70)}, walls={"wall": ("deadwind/ground/dw_rock_wall", .80)}, cfg=dict(ao=0.42, lip_col=(0.62, 0.42, 0.30), deep_dark=0.40, foam_col=(255, 200, 120)),
        bosses=[(68, 46, "Pyrestoker Vaegrim"), (156, 40, "Ashmaw the Broodguard"), (86, 72, "The Remade"), (20, 118, "Altani, the Dragon's Voice"), (142, 116, "Ghazrath the Patient")], final="Ghazrath the Patient", chests=[(161, 10), (8, 94), (78, 131)],
        dressing=[*_rows("nb_corral", 9, (22, 42), (42, 54)), ("di_forge_anvil", 58, 39, 5, "core"), ("di_brazier", 12, 40, 4, "core"), ("di_brazier", 12, 54, 4, "core"), ("bbc_chains", 32, 38, 5, "core"), ("bbc_weapon_rack", 58, 55, 4, "core"),
                  # the riders go in on the west side and leave their gear; what's on the east side came out
                  *[("cs_armour_pile", x, y, 4, "core") for x, y in ((58, 80), (60, 98), (68, 102), (62, 74))], ("tb_black_standard", 66, 80, 7, "core"), *[("den_eggshell_pile", x, y, 5, "core") for x, y in ((110, 90), (108, 98), (100, 102))], ("rf_golem_husk", 104, 74, 5, "core"), ("di_blast_furnace", 86, 103, 9, "core"), ("tb_ger_black", 30, 101, 10, "core"), ("dw_ooze_cauldron", 24, 112, 4, "core"), ("mu_qb_egg_nest", 122, 32, 7, "core"),
                  ("dw_many_ribs", 118, 122, 8, "core"), ("bbc_skull_pile", 126, 98, 5, "core"), ("dw_horse_skeleton", 114, 112, 6, "core"), ("dw_horse_skeleton", 132, 128, 6, "core"), ("bbc_idol", 154, 100, 7, "core"), ("tb_black_standard", 128, 92, 8, "core"), ("tb_black_standard", 156, 92, 8, "core"), ("bbc_chest", 138, 101, 4, "core"), ("bbc_chest", 147, 105, 4, "core")],
        bits=[("den_leg_bones", 1), ("den_rock_rubble", 1)]),
}
PACKS = {
    ORDU: [
            (55, [(79, 129, "Tenth Banner Rider"), (85, 129, "Tenth Banner Rider"), (82, 127, "Tenth Banner Felt-Burner")]),
            (55, [(93, 108, "Tenth Banner Bowman"), (97, 108, "Ordu Ash Hound"), (95, 107, "Ordu Ash Hound")]),
            (55, [(62, 110, "Black-Branded Steed"), (66, 113, "Black-Branded Steed"), (58, 113, "Tenth Banner Rider")]),
            (55, [(42, 107, "Black-Branded Steed"), (40, 109, "Tenth Banner Rider"), (44, 105, "Ordu Ash Hound")]),
            (56, [(20, 106, "Black-Branded Steed"), (16, 102, "Tenth Banner Felt-Burner")]),
            (55, [(128, 110, "Tenth Banner Felt-Burner"), (124, 113, "Tenth Banner Rider"), (132, 113, "Tenth Banner Bowman")]),
            (55, [(150, 109, "Tenth Banner Felt-Burner"), (152, 111, "Tenth Banner Felt-Burner"), (148, 107, "Ordu Ash Hound")]),
            (56, [(171, 102, "Tenth Banner Rider"), (173, 106, "Tenth Banner Felt-Burner")]),
            (56, [(46, 73, "Tenth Banner Bowman"), (50, 69, "Tenth Banner Bowman"), (42, 74, "Tenth Banner Rider")]),
            (56, [(68, 74, "Tenth Banner Bowman"), (72, 71, "Ordu Ash Hound"), (64, 71, "Tenth Banner Rider")]),
            (56, [(88, 73, "Tenth Banner Bowman"), (92, 69, "Tenth Banner Bowman"), (84, 74, "Tenth Banner Felt-Burner")]),
            (56, [(125, 74, "Tenth Banner Rider"), (126, 71, "Tenth Banner Bowman"), (121, 71, "Ordu Ash Hound")]),
            (56, [(36, 54, "Ordu Ash Hound"), (32, 50, "Tenth Banner Rider")]),
            (57, [(41, 34, "Tenth Banner Bowman"), (37, 35, "Tenth Banner Felt-Burner"), (42, 32, "Ordu Ash Hound")]),
            (56, [(153, 54, "Tenth Banner Felt-Burner"), (157, 50, "Tenth Banner Rider")]),
            (57, [(146, 39, "Tenth Banner Felt-Burner"), (154, 39, "Tenth Banner Felt-Burner"), (150, 42, "Tenth Banner Rider")]),
            (57, [(75, 32, "Tenth Banner Rider"), (79, 30, "Tenth Banner Rider"), (74, 28, "Tenth Banner Bowman")]),
            (57, [(111, 32, "Tenth Banner Rider"), (110, 28, "Tenth Banner Felt-Burner"), (115, 30, "Tenth Banner Bowman")]),
            (57, [(94, 41, "Tenth Banner Rider"), (92, 40, "Ordu Ash Hound"), (96, 40, "Ordu Ash Hound")]),
    ],
    KILN: [
            (57, [(21, 15, "Half-Remade Rider"), (27, 15, "Half-Remade Rider"), (24, 17, "Kiln Whelp")]),
            (57, [(22, 28, "Kiln Whelp"), (20, 31, "Kiln Whelp"), (24, 31, "Half-Remade Rider")]),
            (57, [(24, 47, "Half-Remade Rider"), (28, 49, "Kiln Dragonspawn")]),
            (57, [(45, 44, "Kiln Dragonspawn"), (47, 49, "Half-Remade Rider"), (40, 51, "Kiln Whelp")]),
            (57, [(59, 45, "Brood Flamecaller"), (57, 51, "Kiln Dragonspawn")]),
            (57, [(91, 44, "Kiln Whelp"), (95, 42, "Kiln Whelp"), (90, 46, "Brood Flamecaller")]),
            (58, [(112, 42, "Clutch Drake"), (117, 46, "Kiln Whelp"), (119, 38, "Brood Flamecaller")]),
            (58, [(140, 26, "Kiln Whelp"), (138, 22, "Kiln Whelp"), (142, 24, "Brood Flamecaller")]),
            (58, [(145, 53, "Clutch Drake"), (143, 55, "Kiln Whelp")]),
            (58, [(63, 88, "Half-Remade Rider"), (67, 84, "Kiln Dragonspawn"), (62, 92, "Half-Remade Rider")]),
            (58, [(107, 83, "Kiln Dragonspawn"), (111, 82, "Brood Flamecaller"), (106, 87, "Half-Remade Rider")]),
            (58, [(83, 102, "Half-Remade Rider"), (89, 102, "Half-Remade Rider"), (86, 103, "Kiln Dragonspawn")]),
            (58, [(46, 104, "Brood Flamecaller"), (42, 108, "Half-Remade Rider")]),
            (58, [(30, 111, "Kiln Dragonspawn"), (26, 105, "Brood Flamecaller")]),
            (58, [(67, 118, "Kiln Dragonspawn"), (73, 116, "Half-Remade Rider")]),
            (58, [(115, 102, "Clutch Drake"), (113, 106, "Brood Flamecaller")]),
            (58, [(127, 115, "Kiln Dragonspawn"), (128, 111, "Clutch Drake"), (123, 110, "Brood Flamecaller")]),
            (58, [(149, 119, "Clutch Drake"), (153, 123, "Kiln Dragonspawn"), (148, 124, "Half-Remade Rider")]),
    ],
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED[_n], desc=DESC[_n], effects=EFFECTS[_n], packs=PACKS[_n])
KIT = CaveKit("black_ordu", PLANS)
SKIPPED = KIT.E.SKIPPED
FLOOR = PLANS
BOSSES = KIT.BOSSES

def build_floor(name):
    zone, b = KIT.build(name)
    return zone, b


def build_all():
    SKIPPED.clear()
    return {f: build_floor(f)[0] for f in FLOORS}


def generate_floor(name):
    return KIT.generate(name)


def _trash(name):
    """The packs as (x, y, creature, level)."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in PLANS[name]["packs"]]


def trash_names():
    return {m for f in FLOORS for p in _trash(f) for (_x, _y, m, _l) in p}


if __name__ == "__main__":
    for n in PLANS:
        z = KIT.generate(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED if k[0] == n])
