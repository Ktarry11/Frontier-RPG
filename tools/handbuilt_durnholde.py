"""
Hand-built DURNHOLDE KEEP: the Syndicate's stronghold in Eastern Hillsbrad, 26-30. Sergeant-at-Arms Varth 27, Houndmaster Sable 28, Magister
Yvaine 28, the Turnkey 29 and Baron Aliden Perenolde 30.

THE BROKEN RING, as it's always been: you come in under the Gatehouse on to the bailey walk, which runs right round the keep with a tower at each
corner. The keep's own gate fell in, so you walk the ring either way to one of two breaches, and inside is the Lord's Hall with the Undercroft
behind it. The ring had been six tiles wide in bare blue stone with nothing between it and the keep. Rebuilt 22 Dec 2026 on tools/cave_kit.py.

What you remember: the moat. It's between you and the keep the whole way round, black and dead still, and both ways over it are where a wall
fell in.

HARD CONTRACTS (world/portal_manager.py)
  portal (70,112) <-> Eastern Hillsbrad (109,74); you arrive two north of it.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "Durnholde Keep"
REGION = "Eastern Hillsbrad"
BAKED = "assets/tiles/durnholde_keep/baked"
PORTAL = (70, 112)
SLUG = {NAME: "durnholde_keep"}
DESC = {NAME: "A curtain wall round a dead keep, and a moat between the two that nobody has looked in the bottom of for years. The Syndicate hold the "
              "walls. Something else has the undercroft."}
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
_YARD = [("vot_crate_stack", 4), ("dh_weapon_rack", 4), ("dh_barrels", 4)]
_TOWERS = {"The Armoury": (18, 16), "The Watch Tower": (122, 16), "The Magister's Tower": (18, 92), "The Kennels": (122, 92)}
_OCT = lambda x, y, r: poly((x - r, y - r * .5), (x - r * .5, y - r), (x + r * .5, y - r), (x + r, y - r * .5), (x + r, y + r * .5), (x + r * .5, y + r), (x - r * .5, y + r), (x - r, y + r * .5))
PLANS = {
    NAME: dict(
        seed=1261, size=(140, 120), start=(70, 107),
        rooms={"_under_a_hill": room(rect(1, 1, 138, 118, 6), "hill", **_quiet), "_under_b0": room(rect(10, 8, 130, 102, 2), "wallstone", **_quiet), **{f"_under_b{i + 1}": room(_OCT(x, y, 18), "wallstone", **_quiet) for i, (x, y) in enumerate(_TOWERS.values())}, "_under_b5": room(rect(55, 96, 85, 116, 2), "wallstone", **_quiet), "_under_c_ring": room(rect(14, 12, 126, 98, 2), "cobble", **_quiet), "_under_d_moat": room(rect(30, 26, 110, 84, 4), "moat", **_quiet), "_under_e_wall": room(rect(38, 32, 102, 78, 2), "wallstone", **_quiet),
               "The Gatehouse": room(rect(59, 99, 81, 113, 1), "flag", edge=[]), **{n: room(_OCT(x, y, 14), ("boards" if n != "The Kennels" else "straw"), edge=e) for (n, (x, y)), e in zip(_TOWERS.items(), (_YARD, [("ab_lance_rack", 4), ("bs_crate_stack", 4)], [("sm_bookshelf", 5), ("scholo_desk", 4)], [("hg_kennel", 4), ("den_leg_bones", 3), ("kennel_cage_worg", 4)]))},
               "The Undercroft": room(rect(56, 35, 84, 43, 1), "crypt", edge=[]), "The Lord's Hall": room(rect(50, 47, 90, 61, 1), "boards", edge=[]), "The Inner Keep": room(rect(43, 65, 97, 75, 1), "flag", edge=[]), "_w": room(rect(43, 48, 48, 72, 0), "flag", **_quiet), "_e": room(rect(92, 48, 97, 72, 0), "flag", **_quiet), "_run": room(rect(67, 48, 73, 75, 0), "carpet", **_quiet), "_brw": room(poly((22, 56), (32, 54), (46, 57), (46, 65), (32, 66), (22, 64)), "rubble", **_quiet), "_bre": room(poly((94, 57), (108, 54), (118, 56), (118, 64), (108, 66), (94, 65)), "rubble", **_quiet)},
        links=[([(70, 100), (70, 94)], 13, "cobble"), ([(18, 28), (20, 40)], 9, "cobble"), ([(122, 28), (120, 40)], 9, "cobble"), ([(18, 80), (20, 70)], 9, "cobble"), ([(122, 80), (120, 70)], 9, "cobble"), ([(30, 18), (44, 19)], 9, "cobble"), ([(110, 18), (96, 19)], 9, "cobble"), ([(30, 91), (44, 91)], 9, "cobble"), ([(110, 91), (96, 91)], 9, "cobble"), ([(70, 60), (70, 68)], 9, "flag"), ([(70, 48), (70, 40)], 8, "crypt"), ([(46, 54), (54, 54)], 7, "flag"), ([(94, 54), (86, 54)], 7, "flag")],
        solid_floors=("hill", "wallstone", "moat"), hide_in=("wallstone",), glows=[("crypt", (110, 160, 200), 1.6, .10)],
        floors={"hill": (MG + "grass_long", .42), "wallstone": (KS + "strat_wall_dgsl", .72), "cobble": (KS + "strat_market_dgsl", .92), "moat": (MG + "lake_deepest", .40), "flag": (KS + "scholo_crypt_dgsl", .92), "boards": (KS + "mh_library_dgsl", .84), "straw": (KS + "mh_kennel_dgsl", .62), "crypt": (KS + "strat_wall_dgsl", .48), "carpet": ("frontier_town/interiors/floor_carpet_red", .60), "rubble": ("feralas/ground/fe_granite", .74)}, walls={"wall": (KS + "scholo_wall_dgsl", .60)}, cfg=dict(ao=0.36, lip_col=(0.66, 0.66, 0.58), deep_dark=0.42, foam_col=(70, 85, 100)),
        bosses=[(70, 104, "Sergeant-at-Arms Varth"), (122, 92, "Houndmaster Sable"), (18, 92, "Magister Yvaine"), (70, 39, "The Turnkey"), (70, 53, "Baron Aliden Perenolde")], final="Baron Aliden Perenolde",
        dressing=[*_rows("uc_portcullis", 6, (62, 78), (101,)), ("hg_throne", 60, 50, 6, "core"), *_rows("hg_banner", 5, (54, 86), (49,)), ("ab_banquet_table", 82, 56, 5, "core"), *_rows("sm_stone_column", 6, (48, 92), (67, 74)), ("rf_prison_cage", 60, 37, 4, "core"), ("rf_prison_cage", 80, 37, 4, "core"), ("sm_altar", 18, 84, 4, "core"), ("dw_containment_spire", 26, 90, 6, "core"), ("dh_camp_hearth", 22, 46, 5, "core"), ("dh_camp_hearth", 118, 46, 5, "core"), ("dw_black_well", 86, 19, 5, "core"), ("vot_broken_cart", 56, 90, 5, "core"), ("dh_training_dummy", 100, 90, 4, "core"), ("dh_training_dummy", 40, 18, 4, "core"), ("ab_war_table", 122, 14, 4, "core"), ("dw_iron_lamp", 56, 19, 5, "core"), ("dw_iron_lamp", 84, 91, 5, "core"),
                  *[(n, x, y, h, "wall") for n, x, y, h in (("mg_lily_cluster", 60, 29, 3), ("mg_reed_bed", 34, 40, 4), ("mg_reed_bed", 106, 74, 4), ("vot_fallen_log", 80, 81, 3), ("mg_lily_cluster", 34, 78, 3), ("tiragarde_rubble_pile", 35, 52, 4), ("tiragarde_rubble_pile", 105, 69, 4))]],
        bits=[]),
}

CHESTS = [(25, 28), (57, 37), (31, 13), (125, 3), (93, 74), (83, 66), (134, 97)]
PACKS = [        # (level, [(x, y, who[, a level of their own])])
        (26, [(61, 107, "Durnholde Watchman"), (61, 105, "Durnholde Watchman", 27), (61, 109, "Syndicate Bandit"), (62, 107, "Durnholde Hound")]),
        (26, [(79, 104, "Durnholde Watchman"), (77, 104, "Syndicate Spellbinder"), (79, 105, "Syndicate Bandit"), (81, 104, "Syndicate Bandit")]),
        (26, [(120, 79, "Keep Revenant", 27), (118, 79, "Durnholde Hound"), (120, 77, "Durnholde Hound")]),
        (27, [(22, 78, "Syndicate Spellbinder"), (22, 76, "Syndicate Bandit"), (22, 80, "Syndicate Bandit"), (23, 78, "Syndicate Spellbinder")]),
        (27, [(108, 94, "Durnholde Watchman"), (107, 94, "Durnholde Watchman", 28), (108, 92, "Durnholde Hound"), (108, 96, "Syndicate Bandit")]),
        (27, [(109, 88, "Durnholde Hound"), (108, 88, "Durnholde Hound"), (109, 86, "Syndicate Bandit"), (109, 90, "Durnholde Watchman")]),
        (28, [(70, 68, "Durnholde Watchman"), (69, 68, "Durnholde Hound"), (70, 66, "Syndicate Bandit"), (70, 70, "Syndicate Spellbinder", 27)]),
        (28, [(51, 70, "Durnholde Hound"), (50, 70, "Syndicate Spellbinder"), (51, 68, "Durnholde Watchman"), (51, 72, "Durnholde Watchman")]),
        (28, [(88, 54, "Syndicate Spellbinder"), (87, 54, "Syndicate Spellbinder"), (88, 52, "Syndicate Bandit", 29), (88, 56, "Durnholde Watchman", 29)]),
        (29, [(56, 55, "Keep Revenant"), (54, 55, "Syndicate Spellbinder"), (56, 53, "Keep Revenant")]),
        (27, [(15, 12, "Syndicate Bandit"), (13, 12, "Syndicate Spellbinder", 26), (15, 11, "Syndicate Spellbinder"), (17, 12, "Durnholde Watchman")]),
        (29, [(79, 41, "Keep Revenant"), (77, 41, "Keep Revenant"), (79, 39, "Keep Revenant")]),
        (29, [(63, 40, "Keep Revenant"), (61, 40, "Keep Revenant")]),
        (27, [(108, 18, "Keep Revenant"), (106, 18, "Syndicate Bandit"), (108, 17, "Syndicate Bandit", 28), (110, 18, "Durnholde Watchman")]),
]
PLANS[NAME].update(region=REGION, slug=SLUG[NAME], baked=BAKED, desc=DESC[NAME], effects=EFFECTS, packs=PACKS, chests=CHESTS, fixed_spawns=True,
                   door=PORTAL, size=(140, 120))
KIT = CaveKit("durnholde", PLANS)
SKIPPED = KIT.E.SKIPPED


def build(name=NAME):
    return KIT.build(name)


def generate_durnholde_keep():
    return KIT.generate(NAME)


if __name__ == "__main__":
    z = generate_durnholde_keep()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(getattr(z, "trash_spawns", None) or []), "| skipped", [k[1:] for k in SKIPPED])
