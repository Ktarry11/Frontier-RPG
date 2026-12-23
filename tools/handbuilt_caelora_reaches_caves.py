"""
Hand-built underground of the Shattered Reaches (docs/shattered_reaches_brief.md): Kyle, 28 Nov 2026, "One cave + 5-player dungeon", "Under a
fallen island", "Something below the cloud", then "10-12 works bro... 5 bosses".

  THE SEVERED VEIN   off the Pylon Fields (122,110), 8-9, a cave: tools/handbuilt_severed_vein.py.

  THE HANGING DEEP   off the Tether (134,162), 10-12, a 5-player dungeon: Foreman Corvin Ash in Veyl's Tilted Square, Old Galewing in the Bell
                     Rookery, the Anchor-Warden in the Root Halls, Brood-Mother Skarn in the Gnawed Vein, and the Underjaw at the Anchor Heart. The
                     Long Chain runs up the east side from the Heart to the Rookery: the way back up, and a way past the middle for a party that
                     wants it (Kyle: "if people want to skip bosses they can").

Rebuilt 22 Dec 2026 on tools/cave_kit.py, with the same rooms and the same ways between them.

What you remember: you're underneath an island. There's cloud below you and cloud all round, and the only thing to walk on is its roots.

HARD CONTRACTS (world/portal_manager.py)
  the Severed Vein (64,133) <-> the Shattered Reaches (122,110)
  the Hanging Deep (90,3) <-> the Shattered Reaches (134,162); FAST_EXIT (128,146) -> the Tether, past the Underjaw
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

from tools.handbuilt_severed_vein import (  # noqa: F401  (the cave has a file of its own; its names are still asked for here)
    VEIN_BAKED, VEIN_BOSSES, VEIN_CHESTS, VEIN_PORTAL, VEIN_ROOMS, VEIN_SIZE, build_vein_full, generate_vein)

PARENT = "The Shattered Reaches"
VEIN = "The Severed Vein"
DEEP = NAME = "The Hanging Deep"
FAST_EXIT = (128, 146)
REGION = "The Shattered Reaches"
BAKED = "assets/tiles/caelora/baked_hanging_deep"
PORTAL = (90, 3)
SLUG = {NAME: "hanging_deep"}
DESC = {NAME: "Veyl, the island that tore loose, hanging below the Tether by its chains. You come down on to its town square and go on down through it, "
              "across its own roots with the clouds underneath you, to the anchor that's all that's holding it up."}
EFFECTS = {"light": {"layer": "light_overcast", "strength": 0.22, "breathe": 0.2}, "particles": {"sprites": ["p_dust_mote", "p_leaf_grey"], "count": 7, "size": 0.45, "fall": 10, "wind": 24, "sway": 16, "spin": 40}}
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


_TOWN = [("cs_cottage_ruin", 6), ("cs_salvage_pile", 4), ("cs_collapsed_leanto", 5), ("cs_overturned_cart", 4)]
_GNAW = [("cs_gnawer_burrow", 4), ("cs_mite_eggs", 4), ("cs_gnawed_root", 5), ("cs_crystal_dark", 4)]
#: the root halls: the knots, and the roots from one to the next
_KNOT = {"a": (90, 64, 11, 7), "b": (90, 82, 10, 8), "c": (124, 88, 14, 10), "d": (102, 106, 10, 7), "e": (62, 98, 12, 8), "f": (50, 74, 9, 7)}
_ROOT = [("a", "b"), ("b", "c"), ("c", "d"), ("d", "e"), ("b", "e"), ("a", "f"), ("f", "e")]
PLANS = {
    NAME: dict(
        seed=1112, size=(180, 160), start=(90, 8), more_doors=[(128, 146)],
        rooms={"_under_cloud": room(lobes((92, 86, 60, 32), (112, 138, 44, 21), (150, 90, 26, 50), (90, 60, 40, 16)), "cloud", **_quiet), "Veyl's Tilted Square": room(poly((56, 10), (118, 5), (126, 12), (124, 42), (116, 49), (62, 50), (54, 42)), "square", edge=_TOWN), "The Bell Rookery": room(lobes((152, 30, 18, 16), (164, 44, 11, 10), (142, 44, 11, 9)), "nest", edge=[("cs_bird_nest", 5), ("cs_scorched_tree", 6), ("cs_toppled_tower", 6), ("cs_salvaged_blocks", 4)]),
               "The Root Halls": room(lobes(_KNOT["c"]), "root", edge=[]), **{f"_k{k}": room(lobes(v), "root", **_quiet) for k, v in _KNOT.items() if k != "c"}, "The Gnawed Vein": room(lobes((46, 116, 13, 10), (30, 126, 14, 11), (20, 138, 15, 12), (38, 142, 11, 8)), "vein", edge=_GNAW), "The Anchor Heart": room(lobes((86, 138, 18, 14), (134, 142, 13, 10)), "rock", edge=[("cs_chain_anchor", 6), ("cs_chain_pile", 4), ("cs_heaved_slab", 5)]), "_plat": room(lobes((112, 138, 14, 10)), "rock", **_quiet),
               "_c1": room(lobes((24, 92, 8, 6)), "root", **_quiet), "_c2": room(lobes((166, 116, 7, 6)), "rock", **_quiet)},
        links=[([(90, 8), (90, 3)], 7, "square"), ([(118, 28), (140, 30)], 11, "square"), ([(90, 46), (90, 62)], 11, "root"), *[([_KNOT[a][:2], _KNOT[b][:2]], 7, "root") for a, b in _ROOT], ([(60, 104), (50, 112)], 10, "root"), ([(46, 142), (74, 140)], 10, "vein"), ([(98, 138), (106, 138)], 9, "rock"), ([(118, 139), (128, 142)], 8, "rock"), ([(138, 136), (152, 116), (158, 84), (160, 50)], 7, "chain"), ([(42, 76), (26, 90)], 5, "root"), ([(154, 112), (164, 116)], 5, "rock")],
        solid_floors=("cloud",), glows=[("cloud", (170, 200, 255), 2.4, .16), ("vein", (90, 150, 255), 1.4, .08)],
        floors={"cloud": (SK + "sk_cloud_shadow", .92), "square": (CG + "plaza_cobbles", .78), "nest": (CG + "paving_cracked", .66), "root": ("worldtree/ground/wt_root_mat", .92), "vein": (CG + "chewed_crystal", .82), "rock": (CG + "fissured_rock", .66), "chain": (CG + "platform_planks", .76)}, walls={"wall": (CG + "wall_ruined_marble", .50)}, cfg=dict(ao=0.38, lip_col=(0.74, 0.72, 0.64), deep_dark=0.42, foam_col=(200, 212, 240)),
        bosses=[(90, 34, "Foreman Corvin Ash"), (154, 32, "Old Galewing"), (124, 88, "The Anchor-Warden"), (20, 138, "Brood-Mother Skarn"), (112, 142, "The Underjaw")], final="The Underjaw",
        dressing=[("cs_name_memorial", 90, 20, 6, "core"), ("cs_empty_basin", 76, 28, 5, "core"), ("cs_camp_kettle", 104, 30, 4, "core"), ("cs_lamp_sign", 114, 22, 5, "core"), ("cs_patched_cottage", 70, 14, 8, "core"), ("cs_patched_cottage", 108, 12, 8, "core"), ("sk_ancient_bell", 152, 20, 7, "core"), ("sk_engine_pylon", 130, 82, 7, "core"), ("sk_giant_gear", 116, 84, 5, "core"), ("cs_root_knot", 62, 93, 6, "core"), ("cs_root_arch", 90, 62, 7, False), ("cs_root_crystal", 102, 102, 5, "core"), ("dw_bone_nest", 20, 128, 6, "core"), ("cs_crystal_grey_core", 112, 132, 11, "core"), ("cs_chain_anchor", 103, 134, 6, "core"), ("cs_chain_anchor", 121, 134, 6, "core"),
                  *[(n, x, y, h, "wall") for n, x, y, h in (("sk_trailing_roots", 76, 74, 7), ("sk_trailing_roots", 108, 76, 7), ("sk_trailing_roots", 80, 108, 7), ("cs_floating_chunk", 40, 88, 7), ("cs_floating_chunk", 142, 74, 8), ("cs_floating_chunk", 136, 110, 7), ("sk_trailing_roots", 116, 120, 7), ("cs_floating_chunk", 92, 156, 6))]],
        bits=[("bones_1", 1)]),
}

CHESTS = [(24, 92), (166, 116)]
PACKS = [        # (level, [(x, y, who[, a level of their own])])
        (10, [(95, 21, "Veyl Salvager"), (99, 22, "Veyl Salvager"), (97, 26, "Salvage Lookout"), (97, 23, "Veyl Salvager")]),
        (10, [(69, 18, "Veyl Salvager"), (65, 21, "Salvage Bruiser"), (71, 25, "Salvage Lookout"), (68, 21, "Veyl Salvager"), (67, 20, "Salvage Bruiser")]),
        (10, [(118, 25, "Salvage Bruiser"), (122, 27, "Veyl Salvager"), (117, 29, "Salvage Lookout"), (119, 27, "Salvage Bruiser")]),
        (10, [(89, 45, "Veyl Salvager"), (91, 50, "Salvage Bruiser"), (90, 47, "Veyl Salvager"), (89, 46, "Salvage Bruiser"), (91, 46, "Veyl Salvager")]),
        (10, [(70, 39, "Veyl Salvager"), (77, 39, "Salvage Lookout"), (73, 39, "Veyl Salvager"), (72, 38, "Salvage Lookout")]),
        (11, [(142, 39, "Galewing Fledgling"), (146, 41, "Storm Harpy"), (140, 43, "Galewing Fledgling"), (143, 40, "Galewing Fledgling"), (143, 42, "Storm Harpy")]),
        (11, [(164, 47, "Storm Harpy"), (167, 44, "Squall Imp"), (162, 45, "Galewing Fledgling"), (163, 44, "Storm Harpy")]),
        (11, [(136, 30, "Squall Imp"), (133, 27, "Storm Harpy"), (135, 27, "Squall Imp"), (134, 26, "Storm Harpy"), (137, 29, "Squall Imp")]),
        (11, [(161, 54, "Galewing Fledgling"), (159, 52, "Squall Imp"), (161, 52, "Galewing Fledgling"), (160, 51, "Squall Imp")]),
        (11, [(116, 92, "Anchor Golem"), (114, 95, "Anchor Tender"), (118, 95, "Anchor Tender"), (116, 94, "Anchor Golem"), (115, 93, "Anchor Tender")]),
        (11, [(134, 87, "Gnawer Drone"), (132, 89, "Gnawer Drone"), (136, 85, "Anchor Tender"), (133, 86, "Gnawer Drone")]),
        (11, [(111, 85, "Anchor Golem"), (109, 87, "Gnawer Drone"), (113, 84, "Gnawer Drone"), (110, 84, "Anchor Golem"), (112, 84, "Gnawer Drone")]),
        (11, [(114, 89, "Gnawer Drone"), (112, 91, "Gnawer Spitter"), (116, 87, "Anchor Tender"), (113, 88, "Gnawer Drone")]),
        (11, [(133, 90, "Gnawer Spitter"), (135, 88, "Gnawer Drone"), (134, 89, "Gnawer Spitter"), (133, 88, "Gnawer Drone"), (135, 90, "Gnawer Spitter")]),
        (12, [(49, 111, "Gnawer Drone"), (45, 114, "Gnawer Spitter"), (50, 114, "Gnawer Burrower"), (48, 113, "Gnawer Drone")]),
        (12, [(29, 124, "Gnawer Burrower"), (25, 123, "Gnawer Drone"), (31, 128, "Gnawer Spitter"), (28, 125, "Gnawer Burrower"), (27, 124, "Gnawer Drone")]),
        (12, [(40, 142, "Gnawer Burrower"), (45, 143, "Gnawer Drone"), (42, 142, "Gnawer Burrower"), (41, 141, "Gnawer Drone")]),
        (12, [(86, 132, "Gnawer Burrower"), (84, 139, "Cloudborn Shade"), (88, 128, "Gnawer Spitter"), (85, 133, "Gnawer Burrower"), (87, 133, "Cloudborn Shade")]),
        (12, [(127, 141, "Cloudborn Shade"), (124, 141, "Gnawer Burrower"), (130, 141, "Gnawer Drone"), (127, 141, "Cloudborn Shade")]),
        (12, [(69, 141, "Cloudborn Shade"), (68, 144, "Gnawer Burrower"), (70, 136, "Gnawer Spitter"), (69, 139, "Cloudborn Shade"), (68, 140, "Gnawer Burrower")]),
        (11, [(115, 11, "Storm Harpy"), (115, 7, "Squall Imp"), (115, 9, "Storm Harpy"), (114, 8, "Squall Imp")]),
        (11, [(83, 16, "Galewing Fledgling"), (83, 12, "Storm Harpy"), (83, 14, "Galewing Fledgling"), (84, 13, "Storm Harpy"), (84, 15, "Galewing Fledgling")]),
]
PLANS[NAME].update(region=REGION, slug=SLUG[NAME], baked=BAKED, desc=DESC[NAME], effects=EFFECTS, packs=PACKS, chests=CHESTS, fixed_spawns=True,
                   door=PORTAL, size=(180, 160))
KIT = CaveKit("caelora_reaches_caves", PLANS)
SKIPPED = KIT.E.SKIPPED

BOSSES = {}


def build_deep():
    zone, b = KIT.build(NAME)
    BOSSES.update({n: (x, y) for (x, y, n) in zone.boss_positions})
    return zone, b


build = build_deep


def _trash():
    """The packs as (x, y, creature, level), for the content builder."""
    return [[(x, y, m, own[0] if own else lvl) for (x, y, m, *own) in spots] for lvl, spots in PACKS]


def generate_deep():
    return KIT.generate(NAME)


if __name__ == "__main__":
    z = generate_deep()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(getattr(z, "trash_spawns", None) or []), "| skipped", [k[1:] for k in SKIPPED])
