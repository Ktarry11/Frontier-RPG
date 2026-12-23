"""
Hand-built STROMGARDE KEEP: the Arathor capital, fallen. Grevan the Gatekeeper, Sister Mollis, Lord Falconcrest and the Vault-Thing.

Kyle, 1 Nov 2026: "We can turn stormgarde into a dungeon technically." It's a city and not a warren: squared masonry, a breached wall into the
Outer Ward, and everything past that through one gate at a time, the Barbican, the Inner Ward, the Keep Stair and the Throne Room. The Syndicate
are squatters and haven't mended anything. The last room is the Undercroft, because what they came for was never the throne. All of that's as it
was; the floor had been one flat slab of blue stone. Rebuilt 22 Dec 2026 on tools/cave_kit.py.

What you remember: it's a meadow. The city's got flowers growing down its streets, and there's one muddy track through the middle of them that
goes through the walls instead of the gates.

HARD CONTRACTS (world/portal_manager.py)
  (84,144) <-> Arathi West (36,140), the ruined archway in the keep's south wall.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "Stromgarde Keep"
REGION = "Arathi West"
BAKED = "assets/tiles/stromgarde_keep/baked"
PORTAL = (84, 144)
SLUG = {NAME: "stromgarde_keep"}
DESC = {NAME: "The Arathor capital, fallen, and gone to meadow. Half of it has no roof and there are flowers in the streets. The Syndicate have worn a "
              "muddy track straight through the walls to the one part they wanted, and it isn't the throne."}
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


KS, MG = "durotar_caves/materials/", "moonglade/ground/mg_"
_SQUAT = [("vot_crate_stack", 4), ("dh_weapon_rack", 4), ("dh_barrels", 4), ("tiragarde_rubble_pile", 4)]
_RUIN = [("tiragarde_rubble_pile", 4), ("tiragarde_ruined_wall_section", 6), ("cs_salvaged_blocks", 4), ("tiragarde_tower_collapsed", 7)]
_WARDS = {"The Breach": (72, 132, 98, 147), "The Outer Ward": (44, 92, 146, 126), "The Barbican": (62, 71, 108, 86), "The Inner Ward": (36, 38, 134, 64), "The Chapel of the Three": (6, 44, 28, 80), "The Old Armoury": (142, 44, 165, 80), "The Throne Room": (48, 4, 122, 20)}
_FLOOR = {"The Chapel of the Three": "flag", "The Old Armoury": "flag", "The Throne Room": "flag", "The Barbican": "flag"}
PLANS = {
    NAME: dict(
        seed=1311, size=(170, 150), start=(84, 139),
        rooms={"_under_a_hill": room(rect(1, 1, 168, 148, 6), "hill", **_quiet), **{f"_under_b{i}": room(rect(x0 - 4, y0 - 3, x1 + 4, y1 + 3, 2), "wallstone", **_quiet) for i, (x0, y0, x1, y1) in enumerate(_WARDS.values())}, **{n: room(rect(*r, 1), _FLOOR.get(n, "meadow"), edge=(_RUIN if n in ("The Outer Ward", "The Inner Ward") else _SQUAT if n == "The Old Armoury" else [])) for n, r in _WARDS.items()}, "The Undercroft": room(lobes((20, 122, 17, 13), (12, 134, 10, 8), (30, 132, 10, 8)), "crypt", edge=[("dw_ossuary", 5), ("dw_open_grave", 5), ("sm_sarcophagus", 5)]),
               # what's left of the streets
               "_p1": room(poly((50, 96), (74, 94), (80, 104), (66, 118), (50, 116)), "flag", **_quiet), "_p2": room(poly((104, 98), (138, 96), (142, 110), (126, 120), (108, 114)), "flag", **_quiet), "_p3": room(poly((42, 42), (66, 41), (72, 52), (56, 60), (42, 58)), "flag", **_quiet), "_p4": room(poly((98, 44), (128, 42), (130, 58), (110, 61), (100, 54)), "flag", **_quiet),
               # the Syndicate's track, straight through
               "_t1": room(_line(84, 147, 88, 108, 6), "track", **_quiet), "_t2": room(_line(88, 110, 84, 76, 6), "track", **_quiet), "_t3": room(_line(84, 80, 86, 50, 6), "track", **_quiet), "_t4": room(_line(86, 52, 85, 26, 6), "track", **_quiet), "_t5": room(_line(86, 110, 40, 120, 6), "track", **_quiet), "_run": room(rect(82, 6, 88, 19, 0), "carpet", **_quiet), "_c1": room(rect(150, 90, 161, 99, 1), "flag", **_quiet), "_c2": room(rect(130, 8, 141, 16, 1), "flag", **_quiet)},
        links=[([(85, 138), (87, 120)], 13, "meadow"), ([(86, 98), (85, 82)], 12, "flag"), ([(84, 76), (85, 58)], 12, "flag"), ([(40, 52), (24, 56)], 9, "flag"), ([(130, 52), (146, 56)], 9, "flag"), ([(85, 42), (85, 16)], 12, "flag"), ([(48, 116), (32, 122)], 11, "track"), ([(16, 76), (18, 112)], 8, "crypt"), ([(154, 76), (155, 92)], 7, "flag"), ([(118, 12), (134, 12)], 6, "flag")],
        solid_floors=("hill", "wallstone"), hide_in=("wallstone",), glows=[("crypt", (120, 150, 200), 1.4, .06)],
        floors={"hill": (MG + "grass_long", .64), "wallstone": (KS + "strat_wall_dgsl", .84), "meadow": (MG + "wildflowers", 1.20), "flag": (KS + "scholo_crypt_dgsl", 1.0), "track": ("feralas/ground/fe_mud_trail", .92), "crypt": (KS + "strat_wall_dgsl", .56), "carpet": ("frontier_town/interiors/floor_carpet_red", .60)}, walls={"wall": (KS + "scholo_wall_dgsl", .66)}, cfg=dict(ao=0.34, lip_col=(0.72, 0.72, 0.60), deep_dark=0.44, foam_col=(120, 130, 90)),
        bosses=[(85, 78, "Grevan the Gatekeeper"), (17, 58, "Sister Mollis"), (85, 11, "Lord Falconcrest"), (18, 126, "The Vault-Thing")], final="Lord Falconcrest",
        dressing=[("hg_throne", 85, 7, 7, "core"), *_rows("tiragarde_banner_pole", 7, (70, 100), (8,)), *_rows("sm_stone_column", 7, (58, 112), (9, 17)), *_rows("sm_pew", 4, (12, 22), (66, 71, 76)), ("sm_altar", 17, 48, 6, "core"), ("sm_saint_statue", 10, 50, 7, "core"), ("sm_saint_statue", 24, 50, 7, "core"), ("dh_camp_hearth", 72, 104, 5, "core"), ("dh_camp_hearth", 114, 110, 5, "core"), ("vot_broken_cart", 100, 122, 5, "core"), ("fw_half_cleansed_tree", 58, 106, 11, "core"), ("br_green_oak", 122, 54, 10, "core"), ("br_green_oak", 48, 54, 9, "core"), ("cs_guardian_statue", 70, 46, 8, "core"), ("dw_rotted_angel", 100, 46, 7, "core"), *_rows("vot_palisade", 5, (72, 98), (82,)), ("ab_war_table", 154, 56, 5, "core"), ("dw_black_well", 104, 100, 5, "core"), ("ab_vault_door", 20, 113, 6, "core"),
                  *[(n, x, y, h, "wall") for n, x, y, h in (("br_green_oak", 24, 96, 9), ("br_green_oak", 156, 114, 10), ("br_green_oak", 22, 24, 10), ("br_green_oak", 152, 26, 10), ("br_green_oak", 58, 138, 9), ("br_green_oak", 118, 138, 9), ("tiragarde_tower_intact", 36, 30, 11), ("tiragarde_tower_collapsed", 136, 30, 10))]],
        bits=[("mg_lupins", 2), ("sk_wind_tuft", 1)]),
}

CHESTS = [(155, 94), (135, 12), (119, 5), (49, 6), (107, 39), (144, 45), (164, 55), (7, 46), (6, 118), (80, 92)]
PACKS = [        # (level, [(x, y, who[, a level of their own])])
        (None, [(94, 111, "Syndicate Shadowmage"), (92, 111, "Syndicate Watchman", 31), (94, 109, "Syndicate Footpad"), (94, 113, "Syndicate Footpad", 31), (96, 111, "Syndicate Watchman")]),
        (None, [(118, 103, "Syndicate Watchman"), (116, 103, "Syndicate Footpad"), (118, 101, "Syndicate Watchman"), (118, 105, "Syndicate Footpad", 31), (120, 103, "Syndicate Shadowmage")]),
        (32, [(66, 110, "Syndicate Footpad"), (64, 110, "Syndicate Shadowmage"), (66, 108, "Syndicate Shadowmage"), (66, 112, "Syndicate Footpad"), (68, 111, "Syndicate Watchman")]),
        (31, [(135, 117, "Syndicate Watchman"), (133, 117, "Syndicate Footpad", 32), (135, 115, "Syndicate Footpad", 32), (135, 119, "Syndicate Footpad"), (137, 117, "Syndicate Footpad")]),
        (33, [(102, 76, "Syndicate Watchman", 32), (100, 76, "Syndicate Footpad", 32), (102, 74, "Syndicate Watchman"), (102, 78, "Syndicate Watchman"), (104, 76, "Syndicate Shadowmage")]),
        (32, [(30, 121, "Syndicate Footpad"), (29, 121, "Syndicate Watchman", None), (30, 119, "Cursed Vaultkeeper", 34), (30, 123, "Syndicate Watchman")]),
        (34, [(35, 134, "Syndicate Footpad", 32), (33, 134, "Cursed Vaultkeeper"), (35, 132, "Cursed Vaultkeeper"), (34, 136, "Cursed Vaultkeeper")]),
        (33, [(85, 38, "Syndicate Footpad"), (83, 38, "Syndicate Footpad"), (85, 36, "Syndicate Watchman"), (85, 40, "Syndicate Shadowmage", None), (87, 38, "Syndicate Watchman", None)]),
        (33, [(57, 49, "Syndicate Shadowmage"), (55, 49, "Syndicate Watchman"), (57, 47, "Syndicate Watchman"), (57, 51, "Syndicate Shadowmage"), (59, 49, "Syndicate Footpad")]),
        (None, [(26, 55, "Syndicate Footpad"), (26, 54, "Cursed Vaultkeeper"), (28, 55, "Syndicate Footpad"), (27, 57, "Syndicate Footpad"), (28, 54, "Cursed Vaultkeeper", 34)]),
        (34, [(64, 13, "Syndicate Shadowmage"), (62, 13, "Syndicate Watchman"), (64, 11, "Syndicate Footpad"), (64, 15, "Syndicate Footpad", None), (66, 13, "Syndicate Watchman", None)]),
        (34, [(103, 14, "Syndicate Watchman"), (103, 16, "Syndicate Shadowmage"), (105, 14, "Syndicate Footpad", None), (104, 12, "Syndicate Footpad")]),
        (None, [(16, 80, "Syndicate Footpad"), (14, 80, "Syndicate Footpad"), (16, 78, "Cursed Vaultkeeper"), (16, 82, "Syndicate Watchman"), (18, 80, "Syndicate Shadowmage")]),
        (33, [(16, 68, "Syndicate Footpad"), (14, 68, "Syndicate Shadowmage"), (16, 66, "Syndicate Footpad"), (16, 70, "Syndicate Watchman"), (18, 68, "Syndicate Shadowmage")]),
]
PLANS[NAME].update(region=REGION, slug=SLUG[NAME], baked=BAKED, desc=DESC[NAME], effects=EFFECTS, packs=PACKS, chests=CHESTS, fixed_spawns=True,
                   door=PORTAL, size=(170, 150))
KIT = CaveKit("stromgarde_keep", PLANS)
SKIPPED = KIT.E.SKIPPED


def build(name=NAME):
    return KIT.build(name)


def generate_stromgarde_keep():
    return KIT.generate(NAME)


if __name__ == "__main__":
    z = generate_stromgarde_keep()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(getattr(z, "trash_spawns", None) or []), "| skipped", [k[1:] for k in SKIPPED])
