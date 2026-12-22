"""
Hand-built the Eldest Sequoia, Stonetalon's dungeon (30-33): TWO MAPS, and you climb (docs/stonetalon_brief.md).

Kyle, 15 Nov 2026: the dungeon is inside a standing sequoia, and it climbs UP - "Standing, climb UP". The
World-Root Hollow goes down under a tree's roots; this is its opposite. Map 1 is the trunk, map 2 the crown, and
after the last boss the way out drops you back at the foot of the tree, one way, like Glittervein's Cistern.

MAP 1: THE ELDEST SEQUOIA (100x124), the trunk. Read north = up the tree.
    The Burned Door (south) ..... in through the fire-split at the base
    The Rigging Hall ............ the Venture Co.'s ropes and winches, hauling up the trunk.   1 Rigboss Gazzle
    The Galleries (west) ........ bark beetles have bored the heartwood into a warren.         2 the Heartrot Queen
    The Sap Well (east) ......... the tree's sap pooled in a hollow ring. Optional.            3 Ambermaw
    The Heartwood Stair ......... up through the ring rooms, the growth rings as walls
    The Upper Trunk (north) ..... the way out onto the branches

MAP 2: THE ELDEST'S CROWN (112x100), branch walkways over open sky.
    The Great Bough (south) ..... out of the trunk onto the biggest branch
    The Nest (west) ............. a storm-roc's nest of whole trees.                           4 Old Talonwing
    The Topper's Rig (east) ..... the goblins' climbing shredder, come to top the tree.       5 Topper Kezzik
    The Crown (north) ........... the top of the tree, and the tree's own spirit.            6 The Eldest

THE SKY IS THE WALL on map 2: off a branch is down. The crown's "rock" is open air, painted by its own baker
(tools/bake_eldest_crown.py): the loop the branches ring in is the tree's foliage, everything else is the ground a
long way below, and every branch has a lush fringe of leaves. No walls anywhere (Kyle, 15 Nov 2026).

Rebuilt 22 Dec 2026 (Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"):
the trunk on tools/cave_kit.py, the crown on its own painting with branches nearly twice as wide. What you remember: the Venture Co.'s sold the
tree already, room by room, and there's a sign up in every one with who's bought it. And the roc's nest has a pay cart in it, and somebody's boat.

HARD CONTRACTS (world/portal_manager.py)
    trunk (50,123) <-> Stonetalon West (96,70)       the burned door
    trunk (50,3)   <-> crown (56,96)                 the top of the trunk onto the Great Bough
    crown (56,3)   ->  Stonetalon West (96,70)       ONE WAY: after the Eldest, back down to the foot of the tree
"""
from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube
from tools.cave_kit import CaveKit, lobes, room

TRUNK, CROWN = "The Eldest Sequoia", "The Eldest's Crown"
BAKED = {"trunk": "assets/tiles/stonetalon/baked_eldest_trunk", "crown": "assets/tiles/stonetalon/baked_eldest_crown"}

# ------------------------------------------------------------------------------------------------ the trunk (on tools/cave_kit.py)
TW, TH = 100, 124
T_PORTAL, T_UP = (50, 123), (50, 3)
STM = "stonetalon/materials/st_"
_RIG = [("st_log_redwood", 3), ("st_powder_kegs", 3), ("st_steam_winch", 4), ("st_log_deck", 4), ("st_climbing_rig", 5)]
_BUG = [("wt_shelf_fungus", 4), ("st_nurse_log", 3), ("den_nest_mound", 3), ("wt_pale_mushrooms", 3)]
_SAP = [("wt_sap_drip", 4), ("wt_sap_blister", 4), ("wt_sap_barrels", 3)]
_WOOD = [("wt_knot_hole", 4), ("wt_shelf_fungus", 4), ("wt_sap_drip", 4), ("wt_lichen_tuft", 3)]
#: they've sold it already, room by room
_sold = [("sf_signboard", x, y, 3, "core") for x, y in ((56, 110), (44, 98), (27, 74), (24, 34), (88, 66), (46, 62), (60, 40), (42, 12))]
TRUNK_PLAN = dict(
    region="Stonetalon West", slug="eldest_trunk", baked=BAKED["trunk"], seed=341, size=(TW, TH), door=T_PORTAL, start=(50, 118), more_doors=[T_UP],
    desc="Inside the greatest of Stonetalon's sequoias: hollowed by fire, bored by beetles, and the Venture Co. climbing it on ropes.",
    rooms={"The Burned Door": room(lobes((50, 112, 16, 10)), "ash", "bark", edge=[("st_powder_kegs", 3), ("st_log_redwood", 3)]), "The Rigging Hall": room(lobes((50, 92, 25, 12)), "wood", edge=_RIG),
           "The Galleries": room(lobes((22, 78, 12, 8), (14, 64, 9, 8), (28, 59, 8, 6)), "bug", "bark", edge=_BUG), "The Queen's Gallery": room(lobes((20, 39, 16, 11)), "bug", "bark", edge=_BUG),
           "The Sap Well": room(lobes((82, 62, 14, 13)), "wood", edge=_SAP), "The Heartwood Stair": room(lobes((52, 66, 11, 9), (54, 44, 13, 9)), "wood", edge=_WOOD), "The Upper Trunk": room(lobes((50, 14, 24, 11)), "light", edge=_RIG)},
    links=[([(50, 100), (50, 88)], 14, "wood"), ([(34, 88), (22, 78)], 8, "bug"), ([(20, 76), (14, 64)], 8, "bug"), ([(14, 62), (18, 44)], 8, "bug"), ([(28, 42), (48, 44)], 8, "bug"), ([(66, 88), (80, 70)], 9, "wood"), ([(76, 54), (60, 45)], 7, "wood"),
           ([(50, 86), (52, 66)], 10, "wood"), ([(52, 64), (54, 46)], 10, "wood"), ([(54, 42), (50, 18)], 11, "wood"), ([(50, 12), (50, 3)], 8, "light")],
    pools=[(84, 58, 7.5, 5, 0)], water=(STM + "heartwood_floor", .72, STM + "sap_pool", 1.0), glows=[("pool", (235, 150, 40), 3.0, .50)],
    floors={"ash": (STM + "bark_litter", .66), "wood": (STM + "heartwood_floor", .90), "bug": (STM + "beetle_galleries", .88), "light": (STM + "heartwood_floor", 1.12)},
    walls={"wall": (STM + "ring_wall", .90), "bark": (STM + "inner_bark_wall", .84)}, cfg=dict(ao=0.42, lip_col=(0.92, 0.66, 0.40), deep_dark=0.35, foam_col=(230, 170, 90)),
    bosses=[(50, 92, "Rigboss Gazzle"), (18, 38, "The Heartrot Queen"), (78, 66, "Ambermaw")], final="Rigboss Gazzle", chests=[(10, 66), (92, 66), (68, 14)], bits=[("den_rock_rubble", 1), ("wt_fallen_leaf", 1)],
    packs=[
        (30, [(50, 108, "Venture Co. Hauler"), (46, 104, "Venture Co. Trunk Rigger"), (54, 104, "Venture Co. Hauler")]),
        (31, [(36, 100, "Venture Co. Trunk Rigger"), (32, 96, "Venture Co. Hauler"), (40, 100, "Venture Co. Sap Tapper")]),
        (31, [(64, 100, "Venture Co. Hauler"), (68, 96, "Venture Co. Trunk Rigger"), (60, 100, "Venture Co. Sap Tapper")]),
        (31, [(24, 80, "Heartrot Borer"), (20, 78, "Heartrot Borer"), (28, 82, "Heartrot Drone")]),
        (31, [(14, 64, "Heartrot Borer"), (10, 62, "Heartrot Drone"), (18, 66, "Heartrot Borer")]),
        (32, [(30, 58, "Heartrot Drone"), (26, 56, "Heartrot Borer"), (32, 56, "Heartrot Drone")]),
        (31, [(78, 72, "Living Sap"), (74, 70, "Venture Co. Sap Tapper"), (84, 70, "Living Sap")]),
        (31, [(50, 66, "Venture Co. Trunk Rigger"), (46, 64, "Heartrot Borer"), (54, 64, "Venture Co. Hauler")]),
        (32, [(54, 44, "Living Sap"), (50, 40, "Heartrot Drone"), (58, 40, "Venture Co. Sap Tapper")]),
        (32, [(50, 18, "Venture Co. Trunk Rigger"), (44, 14, "Venture Co. Hauler"), (56, 14, "Venture Co. Sap Tapper")]),
    ],
    dressing=_sold + [("st_climbing_rig", 40, 110, 6, "core"), ("gob_cargo_crane", 34, 92, 7, "core"), ("gob_cargo_crane", 66, 92, 7, "core"), ("st_log_sled", 42, 86, 4, "core"), ("st_saw_rig", 60, 84, 5, "core"), ("wt_great_lift", 50, 82, 7, "core"),
                      ("wt_sap_tap", 90, 70, 4, "core"), ("wt_sap_tap", 74, 74, 4, "core"), ("wt_sap_barrels", 86, 74, 3, "core"), ("egg_cluster_b", 12, 34, 4, "core"), ("egg_cluster_b", 28, 34, 4, "core"), ("egg_cluster_b", 20, 47, 3, "core"),
                      ("st_climbing_rig", 34, 14, 6, "core"), ("wt_rope_hooks", 62, 10, 4, "core"), ("gob_strongbox_safe", 64, 98, 3, "core")])
KIT = CaveKit("eldest_trunk", {TRUNK: TRUNK_PLAN})

# ------------------------------------------------------------------------------------------------ the crown
CW, CH = 112, 100
C_IN, C_OUT = (56, 96), (56, 3)
C_CAVERNS = {
    "bough":     (56, 86, 17, 8, 0, 0.5, "The Great Bough"),
    "fork":      (56, 62, 12, 8, 0, 1.4, "The Fork"),
    "nest":      (22, 34, 17, 13, 0, 0.9, "The Nest"),
    "rig":       (91, 32, 16, 11, 0, 2.1, "The Topper's Rig"),
    "crown":     (56, 14, 20, 10, 0, 1.7, "The Crown"),
}
C_PATHS = {   # the branches themselves: narrow, and over nothing
    "trunk":     ([(56, 96), (56, 90)], 7.0, 7.0),
    "up":        ([(56, 82), (56, 72), (56, 66)], 6.5, 6.5),
    "west_limb": ([(50, 60), (40, 52), (30, 44), (24, 40)], 5.5, 6.0),
    "east_limb": ([(62, 60), (74, 50), (84, 42), (90, 36)], 5.5, 6.0),
    "nest_up":   ([(26, 26), (36, 18), (44, 14)], 5.5, 5.5),
    "rig_up":    ([(88, 24), (76, 16), (68, 14)], 5.5, 5.5),
    "top":       ([(56, 8), (56, 5), (56, 3)], 5.5, 5.5),
    "spur_w":    ([(42, 86), (30, 82), (20, 78)], 5.0, 5.0),       # a dead-end branch with a chest on it
}
C_BOSSES = [(20, 32, "Old Talonwing", True), (94, 30, "Topper Kezzik", True), (56, 12, "The Eldest", True)]
C_CHESTS = [(18, 78), (96, 40)]

BOSSES = {"trunk": KIT.BOSSES[TRUNK], "crown": {}}
CHESTS = {"trunk": KIT.CHESTS[TRUNK], "crown": []}


def _near(zone, x, y, rad=4):
    best = None
    for dy in range(-rad, rad + 1):
        for dx in range(-rad, rad + 1):
            if zone.is_walkable(int(x) + dx, int(y) + dy):
                d = dx * dx + dy * dy
                if best is None or d < best[0]:
                    best = (d, int(x) + dx, int(y) + dy)
    return None if best is None else (best[1], best[2])


def _carve(zone, L, caverns, paths, spines=()):
    b = L.b
    for i, (pts, w0, w1) in enumerate(paths.values()):
        tube(b, pts, w0, w1, ph=0.4 + i * 0.7)
    for (cx, cy, rx, ry, rot, ph, _n) in caverns.values():
        cavern(b, cx, cy, rx, ry, rot, ph)
    for (px_, py_, prx, pry) in spines:
        for y in range(int(py_ - pry) - 1, int(py_ + pry) + 2):
            for x in range(int(px_ - prx) - 1, int(px_ + prx) + 2):
                if ((x - px_) / prx) ** 2 + ((y - py_) / pry) ** 2 <= 1.0:
                    zone.collision_layer[y][x] = "wall"
                    zone.set_tile(x, y, "rock", "collision")


def _finish_common(zone, L, key, portals, bosses, chests, caverns, name):
    for (px, py) in portals:
        zone.collision_layer[py][px] = None
        L.mark("portal", px, py)
    fixed = []
    for (x, y, n, _req) in bosses:
        p = _near(zone, x, y)
        assert p, (n, x, y)
        fixed.append((p[0], p[1], n))
        L.mark("boss_marker", p[0], p[1])
    BOSSES[key].clear()
    BOSSES[key].update({n: (x, y) for (x, y, n) in fixed})
    zone.boss_position = fixed[-1][:2] if key == "crown" else fixed[0][:2]
    zone.boss_positions = list(fixed)
    got = []
    for (x, y) in chests:
        p = _near(zone, x, y)
        assert p, (x, y)
        got.append(p)
        L.mark("chest", *p)
    CHESTS[key][:] = got
    zone.add_subzone(name, 0, 0, zone.width, zone.height)
    seen = set()
    for (cx, cy, rx, ry, _r, _p, sub) in caverns.values():
        zone.add_subzone(sub, int(cx - rx - 2), int(cy - ry - 2), int(2 * rx + 4), int(2 * ry + 4))
        seen.add(sub)


def build_trunk_baked():
    return KIT.build(TRUNK)


def generate_eldest_trunk():
    return KIT.generate(TRUNK)


def _trash_trunk():
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in TRUNK_PLAN["packs"]]


def build_crown():
    zone = Tilemap(CROWN, CW, CH, "The crown of the Eldest Sequoia: branches as wide as roads, a sea of cloud below, "
                                  "and the tree's own spirit at the top.")
    zone.is_cave = True
    zone.region = "Stonetalon West"
    L = CaveLayout(zone, (C_IN[0], C_IN[1] - 2))
    _carve(zone, L, C_CAVERNS, C_PATHS)
    _finish_common(zone, L, "crown", (C_IN, C_OUT), C_BOSSES, C_CHESTS, C_CAVERNS, CROWN)
    return zone, L


#: what the roc's built its nest out of: whole trees, and whatever else it's picked up
CROWN_DRESSING = [
    ("st_harpy_nest", 22, 30, 7, "core"), ("st_log_redwood", 14, 26, 4, "core"), ("st_log_redwood", 30, 26, 4, "core"), ("gob_payroll_cart", 13, 36, 4, "core"), ("wt_rowboat", 31, 34, 3, "core"), ("st_scout_camp", 26, 43, 4, "core"), ("wt_harpy_nest", 12, 42, 3, "core"),
    ("dm_chair", 18, 44, 2, "core"),
    ("st_shredder_wreck", 101, 36, 5, "core"), ("st_climbing_rig", 84, 27, 6, "core"), ("st_steam_winch", 102, 28, 4, "core"), ("st_saw_rig", 92, 25, 5, "core"), ("st_powder_kegs", 82, 36, 3, "core"), ("st_log_sled", 92, 41, 3, "core"), ("sf_signboard", 78, 30, 3, "core"),
    ("st_ferns_big", 42, 15, 4, "core"), ("st_ferns_big", 70, 15, 4, "core"), ("wt_glow_ferns", 46, 21, 3, "core"), ("wt_glow_ferns", 66, 21, 3, "core"), ("wt_leaf_crown", 56, 9, 5, "core"), ("wt_light_seed", 50, 9, 3, "core"), ("wt_light_seed", 62, 9, 3, "core"),
    ("st_ferns_big", 44, 87, 3, "core"), ("st_ferns_big", 68, 87, 3, "core"), ("wt_side_branch", 42, 82, 4, "core"), ("wt_wind_charms", 64, 81, 4, "core"), ("st_climbing_rig", 66, 91, 5, "core"),
    ("wt_wind_charms", 47, 61, 4, "core"), ("wt_side_branch", 65, 60, 4, "core"), ("wt_lichen_tuft", 57, 56, 3, "core"), ("wt_gold_branch_tip", 29, 82, 3, "core"), ("wt_fork_boulder", 36, 20, 4, "core"), ("wt_seed_pod", 76, 19, 3, "core"),
]


def dress_crown(zone, L):
    """Each thing at the nearest spot with floor under it and nothing else on it, clear of the bosses and the ways in and out."""
    taken = [(x, y, 3) for x, y in list(BOSSES["crown"].values()) + CHESTS["crown"] + [C_IN, C_OUT]]
    for (n, x, y, h, solid) in CROWN_DRESSING:
        path = KIT.E._path(n)
        w = max(1, round(h * KIT.E._aspect(path)))
        spots = [(dx * dx + dy * dy, x + dx, y + dy) for dy in range(-5, 6) for dx in range(-5, 6)
                 if all(zone.is_walkable(x + dx + k, y + dy) for k in range(-(w // 2), w - w // 2))
                 and not any(abs(x + dx - a) < c + w // 2 and abs(y + dy - b) < max(2, c) for a, b, c in taken)]
        assert spots, ("no branch to stand it on", n, x, y)
        _d, sx, sy = min(spots)
        L.b.prop(path, sx, sy, h, solid=solid, fraction=0.3)
        taken.append((sx, sy, w // 2 + 1))
    return zone, L


def _trash_crown():
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])
    pack(32, (56, 84, "Crown Owl"), (50, 86, "Crown Owl"), (62, 86, "Eldest's Warden"))
    pack(32, (56, 62, "Crown Sky Serpent"), (52, 60, "Crown Owl"), (60, 64, "Crown Sky Serpent"))
    pack(32, (32, 46, "Crown Sky Serpent"), (28, 42, "Crown Owl"), (36, 48, "Crown Owl"))
    pack(33, (22, 40, "Crown Sky Serpent"), (14, 36, "Crown Owl"), (30, 36, "Crown Sky Serpent"))
    pack(32, (80, 46, "Venture Co. Topper"), (76, 50, "Venture Co. Topper"), (84, 44, "Venture Co. Crown Shredder"))
    pack(33, (92, 36, "Venture Co. Crown Shredder"), (86, 32, "Venture Co. Topper"), (98, 32, "Venture Co. Topper"))
    pack(33, (44, 14, "Eldest's Warden"), (40, 16, "Crown Owl"), (48, 16, "Eldest's Warden"))
    pack(33, (68, 14, "Eldest's Warden"), (72, 16, "Venture Co. Topper"), (64, 16, "Eldest's Warden"))
    return T


def _snap(zone, spots, rad=5):
    out = []
    for (x, y, m, lvl) in spots:
        p = (x, y) if zone.is_walkable(x, y) else _near(zone, x, y, rad)
        if p is None:
            raise AssertionError(("trash with no floor near", m, x, y))
        out.append((p[0], p[1], m, lvl))
    return out


def _packs(zone, trash, portals):
    from world.dungeon_packs import attach_packs
    avoid = list(portals) + [tuple(b[:2]) for b in zone.boss_positions]
    return attach_packs(zone, [_snap(zone, p) for p in trash], avoid=avoid)


def build_crown_baked():
    zone, L = build_crown()
    dress_crown(zone, L)
    L.finish([C_IN, C_OUT] + list(BOSSES["crown"].values()) + CHESTS["crown"])
    return zone, L


def generate_eldest_crown():
    zone, L = build_crown_baked()
    _packs(zone, _trash_crown(), (C_IN, C_OUT))
    register_baked(zone, BAKED["crown"])
    return zone


if __name__ == "__main__":
    for f in (generate_eldest_trunk, generate_eldest_crown):
        z = f()
        print(z.name, z.width, "x", z.height, "| bosses", z.boss_positions, "| trash", len(z.trash_spawns))
