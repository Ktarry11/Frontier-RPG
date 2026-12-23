"""
Hand-built THE EIGHTH RING, levels 49-52: the first of Aurelion's three dungeons (project doc
claude/caelora_24_48_brief.md, "Aurelion's three dungeons"; Kyle's pick, 17 Dec 2026). One map, five bosses and one
heroic-only.

The canon (tools/aurelion_quests.py, the Eighth's Rest): the Eighth Ring fell in Elder Corrin Ashlane's lifetime after
cracking for a hundred years, its pasture and herds went down with it, and from the last stub there's "nothing at all,
and a long way down". It didn't fall all the way. Its last great arc came to rest on the anchor-roots under the city,
inside the cloud where nobody up top can see it. The Ascendancy found it from their ships and is stripping it for
crystal, the ring's wardens still keep their posts, the herds have gone wild, and the dead of the Eighth still walk its
streets.

Rebuilt 22 Dec 2026 on tools/cave_kit.py (it was grey rock with twenty things in it): the pieces hang in open sky now, and there's
something on every street. What you remember: somebody's washing is still out, strung between two halves of the ring with the sky under it.

A BROKEN CRESCENT, the only plan of its kind: the ring's arc seen from above, curving across the map, in five pieces
with walkable cloud between them. The pieces run west to east along the arc:
    The Breach ............ the west end, where the Rest's old hoist line comes down; the Ascendancy's salvage camp
        1 Salvage-Captain Ottilie Brand    runs the salvage crews, and has rigged the wreck with winches
    The Pasture ........... the second piece, the ring's grazing, with the upper pasture out past the edge
        2 The Old Bellwether               the lead ram of the herds that went down with the ring
    The Warden's Gate ..... the third piece, the district gate and its tower, inward of the arc
        3 The Last Ringwarden              the ring's warden construct, still holding the gate
    The Magistracy ........ the fourth piece, the district hall, inward of the arc
        4 Magistrate Odile Ashlane         Elder Corrin's grandmother, still taking the census of her ring
    The Nest .............. out past the fourth piece's outer edge, in the cloud (heroic only)
        Sorrowgill, the Cloud Eel          what has been feeding on the wreck
    The Anchor Socket ..... the east end, round the ring's cracked anchor crystal
        5 The Eighth Anchor                the crystal that held the ring up, awake, and still cracking
    then the fast exit, one way, off the socket's east edge and back up the cable to the Rest

HARD CONTRACTS (world/portal_manager.py)
  DOOR (0,110) <-> Aurelion, the end of the Eighth Ring's last stub
  FAST_EXIT (199,92) -> Aurelion, past the Eighth Anchor
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "The Eighth Ring"
BAKED = "assets/tiles/sky/baked_eighth_ring"
REGION = "Aurelion"
DOOR = (0, 110)
START = (6, 108)
FAST_EXIT = (199, 92)
DESC = ("The last great arc of Aurelion's Eighth Ring, caught on the anchor-roots under the city inside the cloud: five broken pieces of a "
        "district with cloud between them, its pasture, its gate, its hall, and its cracked anchor crystal at the far end.")
#: the ring's arc: its centre (far below the map's foot, under the city), the band's inner and outer radius
ARC_C = (100, 140)
ARC_R = (85, 105)
#: the five pieces, by angle (degrees, 180 west to 360 east, measured round ARC_C), and the cloud between them
PIECES = {"The Breach": (198, 221), "The Pasture": (228, 251), "The Warden's Gate": (258, 272),
          "The Magistracy": (271, 299), "The Anchor Socket": (306, 341)}
CLOUD = [(219, 230), (249, 260), (297, 308)]


def arc_pt(deg, r, down=0):
    a = math.radians(deg)
    return (round(ARC_C[0] + r * math.cos(a)), round(ARC_C[1] + r * math.sin(a)) + down)


def _band(a0, a1, r0=ARC_R[0], r1=ARC_R[1], down=0):
    """A piece of the ring. Its two ends are broken, not cut."""
    ds = list(range(a0, a1 + 1, 3)) + ([a1] if (a1 - a0) % 3 else [])
    out = [arc_pt(d, r1, down) for d in ds]
    mid = (r0 + r1) / 2
    out += [arc_pt(a1 + 1.6, mid + 4, down), arc_pt(a1 - 1.2, mid, down), arc_pt(a1 + 1.4, mid - 5, down)]
    out += [arc_pt(d, r0, down) for d in reversed(ds)]
    return poly(*out, arc_pt(a0 - 1.4, mid - 5, down), arc_pt(a0 + 1.0, mid, down), arc_pt(a0 - 1.6, mid + 5, down))


def _on(*things):
    """What's standing on the ring: (thing, degrees, radius, height)"""
    return [(n, *arc_pt(d, r), h, "core") for n, d, r, h in things]


ISLANDS = {"The Salvage Camp": ((24, 78, 14, 10),), "The Upper Pasture": ((42, 24, 19, 11), (28, 31, 9, 7)), "The Gate Tower": ((90, 72, 13, 9),),
           "The Magistracy Hall": ((124, 74, 17, 11),), "The Nest": ((147, 21, 14, 10),), "The Socket": ((183, 89, 14, 14),), "_c1": ((7, 60, 6, 5),), "_c2": ((72, 13, 6, 5),), "_c3": ((161, 50, 7, 5),)}
_quiet = dict(edge=[], bits=[])


def _down(shape, by):
    return poly(*[(x, y + by) for x, y in shape[2]]) if len(shape) == 3 else lobes(*[(x, y + by, rx + 1, ry) for x, y, rx, ry in shape[1]])


_ring = {n: _band(*a) for n, a in PIECES.items()}
_isle = {n: lobes(*e) for n, e in ISLANDS.items()}
_FLOOR = {"The Breach": "camp", "The Pasture": "grass", "The Warden's Gate": "hall", "The Magistracy": "pave", "The Anchor Socket": "vein", "The Salvage Camp": "boards", "The Upper Pasture": "grass", "The Gate Tower": "hall", "The Magistracy Hall": "hall",
          "The Nest": "storm", "The Socket": "vein", "_c1": "camp", "_c2": "grass", "_c3": "pave"}
_EDGE = {"The Salvage Camp": [("ae_supply_crates", 3), ("ae_crystal_crates", 4), ("cs_tarp_crates", 3)], "The Upper Pasture": [("sk_wind_tree", 7), ("cs_sky_wheat", 3), ("cs_farm_wall", 3), ("sk_skyblossom", 3)],
         "The Gate Tower": [("ae_guard_statue", 5), ("ae_guard_post", 5)], "The Magistracy Hall": [("ae_instrument_shelf", 4), ("cs_scroll_crate", 3), ("ae_lamp_post", 5)], "The Nest": [("cs_bird_nest", 4), ("cs_crashed_walkway", 3), ("sk_column_nest", 5)], "The Socket": [("sk_crystal_spire", 6), ("sk_crystal_slab", 4)]}

PLAN = dict(
    region=REGION, slug="eighth_ring", baked=BAKED, seed=1049, fixed_spawns=True, size=(200, 130), door=DOOR, start=START, desc=DESC, more_doors=[FAST_EXIT],
    rooms={"_under_sky": room(rect(0, 0, 199, 129), "sky", **_quiet), **{f"_under_{n}": room(_down(s, 5), "root", **_quiet) for n, s in {**_ring, **_isle}.items()},
           **{n: room(s, _FLOOR[n], edge=[]) for n, s in _ring.items()}, **{n: room(s, _FLOOR[n], edge=_EDGE.get(n, [])) for n, s in _isle.items()}},
    links=[([arc_pt(a, 95), arc_pt((a + b) / 2, 96), arc_pt(b, 95)], 11, "cloud") for a, b in CLOUD] + [([(24, 86), (22, 96)], 8, "camp"), ([(42, 32), (48, 56)], 7, "boards"), ([(90, 66), (91, 50)], 8, "pave"), ([(122, 66), (117, 50)], 8, "pave"), ([(145, 28), (139, 48)], 6, "cloud"), ([(192, 92), (199, 92)], 6, "vein"),
                                                                                                       ([(9, 62), (20, 72)], 5, "boards"), ([(70, 14), (54, 20)], 5, "boards"), ([(158, 51), (146, 56)], 5, "boards")],
    solid_floors=("sky", "root"), glows=[("cloud", (225, 235, 255), 2.2, .20), ("vein", (110, 180, 255), 2.2, .16)],
    floors={"sky": ("sky/ground/sk_cloud_shadow", .74), "root": ("sky/ground/sk_island_underside", .62), "cloud": ("sky/ground/sk_cloud_sun", .92), "pave": ("sky/ground/ae_cracked_paving", .74), "camp": ("sky/ground/sk_broken_inlay", .74), "boards": ("sky/ground/sk_torn_boards", .72),
            "grass": ("sky/ground/sk_skyflower_meadow", .72), "hall": ("caelora/ground/cs_abandoned_marble", .78), "vein": ("sky/ground/sk_crystal_veins", .84), "storm": ("sky/ground/sk_cloud_storm", .82)},
    walls={"wall": ("sky/ground/sk_cloud_shadow", .52)}, cfg=dict(ao=0.26, lip_col=(0.9, 0.94, 1.0), deep_dark=0.6, foam_col=(230, 236, 246)),
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.16}, light={"layer": "light_crystal_cave", "strength": 0.12, "breathe": 0.25},
                 particles={"sprites": ["p_mote_holy", "p_dust_puff"], "count": 6, "size": 0.3, "fall": 0, "wind": 3, "sway": 6, "spin": 0}),
    bosses=[(24, 78, "Salvage-Captain Ottilie Brand"), (42, 25, "The Old Bellwether"), (90, 72, "The Last Ringwarden"), (124, 76, "Magistrate Odile Ashlane"), (184, 90, "The Eighth Anchor")], final="The Eighth Anchor",
    heroic_bosses=[(147, 21, "Sorrowgill, the Cloud Eel")], chests=[(7, 60), (72, 13), (161, 50)],
    bits=[("ae_rubble", 2), ("sk_wind_tuft", 1)],
    dressing=_on(("ae_chain_hoist", 203, 100, 5), ("ae_capstan", 207, 89, 3), ("cs_salvage_pile", 212, 101, 3), ("ae_soldier_tent", 216, 89, 4), ("ae_crystal_crates", 210, 101, 3), ("ae_damaged_house", 219, 101, 6), ("cs_toppled_crane", 201, 89, 5),
                 ("ae_gold_orchard", 230, 101, 7), ("ae_gold_orchard", 237, 102, 7), ("ae_gold_orchard", 245, 101, 7), ("cs_haystack", 232, 89, 4), ("cs_stone_trough", 239, 89, 3), ("cs_farm_gate", 247, 89, 4), ("cs_sky_wheat", 241, 101, 3), ("cs_hay_cart", 249, 100, 4),
                 ("ae_fortress_wall", 259.5, 102, 5), ("ae_city_gate", 264, 102, 8), ("ae_fortress_wall", 268.5, 102, 5), ("ae_guard_statue", 260, 88, 5), ("ae_guard_statue", 270, 88, 5),
                 ("ae_house_small", 275, 102, 6), ("cs_cottage_ruin", 280, 102, 6), ("ae_house_medium", 286, 102, 7), ("ae_damaged_house", 292.5, 102, 6), ("ae_leaning_tower", 298, 101, 7), ("ae_lamp_post", 276, 89, 5), ("cs_name_memorial", 287, 88, 3), ("ae_lamp_post", 291, 89, 5), ("sk_dry_fountain", 296, 89, 4),
                 ("ae_crystal_memorial", 311, 101, 4), ("ae_failing_pylon", 317, 88, 6), ("sk_float_crystal", 321, 101, 5), ("ae_dead_engine", 326, 88, 5), ("sk_crystal_dim", 331, 101, 5), ("ae_failing_pylon", 336, 100, 6)) +
    [("cs_washing_line", *arc_pt(254.6, r), 5, "wall") for r in (103, 86)] + [("cs_washing_line", 67, 45, 5, "wall")] +
    [("ae_ring_gate", 90, 67, 7, "core"), ("ae_council_table", 118, 71, 4, "core"), ("ae_chart_desk", 131, 71, 4, "core"), ("cs_magister_lens_statue", 124, 67, 6, "core"), ("ae_capstan", 17, 74, 3, "core"), ("ae_soldier_tent", 31, 74, 4, "core"), ("cs_barn", 32, 19, 6, "core"), ("sk_ancient_bell", 53, 19, 4, "core"),
     *[("ae_gravity_anchor", x, y, 7, "core") for x, y in ((175, 83), (191, 83), (175, 98))], ("cs_broken_signal", 183, 79, 7, "core"),
     ("ae_floating_villa", 62, 88, 12, "wall"), ("cs_floating_chunk", 76, 104, 7, "wall"), ("sk_float_ruin", 104, 100, 8, "wall"), ("cs_floating_chunk", 134, 112, 8, "wall"), ("sk_float_cluster", 48, 112, 7, "wall"), ("tf_drift_gate", 60, 66, 6, "wall"), ("tf_drift_haystack", 16, 40, 6, "wall"), ("sk_float_ruin", 176, 42, 8, "wall"),
     ("cs_floating_chunk", 110, 18, 7, "wall"), ("sk_cloud_bank", 90, 122, 8, "wall"), ("sk_cloud_bank", 30, 124, 8, "wall"), ("sk_cloud_bank", 154, 96, 8, "wall"), ("sk_cloud_wisp", 118, 118, 6, "wall"), ("sk_cloud_wisp", 188, 22, 6, "wall"), ("sk_cloud_bank", 96, 12, 7, "wall"), ("sk_cloud_wisp", 12, 18, 6, "wall"), ("ae_airship_cargo", 44, 84, 11, "wall"),
     *[("sk_sky_chain", x, y, 9, "wall") for x, y in ((166, 104), (180, 116), (196, 112))]],
)
KIT = CaveKit("eighth_ring", {NAME: PLAN})
SPEC = PLAN
BOSSES = KIT.BOSSES[NAME]
SKIPPED = KIT.E.SKIPPED


def build():
    return KIT.build(NAME)


def trash():
    """Packs of four and five, climbing 49 to 52 along the arc: the Ascendancy's salvagers at the west end, the herds
    on the pasture, the wardens at the gate, the dead in the magistracy, and all of them near the anchor."""
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    SV, RG, CC = "Wreck Salvager", "Salvage Rigger", "Crystal Cutter"
    RM, GT = "Wreck-Wild Ram", "Feral Ringgoat"
    SN, LD = "Ringwarden Sentinel", "Ward-Lamp Drone"
    SH, LF = "Eighthfallen Shade", "Lost Ringfolk"
    # the Breach and the salvage camp
    pack(49, (12, 100, SV), (16, 98, RG), (10, 104, SV), (18, 104, CC))
    pack(49, (20, 90, SV), (24, 94, CC), (18, 94, RG), (26, 90, SV), (22, 98, RG))
    # the Pasture
    pack(50, (52, 64, RM), (56, 60, GT), (50, 58, GT), (58, 62, RM))
    pack(50, (66, 54, GT), (70, 50, RM), (64, 50, GT), (72, 56, GT), (68, 58, RM))
    # the Warden's Gate
    pack(51, (84, 48, SN), (88, 44, LD), (80, 44, LD), (90, 50, SN))
    # the Magistracy
    pack(51, (104, 50, SH), (108, 46, LF), (102, 46, LF), (110, 52, SH))
    pack(51, (126, 54, SH), (130, 50, LF), (134, 56, SH), (128, 58, LF), (124, 50, SN))
    # the Anchor Socket's approach
    pack(52, (150, 62, SN), (156, 66, LD), (152, 70, SH), (158, 60, SV))
    pack(52, (166, 76, SN), (170, 72, CC), (164, 80, SH), (172, 82, LD), (168, 86, SN))
    return T


def trash_names():
    return {m for p in trash() for (_x, _y, m, _l) in p}


def generate():
    zone = KIT.generate(NAME)
    from world.dungeon_packs import attach_packs
    avoid = [DOOR, FAST_EXIT] + [tuple(b[:2]) for b in zone.boss_positions + zone.heroic_boss_positions]
    attach_packs(zone, [KIT._stand(zone, NAME, p[0][3], [(x, y, m) for x, y, m, _l in p]) for p in trash()], avoid=avoid)
    return zone


if __name__ == "__main__":
    z = generate()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", SKIPPED)
