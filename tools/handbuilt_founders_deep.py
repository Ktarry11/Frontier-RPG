"""
Hand-built THE FOUNDERS' DEEP, levels 21-25: the Crownlands' dungeon, under the Founders' Isles (project doc
claude/caelora_24_48_brief.md, "Dungeons on the full 1-60 path"). One map, five bosses and one heroic-only.

Kyle, 17 Dec 2026: "Make the Dungeons fun, memorable, not boring tank and spanks", and "heroics continue mechanisms of
regular dungeon but an extra boss or two in Dungeons and old bosses have stronger + new mechanics". The theme is the
place and the story; every boss asks for something different (combat/encounters/founders_deep.py).

The founders of Aurelion's great houses were laid to rest under their monuments with their house regalia, and in the
deepest chapel lies the Founders' Charter, the compact the houses' council still sits under. The Lord-Warden's
archivists are digging for it, to rewrite what the houses are owed, and the digging has woken the guardians the
founders were buried with.

A CROSS, the only cruciform plan on the route: the Ascendancy's dig breaks into the foot of a long nave, a transept
crosses it, a chapel stands at each arm, two side chapels open off the nave, and the apse at its head holds the
Charter.
    The Dig ................ the south: the Ascendancy's excavation trench, where they broke through
    The Nave ............... the long hall, the founders' guard lining it
        1 Excavation-Master Dorran Teague   runs the dig for the Lord-Warden, with his crypt hounds
    The Herald's Chapel .... the west arm of the transept
        2 The Bound Herald                   who proclaimed the founders' charges, and still does
    The Bearers' Chapel .... the east arm of the transept
        3 The Pallbearers                    four bearers who never set the bier down
    The Vigil Chapel ....... off the nave's west side
        4 Lady Ermina Vael                   the founder who keeps a vigil for the others
    The Ossuary ............ off the nave's east side (heroic only)
        The Sexton                           who buries the living with the dead
    The Apse ............... the north: the Charter's chapel, octagonal, under the founders' dome
        5 Founder Casimir Ardenne            House Ardenne's founder, risen to keep the Charter where it lies
    then the fast exit, one way, up the apse's stair and back out onto the Founders' Isles

Rebuilt 22 Dec 2026 on tools/cave_kit.py. What you remember: it's one great cross, and down the whole length of the nave every founder's
statue stands guard over its own tomb. The tombs at the door end are open.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (76,129) <-> the Crownlands, the Ascendancy's dig on the Founders' Isles
  FAST_EXIT (76,0) -> the Crownlands, past Founder Casimir Ardenne
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "The Founders' Deep"
BAKED = "assets/tiles/sky/baked_founders_deep"
REGION = "The Crownlands"
DOOR = (76, 129)
FAST_EXIT = (76, 0)
SLUG = {NAME: "founders_deep"}
DESC = {NAME: "The burial church of Aurelion's founders, laid out as one great cross under the Founders' Isles. The Ascendancy's dig has broken in "
              "through the foot of the nave, and past the crossing the founders are still in their tombs."}
EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.42},
               light={"layer": "light_crystal_cave", "strength": 0.18, "breathe": 0.2},
               particles={"sprites": ["p_mote_holy", "p_dust_puff"], "count": 4, "size": 0.3, "fall": 1, "wind": 0,
                          "sway": 4, "spin": 0})
DS, CG, SK, UD, GV = "desolace/ground/ds_", "caelora/ground/cs_", "sky/ground/", "underdark/materials/ud_", "glittervein/_materials/"
_quiet = dict(edge=[], bits=[])


def _ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


#: the tombs down the nave, a statue at the head of each; the dig's got the ones at the door end open
_TOMBS = [(y, x) for y in (44, 76, 92) for x in (63, 89)]
PLANS = {
    NAME: dict(
        seed=1211, size=(152, 130), door=DOOR, start=(76, 125), more_doors=[FAST_EXIT],
        rooms={"The Dig": room(lobes((76, 116, 24, 12), (56, 112, 12, 9), (98, 113, 12, 9)), "earth", edge=[("ae_rubble", 5), ("az_dig_cart", 4), ("az_relic_crate", 4), ("cs_salvaged_blocks", 5)]), "The Nave": room(rect(58, 32, 94, 106, 0), "stone", edge=[]), "The Transept": room(rect(18, 48, 134, 68, 0), "stone", edge=[]),
               "The Herald's Chapel": room(poly((4, 48), (10, 42), (22, 42), (26, 50), (26, 66), (22, 74), (10, 74), (4, 68)), "marble", edge=[]), "The Bearers' Chapel": room(poly((130, 42), (142, 42), (149, 49), (149, 67), (142, 74), (130, 74), (124, 66), (124, 50)), "marble", edge=[]), "The Vigil Chapel": room(rect(26, 78, 50, 100, 4), "marble", edge=[]), "The Ossuary": room(rect(102, 78, 128, 100, 2), "earth", edge=[("dw_ossuary", 5), ("dw_ossuary", 5), ("uc_bone_heap", 3)]),
               "The Apse": room(poly((62, 3), (90, 3), (102, 12), (106, 24), (100, 34), (90, 40), (62, 40), (52, 34), (46, 24), (50, 12)), "marble", edge=[]), "_run": room(rect(73, 30, 79, 100, 0), "carpet", **_quiet), "_run2": room(rect(24, 56, 128, 60, 0), "carpet", **_quiet), "_cross": room(poly((76, 49), (85, 58), (76, 67), (67, 58)), "gold", **_quiet), "_dais": room(lobes((76, 18, 14, 9)), "gold", **_quiet), "_hole": room(lobes((76, 104, 13, 6), (66, 100, 6, 4)), "earth", **_quiet),
               "_c1": room(rect(6, 106, 17, 114, 2), "earth", **_quiet), "_c2": room(rect(130, 14, 142, 23, 2), "stone", **_quiet), "_c3": room(rect(126, 108, 137, 116, 2), "earth", **_quiet)},
        links=[([(62, 89), (46, 89)], 8, "stone"), ([(90, 89), (106, 89)], 8, "stone"), ([(76, 8), (76, 0)], 7, "marble"), ([(48, 110), (12, 110)], 6, "earth"), ([(100, 20), (134, 18)], 5, "stone"), ([(118, 96), (131, 111)], 5, "earth")],
        glows=[("gold", (255, 225, 160), 3.0, .16)],
        floors={"stone": (CG + "vault_floor", .80), "marble": (CG + "silver_marble", .74), "earth": (DS + "grey_pebbles", .84), "carpet": (CG + "blue_slate", .92), "gold": (SK + "ae_palace_marble", .92)}, walls={"wall": (CG + "wall_marble_gold", .48)}, cfg=dict(ao=0.40, lip_col=(0.80, 0.74, 0.60), deep_dark=0.42),
        bosses=[(76, 84, "Excavation-Master Dorran Teague"), (14, 58, "The Bound Herald"), (138, 58, "The Pallbearers"), (38, 90, "Lady Ermina Vael"), (76, 24, "Founder Casimir Ardenne")], final="Founder Casimir Ardenne", heroic_bosses=[(115, 90, "The Sexton")], chests=[(11, 111), (136, 19), (131, 113)],
        dressing=[*[("sm_sarcophagus", x, y, 5, "core") for y, x in _TOMBS], *[("cs_guardian_statue", x, y - 4, 7, "core") for y, x in _TOMBS], ("dw_open_grave", 63, 101, 5, "core"), ("dw_open_grave", 90, 102, 5, "core"), ("az_dig_scaffold", 62, 112, 7, "core"), ("az_dig_scaffold", 92, 114, 7, "core"), ("ae_soldier_tent", 52, 113, 6, "core"), ("ae_soldier_tent", 102, 113, 6, "core"), ("cs_lift_pulley", 84, 108, 5, "core"),
                  *_rows("cs_guardian_statue", 7, (34, 48, 104, 118), (51,)), *_rows("sm_sarcophagus", 5, (34, 48, 104, 118), (65,)), *_rows("ae_candelabra", 4, (62, 90), (52, 65)), ("kh_face_monolith", 8, 48, 7, "core"), ("ae_crystal_memorial", 14, 48, 6, "core"), *_rows("cs_banner_pole", 6, (8, 22), (68,)), ("sm_sarcophagus", 138, 50, 6, "core"), *_rows("ae_colossus", 8, (131, 145), (48, 68)),
                  *_ring("dh_memorial_stone", 4, 38, 88, 9, 7, (200, 250, 290, 340)), ("ae_crystal_memorial", 38, 83, 5, "core"), ("dw_body_sacks", 122, 84, 4, "core"), ("ab_vault_door", 115, 81, 5, "core"), ("ae_crystal_tree", 76, 11, 10, "core"), *_ring("ae_winged_guardian", 8, 76, 21, 24, 14, (0, 40, 140, 180, 220, 320)), ("cs_glowing_book", 76, 17, 4, "core")]),
}
PACKS = {
    NAME: [
            (21, [(60, 117, "Ascendancy Digger"), (62, 116, "Ascendancy Digger"), (65, 117, "Ascendancy Archivist"), (61, 118, "Crypt Hound")]),
            (21, [(91, 114, "Ascendancy Digger"), (95, 116, "Ascendancy Archivist"), (93, 120, "Crypt Hound"), (89, 122, "Ascendancy Digger")]),
            (22, [(73, 95, "Founders' Guard"), (79, 95, "Founders' Guard"), (77, 91, "Restless Shade"), (75, 99, "Ascendancy Digger")]),
            (22, [(72, 71, "Ascendancy Archivist"), (80, 71, "Ascendancy Digger"), (76, 69, "Crypt Hound"), (78, 75, "Crypt Hound"), (74, 75, "Ascendancy Digger")]),
            (22, [(34, 57, "Founders' Guard"), (38, 60, "Restless Shade"), (32, 60, "Marble Sentinel"), (40, 55, "Restless Shade")]),
            (23, [(52, 56, "Marble Sentinel"), (56, 59, "Founders' Guard"), (58, 54, "Restless Shade"), (50, 59, "Founders' Guard"), (54, 61, "Restless Shade")]),
            (23, [(96, 57, "Marble Sentinel"), (100, 60, "Founders' Guard"), (102, 55, "Restless Shade"), (94, 60, "Restless Shade")]),
            (23, [(114, 57, "Founders' Guard"), (118, 61, "Marble Sentinel"), (120, 55, "Restless Shade"), (112, 63, "Founders' Guard"), (116, 54, "Restless Shade")]),
            (24, [(73, 42, "Founders' Guard"), (80, 42, "Marble Sentinel"), (76, 39, "Restless Shade"), (75, 44, "Ascendancy Archivist")]),
            (25, [(72, 37, "Founders' Guard"), (80, 37, "Founders' Guard"), (73, 35, "Restless Shade"), (79, 35, "Restless Shade"), (76, 37, "Marble Sentinel")]),
    ],
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED, desc=DESC[_n], effects=EFFECTS, packs=PACKS[_n])
KIT = CaveKit("founders_deep", PLANS)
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
