"""
Hand-built THE BROODSPIRAL: the silithid hive under the Southern Barrens. Carapace Warden 19, the Broodkeeper 21, Larval Broodguard 22 and
the Broodspiral Queen 24, with three rares in the side cells.

It was one long spiral corridor. Kyle, when it was first built: "keep the spiral look". Kyle, 22 Dec 2026: "I don't like tight spirals. Once in a
while, fine. But always keep in mind [movement]." So the spiral's still there and you don't have to walk it: it's a line of resin in the floor,
winding in to the Queen, and the hive round it is a comb of six-sided cells you can cross any way you like. Rebuilt 22 Dec 2026 on
tools/cave_kit.py.

What you remember: it's a honeycomb, and the honey's lit.

HARD CONTRACTS (world/portal_manager.py)
  portal (152,220) <-> Southern Barrens (225,220); you arrive two north of it.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "The Broodspiral"
REGION = "Southern Barrens"
BAKED = "assets/tiles/broodspiral/baked"
PORTAL = (152, 220)
SLUG = {NAME: "broodspiral"}
DESC = {NAME: "The silithid hive under the south of the Barrens. It's built like a comb, six-sided cells one against the next, and a line of resin "
              "as bright as honey winds in through all of them to the Queen."}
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


BM = "broodspiral/materials/"
_R = 20.0


def _hex(cx, cy, r=_R):
    return poly((cx - r, cy), (cx - r / 2, cy - r * .87), (cx + r / 2, cy - r * .87), (cx + r, cy), (cx + r / 2, cy + r * .87), (cx - r / 2, cy + r * .87))


#: the comb: cell -> where it is, and what it is if it has a name
_COMB = {"b": (125, 195), "c": (158, 176), "The Egg Chamber": (191, 195), "The Outer Ring": (92, 176), "d": (59, 157), "Skrix's Roost": (59, 119), "The Hollow-Maw Pit": (191, 157), "e": (125, 157), "f": (92, 138),
         "The Larval Screen": (158, 138), "g": (92, 100), "The Brood Chamber": (92, 62), "Amberwing's Nursery": (125, 43), "h": (158, 62), "i": (158, 100), "The Queen's Hollow": (125, 119), "j": (59, 81), "k": (191, 81), "l": (125, 81), "m": (191, 119)}
_WAYS = [("c", (158, 206)), ("b", (150, 206)), ("b", "The Outer Ring"), ("c", "The Egg Chamber"), ("c", "The Hollow-Maw Pit"), ("c", "e"), ("e", "The Outer Ring"), ("e", "f"), ("The Outer Ring", "d"), ("d", "Skrix's Roost"), ("Skrix's Roost", "g"), ("f", "g"), ("g", "The Brood Chamber"), ("The Brood Chamber", "Amberwing's Nursery"),
         ("Amberwing's Nursery", "h"), ("h", "i"), ("i", "The Larval Screen"), ("The Hollow-Maw Pit", "The Larval Screen"), ("The Larval Screen", "The Queen's Hollow"), ("g", "The Queen's Hollow"), ("j", "g"), ("j", "The Brood Chamber"), ("h", "k"), ("k", "m"), ("m", "The Larval Screen"), ("l", "h"), ("l", "g"), ("l", "Amberwing's Nursery")]
_at = lambda c: _COMB[c] if isinstance(c, str) else c
_CELL = {"b": "hive", "c": "hive", "d": "hive", "e": "hive", "f": "resin", "g": "hive", "h": "hive", "i": "resin", "j": "larval", "k": "larval", "l": "resin", "m": "hive", "The Egg Chamber": "larval", "The Larval Screen": "larval", "Amberwing's Nursery": "larval", "The Queen's Hollow": "queen"}


def _spiral():
    """The resin line: from the Queen outward, only where there's a cell under it."""
    pts = [(125 + (9 + 11.6 * a) * math.cos(a + 1.9), 119 + (9 + 11.0 * a) * math.sin(a + 1.9)) for a in (i * .13 for i in range(0, 78))]
    inside = lambda p: any(math.hypot(p[0] - x, p[1] - y) < 18.6 for x, y in _COMB.values())
    return [(a, b) for a, b in zip(pts, pts[1:]) if inside(a) and inside(b)]


_HIVE = [("si_hive_chimney", 6), ("sf_chitin_spire", 5), ("sf_resin_growth", 4), ("sf_carapace_heap", 3)]
_EGGS = [("sf_egg_cluster", 4), ("sf_hive_mound", 4), ("sf_egg_cluster", 5), ("sf_resin_growth", 4)]
PLANS = {
    NAME: dict(
        seed=1191, size=(240, 240), start=(152, 215),
        rooms={"_in": room(poly((140, 196), (172, 196), (184, 209), (174, 222), (138, 222), (128, 209)), "hive", **_quiet), **{(n if len(n) > 1 else "_" + n): room(_hex(*c, 23 if n == "The Queen's Hollow" else _R), _CELL.get(n, "hive"), edge=(_EGGS if _CELL.get(n) == "larval" else _HIVE)) for n, c in _COMB.items()},
               **{f"_s{i}": room(_line(*a, *b, 3.2), "honey", **_quiet) for i, (a, b) in enumerate(_spiral())},
               "_c1": room(_hex(224, 214, 9), "larval", **_quiet), "_c2": room(_hex(59, 195, 9), "larval", **_quiet), "_c3": room(_hex(26, 138, 9), "larval", **_quiet), "_c4": room(_hex(224, 62, 9), "larval", **_quiet)},
        links=[*[([_at(a), _at(b)], 11, "hive") for a, b in _WAYS], ([(200, 200), (222, 213)], 6, "hive"), ([(82, 184), (61, 194)], 6, "hive"), ([(50, 148), (28, 138)], 6, "hive"), ([(200, 76), (222, 63)], 6, "hive")],
        glows=[("honey", (255, 170, 50), 2.4, .34), ("queen", (255, 120, 40), 1.6, .10)],
        floors={"hive": (BM + "hive_floor", .84), "resin": (BM + "resin_floor", .84), "larval": (BM + "larval_floor", .62), "queen": (BM + "resin_floor", .66), "honey": ("feralas/ground/fe_resin_crust", 1.15)}, walls={"wall": (BM + "chitin_wall", .50)}, cfg=dict(ao=0.40, lip_col=(0.80, 0.52, 0.26), deep_dark=0.40),
        bosses=[(92, 176, "Carapace Warden"), (92, 62, "The Broodkeeper"), (158, 138, "Larval Broodguard"), (125, 117, "Broodspiral Queen"), (125, 43, "Mother Amberwing"), (196, 166, "Gnash the Hollow-Maw"), (59, 119, "Chitterlord Skrix")], final="Broodspiral Queen",
        dressing=[*_ring("si_hive_crystal", 6, 125, 119, 17, 14, (30, 150, 210, 330)), ("si_hive_crystal_large", 125, 105, 9, "core"), ("sf_hive_mound", 125, 133, 6, "core"), ("sf_egg_cluster", 84, 52, 6, "core"), ("sf_egg_cluster", 101, 52, 6, "core"), ("sf_egg_cluster", 117, 34, 6, "core"), ("sf_egg_cluster", 133, 34, 6, "core"), *_ring("web_curtain", 5, 158, 138, 14, 12, (60, 120, 240, 300)), ("sf_tunnel_mouth", 191, 146, 6, "core"), ("den_leg_bones", 184, 164, 4, "core")],
        bits=[("sf_carapace_heap", 2), ("bones_3", 1)]),
}

CHESTS = [(158, 176), (224, 214), (59, 195), (26, 138), (224, 62), (115, 27), (87, 46), (49, 103)]
PACKS = [        # (level, [(x, y, who[, a level of their own])])
        (19, [(71, 114, "Silithid Guardian"), (70, 114, "Silithid Guardian"), (71, 112, "Silithid Guardian"), (71, 116, "Silithid Stinger")]),
        (20, [(79, 167, "Hive Drone", 19), (77, 167, "Resin Spitter"), (79, 169, "Hive Skulker")]),
        (20, [(158, 121, "Brood Tender"), (156, 121, "Silithid Guardian"), (158, 122, "Silithid Stinger"), (160, 121, "Brood Tender")]),
        (18, [(81, 67, "Hive Skulker"), (79, 67, "Hive Drone", 20), (81, 69, "Silithid Guardian"), (80, 65, "Silithid Stinger", 19)]),
        (21, [(107, 56, "Hive Drone"), (107, 54, "Hive Skulker"), (109, 56, "Carapace Crusher"), (105, 54, "Silithid Guardian")]),
        (21, [(94, 78, "Brood Tender"), (92, 78, "Silithid Guardian"), (94, 77, "Hive Drone"), (96, 78, "Carapace Crusher")]),
        (21, [(86, 74, "Brood Tender"), (85, 74, "Hive Drone"), (86, 72, "Hive Skulker"), (86, 76, "Hive Skulker")]),
        (21, [(76, 70, "Gorged Larva"), (76, 72, "Carapace Crusher"), (78, 70, "Hive Drone")]),
        (22, [(58, 132, "Hive Skulker"), (58, 130, "Resin Spitter"), (58, 134, "Carapace Crusher"), (59, 132, "Carapace Crusher")]),
        (22, [(172, 144, "Amber Sentinel"), (170, 144, "Brood Tender"), (172, 146, "Resin Spitter")]),
        (22, [(144, 136, "Gorged Larva"), (142, 136, "Hive Weaver"), (144, 134, "Amber Sentinel", 23)]),
        (23, [(113, 117, "Carapace Crusher"), (111, 117, "Hive Weaver"), (113, 119, "Amber Sentinel", 22)]),
        (23, [(138, 119, "Amber Sentinel"), (137, 119, "Brood Tender"), (138, 117, "Gorged Larva"), (138, 121, "Silithid Guardian")]),
        (23, [(119, 129, "Gorged Larva"), (118, 129, "Amber Sentinel"), (119, 127, "Hive Drone"), (119, 131, "Amber Sentinel")]),
]
PLANS[NAME].update(region=REGION, slug=SLUG[NAME], baked=BAKED, desc=DESC[NAME], effects=EFFECTS, packs=PACKS, chests=CHESTS, fixed_spawns=True,
                   door=PORTAL, size=(240, 240))
KIT = CaveKit("broodspiral", PLANS)
SKIPPED = KIT.E.SKIPPED


def build(name=NAME):
    return KIT.build(name)


def generate_the_broodspiral():
    return KIT.generate(NAME)


if __name__ == "__main__":
    z = generate_the_broodspiral()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED])
