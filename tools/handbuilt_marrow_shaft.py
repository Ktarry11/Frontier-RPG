"""
Hand-built THE MARROW SHAFT, levels 26-30: the Rootdark's dungeon, bored up from the Crystal Heart into the island's
marrow (project doc claude/caelora_24_48_brief.md). One map, five bosses.

Kyle, 15 Dec 2026: the Hangfolk are losing "a long war" with the Gnawers, and "caelora will eventually be a full 1 to
60 path so we should ensure proper Dungeons for proper loot". The Gnawers aren't just eating rock. They're chewing UP,
toward the marrow: the crystal at the heart of the island that keeps it in the sky. Eat that and the island falls, and
Lanternhang falls with it. So the dungeon is a climb, south to north, from the mouth of their bore to the marrow itself.

Every room is the shape of what it's for, and none of them is square except the one people built:
    The Gnawed Mouth ...... the bore's mouth off the Crystal Heart, chewed wide
    The Borings ........... west: a cluster of round chambers where the borers start each new tunnel
        1 Tunnelmaster Krrik        the old borer that drives the rest; calls them out of the walls
    The Grit Mill ......... east: a great round chamber where they grind chewed crystal into grit, the grit piled in drifts
        2 The Grindstone            a lump of chewed rock the Gnawers turn like a millstone, and it's grown a will
    The Brood Halls ....... the middle: three linked hollows full of eggs, warm from the crystal
        3 Brood Matron Ssiv         the warren's mother; brood adds, acid
    The Swallowed Post .... north-west: a Hangfolk ward-post the warren swallowed whole, cut square, pillars still up
        4 Warden-Captain Orrin Vale, Broodbound   the wardens' captain, taken alive in the Hollow's fall and kept
    The Shed Hall ......... north-east: where the big ones moult, the old shells piled up; the other way to the top
    The Marrow ............ the top: the island's heart crystal, half eaten
        5 The Marrowmaw             grown fat on the marrow; it's what's been eating the island
    then the fast exit, one way, back out to the Crystal Heart

The halls loop (the Borings and the Grit Mill both reach the Brood Halls; the Swallowed Post and the Shed Hall both
reach the Marrow), so a party can take the bosses in more than one order.

Rebuilt 22 Dec 2026 on tools/cave_kit.py. What you remember: the heart of the island is one enormous crystal, it's the only
light in the place, and there are bites out of it.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (80,149) <-> the Rootdark (108,12)
  FAST_EXIT (158,22) -> the Rootdark, past the Marrowmaw
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "The Marrow Shaft"
BAKED = "assets/tiles/caelora/baked_marrow_shaft"
REGION = "The Rootdark"
DOOR = (80, 149)
FAST_EXIT = (158, 22)
SLUG = {NAME: "marrow_shaft"}
DESC = {NAME: "The Gnawers' bore, chewed up from the Crystal Heart toward the island's marrow: egg halls, a mill for grinding crystal, a ward-post "
              "they swallowed whole, and at the top the heart crystal itself with bites out of it."}
EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.45},
               light={"layer": "light_crystal_cave", "strength": 0.26, "breathe": 0.28},
               particles={"sprites": ["p_mote_arcane"], "count": 5, "size": 0.4, "fall": -4, "wind": 0,
                          "sway": 6, "spin": 0})
DS, CG, SK, UD, GV = "desolace/ground/ds_", "caelora/ground/cs_", "sky/ground/", "underdark/materials/ud_", "glittervein/_materials/"
_quiet = dict(edge=[], bits=[])


def _ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


_CHEW = [("cs_gnawer_burrow", 4), ("cs_gnawed_crystal_boulder", 4), ("cs_gnawed_root", 5), ("ud_stalagmites", 5)]
_EGGS = [("cs_mite_eggs", 4), ("dw_egg_sacs", 4), ("ud_cocooned_shape", 5), ("ud_fungal_shelf", 4)]
PLANS = {
    NAME: dict(
        seed=1261, size=(160, 152), door=DOOR, start=(80, 145), more_doors=[FAST_EXIT],
        rooms={"The Gnawed Mouth": room(lobes((80, 130, 26, 14), (60, 122, 13, 10), (102, 124, 13, 10)), "bored", edge=_CHEW), "The Borings": room(lobes((30, 106, 20, 13), (20, 88, 13, 12), (44, 88, 13, 11)), "chewed", edge=_CHEW), "The Grit Mill": room(lobes((130, 100, 24, 20)), "grit", edge=[("cs_spoil_pile", 5), ("cs_crystal_burst", 5), ("cs_gnawed_crystal_boulder", 5)]),
               "The Brood Halls": room(lobes((80, 84, 26, 15), (58, 74, 13, 10), (103, 74, 13, 10)), "brood", edge=_EGGS), "The Swallowed Post": room(poly((8, 34), (20, 30), (46, 30), (56, 38), (56, 58), (46, 66), (20, 66), (8, 60)), "post", edge=[("dh_weapon_rack", 4), ("cs_torn_standard", 5), ("ud_masonry_rubble", 4)]), "_swallow": room(lobes((8, 48, 7, 9), (32, 66, 9, 6)), "bored", **_quiet),
               "The Shed Hall": room(lobes((136, 58, 19, 13), (146, 46, 10, 9)), "shed", edge=[("dw_shed_skin", 5), ("cs_armour_pile", 5), ("dw_shed_skin", 6)]), "The Marrow": room(lobes((88, 26, 44, 21), (116, 22, 18, 15)), "bored", edge=[("ud_crystal_spire", 7), ("cs_crystal_burst", 5), ("ud_crystal_cyan", 5), ("ud_geode_open", 5)]),
               "_grind": room(lobes((130, 98, 9, 7)), "drift", **_quiet), "_heart": room(lobes((84, 21, 27, 12)), "heart", **_quiet), "_b1": room(lobes((62, 28, 7, 6)), "bored", **_quiet), "_b2": room(lobes((78, 34, 8, 6)), "bored", **_quiet), "_b3": room(lobes((98, 32, 8, 6)), "bored", **_quiet), "_b4": room(lobes((111, 20, 6, 6)), "bored", **_quiet),
               "_c1": room(lobes((10, 130, 7, 6)), "chewed", **_quiet), "_c2": room(lobes((148, 130, 8, 6)), "grit", **_quiet), "_c3": room(lobes((64, 106, 7, 4)), "brood", **_quiet)},
        links=[([(56, 122), (40, 112)], 11, "bored"), ([(106, 122), (120, 112)], 11, "bored"), ([(48, 86), (62, 78)], 10, "chewed"), ([(118, 88), (106, 78)], 10, "grit"), ([(52, 70), (46, 62)], 10, "bored"), ([(110, 70), (124, 62)], 10, "brood"), ([(138, 84), (138, 68)], 10, "grit"), ([(52, 40), (62, 32)], 10, "bored"), ([(134, 50), (118, 32)], 10, "shed"), ([(128, 22), (158, 22)], 7, "bored"), ([(22, 114), (11, 128)], 6, "chewed"), ([(140, 116), (147, 128)], 6, "grit"), ([(70, 96), (65, 105)], 6, "brood")],
        solid_floors=("heart", "drift"), glows=[("heart", (80, 150, 255), 7.0, .36), ("brood", (150, 220, 190), 1.4, .08)],
        floors={"bored": (CG + "bored_rock", .74), "chewed": (CG + "chewed_crystal", .84), "grit": (CG + "crystal_dust", .82), "drift": (CG + "crystal_dust", 1.2), "brood": (UD + "fungal_mat", .84), "post": (CG + "cellar_flags", .80), "shed": (CG + "chitin_litter", .84), "heart": (CG + "sapphire_veins", 1.35)}, walls={"wall": (UD + "rock_wall", .62)}, cfg=dict(ao=0.44, lip_col=(0.60, 0.62, 0.74), deep_dark=0.40, foam_col=(150, 205, 255)),
        bosses=[(28, 100, "Tunnelmaster Krrik"), (130, 110, "The Grindstone"), (80, 82, "Brood Matron Ssiv"), (32, 46, "Warden-Captain Orrin Vale, Broodbound"), (96, 40, "The Marrowmaw")], final="The Marrowmaw", heroic_bosses=[(144, 54, "Elder Skrrath, Half-Moulted")], chests=[(9, 131), (149, 131), (63, 107)],
        dressing=[*_ring("cs_gnawed_crystal_boulder", 5, 130, 98, 13, 11, (200, 340)), ("dw_bone_nest", 80, 74, 8, "core"), *_ring("cs_mite_eggs", 4, 80, 84, 19, 11, (20, 60, 120, 160)), ("cs_chained_gate", 32, 34, 7, "core"), ("ud_statue_armless", 18, 38, 7, "core"), ("ud_statue_armless", 46, 38, 7, "core"), ("ud_arcane_brazier", 24, 54, 4, "core"), ("ud_arcane_brazier", 42, 54, 4, "core"), ("ud_cocooned_shape", 32, 58, 5, "core"),
                  ("dw_shed_skin", 132, 54, 9, "core"), ("dw_shed_skin", 148, 44, 7, "core"), *[("ud_crystal_spire", x, y, h, "wall") for x, y, h in ((74, 18, 12), (88, 15, 13), (101, 20, 10), (66, 21, 8))], ("dw_tunnel_mouth", 18, 82, 7, "core"), ("dw_tunnel_mouth", 46, 82, 7, "core"), ("dw_tunnel_mouth", 20, 98, 6, "core")],
        bits=[("bones_1", 1), ("ud_masonry_rubble", 2), ("cs_mite_eggs", 2)]),
}
PACKS = {
    NAME: [
            (26, [(65, 126, "Shaft Borer"), (69, 124, "Shaft Borer"), (63, 130, "Marrow Mite"), (67, 132, "Marrow Mite")]),
            (26, [(95, 128, "Shaft Drone"), (99, 126, "Shaft Borer"), (97, 132, "Marrow Mite"), (93, 134, "Shaft Borer")]),
            (26, [(44, 107, "Shaft Borer"), (46, 104, "Shaft Borer"), (40, 109, "Grit Hauler"), (38, 104, "Shaft Borer")]),
            (27, [(42, 93, "Shaft Borer"), (46, 89, "Shaft Drone"), (40, 97, "Shaft Borer"), (48, 93, "Marrow Mite"), (44, 88, "Marrow Mite")]),
            (27, [(17, 91, "Shaft Drone"), (15, 87, "Shaft Borer"), (21, 89, "Shaft Borer"), (19, 93, "Marrow Spitter")]),
            (27, [(117, 103, "Grit Hauler"), (121, 105, "Grit Hauler"), (115, 100, "Chewed Shard"), (119, 100, "Chewed Shard")]),
            (27, [(141, 107, "Grit Hauler"), (143, 102, "Chewed Shard"), (139, 110, "Shaft Drone"), (145, 105, "Chewed Shard")]),
            (28, [(138, 90, "Grit Hauler"), (134, 88, "Marrow Spitter"), (142, 88, "Chewed Shard"), (140, 92, "Grit Hauler"), (136, 92, "Chewed Shard")]),
            (28, [(62, 74, "Brood Nurse"), (58, 70, "Brood Nurse"), (56, 76, "Broodling"), (60, 78, "Broodling"), (54, 72, "Broodling")]),
            (28, [(100, 74, "Brood Nurse"), (104, 71, "Brood Nurse"), (102, 76, "Broodling"), (106, 74, "Broodling")]),
            (28, [(67, 93, "Marrow Spitter"), (71, 95, "Brood Nurse"), (65, 90, "Broodling"), (69, 90, "Broodling")]),
            (29, [(96, 91, "Marrow Spitter"), (92, 93, "Brood Nurse"), (98, 88, "Broodling"), (94, 88, "Broodling"), (100, 90, "Crystal-Fed Hulk")]),
            (29, [(19, 57, "Broodbound Warden"), (23, 57, "Shaft Drone"), (21, 59, "Marrow Spitter"), (17, 59, "Shaft Drone")]),
            (29, [(45, 48, "Broodbound Warden"), (49, 46, "Broodbound Warden"), (43, 49, "Crystal-Fed Hulk"), (47, 49, "Marrow Mite")]),
            (29, [(125, 59, "Crystal-Fed Hulk"), (128, 61, "Shaft Drone"), (132, 57, "Marrow Spitter"), (127, 63, "Shaft Drone")]),
            (29, [(143, 47, "Crystal-Fed Hulk"), (147, 49, "Marrow Mite"), (145, 43, "Marrow Mite"), (149, 45, "Shaft Drone")]),
            (30, [(70, 39, "Crystal-Fed Hulk"), (74, 41, "Marrow Spitter"), (68, 35, "Chewed Shard"), (76, 37, "Chewed Shard")]),
            (30, [(116, 28, "Crystal-Fed Hulk"), (120, 25, "Marrow Spitter"), (112, 30, "Marrow Mite"), (118, 32, "Chewed Shard"), (114, 25, "Marrow Mite")]),
    ],
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED, desc=DESC[_n], effects=EFFECTS, packs=PACKS[_n])
KIT = CaveKit("marrow_shaft", PLANS)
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


def trash_names():
    return {m for p in trash() for (_x, _y, m, _l) in p}


if __name__ == "__main__":
    for n in PLANS:
        z = KIT.generate(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED if k[0] == n])
