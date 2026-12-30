"""The hidden open-world maps (world/hidden_zones.py, kind "skull").

SPOILERS. Kyle, 14 Nov 2026: "I don't want to see as I want these to be secrets." Nothing here
says how to find them; the doors that lead here are picked by tools/build_secrets.py.

The brief, in Kyle's words: "For hidden zones, they can be new NEW transition zones too. These new
zones will still have the level range but maybe a skull next to them", "when I say new zones. I
mean actually new maps", "Open world will be 2.5x hp and 2.5x damage", "Quests can be in the zone,
but max of like 3 or 4....they're not quest hubs but they CAN have elite quests. I want the wonder
of exploring....and for good measure....I WANT to be rewarded for exploring."

Each is one painted map (playbook section 3), built from a SPEC below by the same recipe as Echo
Isles: analytic landforms -> tile grid AND painting from the same functions, so they can't drift.

  The Saltgrave        grey sandbars and drowned barrows in a cold sea
  The Glasswaste       a sealed red canyon where the sand has been fired to glass
  The Weeping Pines    a dead pine wood round a black mere, in a fog that never lifts

Every map's way out is its one portal; arriving puts you two tiles north of it.
"""
import math
import os

import numpy as np
from PIL import Image

from world.tilemap import Tilemap
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

DP = "assets/tiles/dungeon_props/"
BAKED = "assets/tiles/hidden/{}/baked"
HF = "assets/tiles/haunted_forest/props/"
ASHX = "assets/tiles/ashenvale_corruption/props/"
STV = "assets/tiles/stranglethorn/props/"
CP = "assets/tiles/coastal_props/"
VEG = "assets/tiles/vegetation/"
NG = "assets/tiles/naga_dungeon/"


def wob(gx, gy, ph=0.0):
    return (0.55 * np.sin(gx * 0.21 + gy * 0.13 + ph) + 0.35 * np.sin(gx * 0.47 - gy * 0.31 + 1.7 * ph)
            + 0.22 * np.sin(-gx * 0.83 + gy * 0.71 + 0.6 * ph))


def ell(gx, gy, cx, cy, rx, ry, rot=0.0):
    dx, dy = gx - cx, gy - cy
    if rot:
        r = math.radians(rot)
        c, s = math.cos(r), math.sin(r)
        dx, dy = c * dx + s * dy, -s * dx + c * dy
    return (1.0 - np.sqrt((dx / rx) ** 2 + (dy / ry) ** 2)) * min(rx, ry)


def poly_field(gx, gy, pts, amp=1.4, ph=0.0):
    """Signed distance to a closed polygon (tiles; >0 inside), its edge roughened. Lets a map's
    outline be any shape at all - a wedge, an L, a crescent - instead of a stamp of ellipses."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    closed = list(pts) + [pts[0]]
    d = seg_dist(gx, gy, closed)
    inside = np.zeros(np.shape(gx), bool)
    for (x0, y0), (x1, y1) in zip(closed, closed[1:]):
        cond = ((y0 > gy) != (y1 > gy))
        xin = (x1 - x0) * (gy - y0) / ((y1 - y0) if y1 != y0 else 1e-9) + x0
        inside ^= cond & (gx < xin)
    return np.where(inside, d, -d) + amp * wob(gx * 0.9, gy * 0.9, ph) + 0.6 * amp * wob(gx * 2.1, gy * 2.1, ph + 2)


def seg_dist(gx, gy, pts):
    best = np.full(np.shape(gx), 99.0)
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        dx, dy = bx - ax, by - ay
        t = np.clip(((gx - ax) * dx + (gy - ay) * dy) / (dx * dx + dy * dy or 1), 0.0, 1.0)
        best = np.minimum(best, np.hypot(gx - ax - t * dx, gy - ay - t * dy))
    return best


# ===================================================================================== SPECS
SPECS = {}

# THE SALTGRAVE. Sandbars in a grey sea, three barrows the sea came over, and a fourth, the King's,
# out on its own to the north. Shallows join them; everywhere else is cold deep water.
SPECS["The Saltgrave"] = dict(
    slug="saltgrave", W=100, H=86, region="Arathi East", seed=931,
    desc="A drowned barrow-field out past the last island: grey sand, grey water, and the old dead "
         "of the highlands, who never stopped guarding what was buried with them.",
    mode="islands", shore_w=3.0,
    land=[(50, 74, 15, 6, 0), (24, 54, 12, 8, 15), (78, 50, 12, 8, -20), (49, 42, 9, 5, 0),
          (51, 16, 14, 9, 5), (14, 26, 5, 4, 0), (86, 24, 6, 4, 0)],
    flats=[(50, 60, 4.5, 9), (36, 48, 9, 4.5), (64, 46, 9, 4.5), (50, 30, 4.5, 9),
           (19, 38, 4, 9), (82, 36, 4, 9)],
    rocks=[(22, 50, 3.4, 2.6), (80, 46, 3.2, 2.6), (51, 12, 4.2, 3.0), (60, 20, 1.8, 1.6),
           (40, 18, 1.8, 1.6)],
    roads=[],
    portal=(50, 78),
    giver=("hz_saltgrave_maud", (43, 73)),
    subzones=[("The Landing Bar", 34, 66, 32, 16), ("The West Barrow", 10, 44, 28, 20),
              ("The East Barrow", 64, 40, 28, 20), ("The Middle Bar", 38, 36, 22, 12),
              ("The King's Barrow", 34, 4, 34, 24)],
    materials={"land": ("echo_isles/materials/echo_wetsand", None),
               "grass": ("hillsbrad/materials/hb_dry", None),
               "barrow": ("hillsbrad/materials/hb_rocky", "hillsbrad/materials/hb_moss_rock"),
               "water_s": ("hillsbrad/materials/hb_sea_shallow", None),
               "water_d": ("hillsbrad/materials/hb_sea_deep", None),
               "rock": ("hillsbrad/materials/hb_cliff_a", "hillsbrad/materials/hb_cliff_b")},
    regions={"grass": [(24, 56, 8, 5), (78, 52, 8, 5), (51, 19, 10, 6)],
             "barrow": [(22, 51, 6, 4), (80, 47, 6, 4), (51, 13, 7, 5)]},
    tint=(0.86, 0.90, 0.95), dark=0.10,
    props=[
        ("stv_bleached_log", STV, 44, 76, 2, False), ("stv_fish_bones", STV, 57, 75, 2, False),
        ("stv_driftwood", STV, 38, 73, 2, False), ("skull_pile", DP, 26, 57, 3, False),
        ("sarcophagus", DP, 17, 55, 3, "core"), ("bbc_skull_pile", DP, 75, 54, 3, False),
        ("sarcophagus", DP, 84, 52, 3, "core"), ("stv_broken_mast", STV, 70, 48, 4, "core"),
        ("grotto_pirate_skeletons", DP, 46, 43, 3, False), ("stv_chain_heap", STV, 53, 43, 2, False),
        ("crypt_mausoleum", HF, 51, 22, 5, "core"), ("skull_pile", DP, 44, 21, 3, False),
        ("skull_pile", DP, 58, 21, 3, False), ("stv_shells", STV, 14, 27, 2, False),
        ("stv_boat_wreck", STV, 86, 25, 3, "core"),
    ],
)

# THE GLASSWASTE. A canyon the Kolkar never went into: whatever burned here burned hot enough to
# turn the sand to glass. Red walls all round, mesas inside, and fire still walking about.
SPECS["The Glasswaste"] = dict(
    slug="glasswaste", W=96, H=80, region="Durotar", seed=932,
    desc="A sealed red canyon behind Durotar's cliffs, where something burned so hot the sand "
         "turned to glass. It hasn't finished burning.",
    mode="canyon", shore_w=1.5,
    lakes=[], flats=[],
    open=[(48, 70, 9, 6, 0), (30, 50, 16, 11, 20), (64, 46, 15, 10, -15), (50, 30, 7, 5, 0),
          (58, 14, 20, 8, 5), (18, 27, 8, 7, 0), (82, 26, 7, 9, 10)],
    passes=[([(48, 70), (40, 60), (32, 52)], 6), ([(48, 70), (58, 58), (64, 48)], 5),
            ([(30, 50), (28, 36), (20, 28)], 5), ([(64, 46), (56, 34), (52, 26), (56, 16)], 6),
            ([(64, 46), (78, 36), (82, 26), (74, 14)], 5)],
    rocks=[(30, 48, 4, 3), (66, 44, 3, 4), (58, 14, 3, 2), (24, 56, 2, 2)],
    roads=[([(48, 74), (44, 62), (36, 52), (30, 40), (40, 32), (52, 26), (58, 16)], 2.2)],
    portal=(48, 76),
    giver=("hz_glasswaste_durek", (53, 70)),
    subzones=[("The Scorched Mouth", 34, 62, 28, 16), ("The Shard Fields", 8, 30, 36, 30),
              ("The Kiln Rise", 52, 30, 38, 30), ("Blister's Hollow", 40, 4, 40, 22)],
    materials={"land": ("vot_cluster/vot_clay_a", "vot_cluster/vot_clay_pebbles"),
               "glass": ("vot_cluster/vot_cinder", None),
               "dune": ("vot_cluster/vot_dune", None),
               "bone": ("vot_cluster/vot_bonesand", None),
               "road": ("vot_cluster/vot_hardpan", None),
               "water_s": ("vot_cluster/vot_water_shallow", None),
               "water_d": ("vot_cluster/vot_water_deep", None),
               "rock": ("vot_cluster/vot_cliff_a", None)},
    regions={"glass": [(24, 44, 14, 12), (60, 12, 14, 8), (76, 44, 10, 9)],
             "dune": [(44, 56, 12, 8)], "bone": [(60, 12, 6, 4)]},
    tint=(1.04, 0.92, 0.86), dark=0.06,
    props=[
        ("vot_dead_tree", DP, 40, 70, 4, "core"), ("vot_beast_ribcage", DP, 58, 66, 3, False),
        ("rf_lava_fissure", DP, 22, 40, 3, False), ("rf_obsidian_spikes", DP, 16, 52, 3, "core"),
        ("rf_lava_fissure", DP, 30, 50, 3, False), ("bbc_obsidian_spikes", DP, 66, 36, 3, "core"),
        ("rf_steam_vent", DP, 78, 46, 3, False), ("vot_mesa_pillar", DP, 58, 44, 5, "core"),
        ("rf_golem_husk", DP, 74, 28, 4, "core"), ("vot_beast_ribcage", DP, 56, 10, 3, False),
        ("rf_lava_pool", DP, 66, 12, 4, False), ("vot_scorpid_burrow", DP, 46, 18, 3, False),
        ("bbc_red_stalagmites", DP, 36, 22, 4, "core"),
    ],
)

# THE WEEPING PINES. A pine wood that died standing up, round a mere so still it shows the trees
# that aren't there any more. Fog, and something in the water that weeps.
SPECS["The Weeping Pines"] = dict(
    slug="weeping_pines", W=96, H=86, region="Silverpine North", seed=933,
    desc="A dead pine wood round a black mere, hidden in the folds of Silverpine. The fog never "
         "lifts, and on still nights something in the water weeps.",
    mode="canyon", shore_w=2.2,
    lakes=[(50, 40, 12, 8, 10), (72, 58, 4.5, 3, 0)],
    flats=[],
    open=[(48, 74, 12, 8, 0), (28, 52, 13, 16, 10), (50, 40, 21, 15, 10), (72, 58, 11, 9, -10),
          (28, 18, 12, 8, -15), (58, 14, 17, 8, 5), (82, 32, 7, 10, 0), (14, 34, 6, 7, 0)],
    passes=[([(48, 74), (36, 64), (30, 56)], 6), ([(48, 74), (62, 66), (70, 60)], 5),
            ([(28, 40), (26, 28)], 6), ([(38, 18), (48, 14)], 6), ([(70, 18), (80, 26)], 5),
            ([(82, 40), (78, 50)], 5), ([(20, 38), (16, 36)], 4)],
    rocks=[(22, 22, 3, 2), (86, 30, 2, 3)],
    roads=[([(48, 80), (46, 70), (34, 60), (28, 44), (28, 28), (40, 16), (58, 14), (74, 20), (82, 32)], 2.0)],
    portal=(48, 82),
    giver=("hz_pines_ilsabet", (55, 76)),
    subzones=[("The Fogbound Track", 30, 64, 36, 20), ("The Weeping Mere", 32, 26, 38, 30),
              ("The Hanging Wood", 8, 28, 24, 36), ("The Stillwater Shrine", 40, 6, 40, 20),
              ("The Drowned Copse", 60, 46, 26, 20)],
    materials={"land": ("silverpine/materials/sp_needle_mulch", "silverpine/materials/sp_pine_floor"),
               "moss": ("silverpine/materials/sp_cursed_ground", None),
               "bog": ("silverpine/materials/sp_bog_mud", "silverpine/materials/sp_peat"),
               "road": ("silverpine/materials/sp_gravel", None),
               "water_s": ("silverpine/materials/sp_pool_shallow", None),
               "water_d": ("silverpine/materials/sp_pool_deep", None),
               "rock": ("silverpine/materials/sp_cliff_a", "silverpine/materials/sp_rock_wall")},
    regions={"moss": [(20, 44, 12, 18), (60, 14, 14, 7)], "bog": [(52, 40, 20, 14), (70, 56, 10, 7)]},
    tint=(0.84, 0.90, 0.92), dark=0.14,
    props=[
        ("dead_pine_cluster", HF, 30, 74, 6, "core"), ("dead_pine_cluster", HF, 64, 72, 6, "core"),
        ("dead_pine_cluster", HF, 14, 36, 6, "core"), ("dead_pine_cluster", HF, 22, 54, 6, "core"),
        ("dead_pine_cluster", HF, 82, 46, 6, "core"), ("dead_pine_cluster", HF, 30, 14, 6, "core"),
        ("dead_pine_cluster", HF, 74, 10, 6, "core"), ("dead_pine_cluster", HF, 86, 60, 6, "core"),
        ("twisted_root_arch", HF, 26, 32, 5, "core"), ("bog_reeds_cluster", HF, 38, 44, 3, False),
        ("bog_reeds_cluster", HF, 62, 34, 3, False), ("bog_reeds_cluster", HF, 66, 60, 3, False),
        ("ashx_spirit_brazier", ASHX, 44, 14, 4, "core"), ("ashx_spirit_brazier", ASHX, 58, 14, 4, "core"),
        ("burned_house_ruin", HF, 74, 64, 6, "core"), ("crypt_mausoleum", HF, 51, 11, 5, "core"),
        ("vot_fallen_log", DP, 40, 62, 2, False),
        # the wood itself: dead pines standing in clumps all round the mere
        ("dead_pine_cluster", HF, 20, 46, 6, "core"), ("dead_pine_cluster", HF, 36, 50, 5, "core"),
        ("dead_pine_cluster", HF, 18, 62, 5, "core"), ("dead_pine_cluster", HF, 40, 30, 5, "core"),
        ("dead_pine_cluster", HF, 62, 28, 5, "core"), ("dead_pine_cluster", HF, 66, 48, 5, "core"),
        ("dead_pine_cluster", HF, 78, 62, 5, "core"), ("dead_pine_cluster", HF, 56, 76, 5, "core"),
        ("dead_pine_cluster", HF, 38, 78, 5, "core"), ("dead_pine_cluster", HF, 22, 22, 5, "core"),
        ("dead_pine_cluster", HF, 66, 14, 5, "core"), ("dead_pine_cluster", HF, 84, 38, 5, "core"),
        ("dead_pine_cluster", HF, 12, 34, 5, "core"), ("dead_pine_cluster", HF, 34, 18, 5, "core"),
    ],
)


# THE TANGLEWOOD SHOALS. Reached from a secret island off Echo Isles (Kyle asked for this one by
# shape: "first skull zone is from a hidden island off the coast....within that NEW skull zone, the
# frontier zone entrance is hidden behind a massive tree"). Mangrove islets in green water round one
# big island, and on its north shore, backed against the rock, a tree older than the Darkspear.
EP = "assets/tiles/echo_isles/props/"
SPECS["The Tanglewood Shoals"] = dict(
    slug="tanglewood_shoals", W=104, H=90, region="Echo Isles", seed=934,
    desc="Mangrove islets far out past the Echo Isles, in water gone green with sap. The trolls "
         "have a word for this place, and they don't say it.",
    mode="islands", shore_w=3.0,
    land=[(52, 80, 12, 6, 0), (52, 40, 22, 15, 0), (20, 54, 10, 7, 10), (86, 48, 10, 8, -10),
          (22, 18, 9, 6, 0), (84, 16, 9, 6, 0)],
    flats=[(52, 66, 4.5, 9), (35, 50, 8, 4.5), (70, 46, 8, 4.5), (21, 35, 4.5, 10), (85, 31, 4.5, 10)],
    rocks=[(52, 20, 11, 5), (38, 30, 3, 2.5), (68, 31, 3, 2.5)],
    roads=[],
    portal=(52, 84),
    giver=("hz_tangle_kojira", (46, 78)),
    great_tree=("stv_tree_buttress", STV, 52, 34, 13),
    tree_leads_to="The World-Root Hollow",
    subzones=[("The Mangrove Landing", 38, 72, 28, 16), ("The Rootward Isle", 28, 22, 48, 36),
              ("The West Tangle", 8, 44, 24, 20), ("The East Tangle", 74, 38, 24, 20),
              ("The Northern Shoals", 10, 8, 86, 18)],
    materials={"land": ("echo_isles/materials/echo_jungle_a", "echo_isles/materials/echo_jungle_b"),
               "sand": ("echo_isles/materials/echo_wetsand", None),
               "mud": ("echo_isles/materials/vot_mudshore", None),
               "water_s": ("vot_cluster/vot_water_shallow", None),
               "water_d": ("vot_cluster/vot_water_deep", None),
               "rock": ("echo_isles/materials/echo_rock_a", "echo_isles/materials/echo_rock_b")},
    regions={"sand": [(52, 80, 12, 6)], "mud": [(20, 54, 9, 6), (86, 48, 9, 7), (52, 50, 12, 5)]},
    tint=(0.82, 0.98, 0.86), dark=0.12,
    props=[
        ("stv_mangrove", STV, 40, 80, 5, "core"), ("stv_mangrove", STV, 63, 78, 5, "core"),
        ("stv_palm_young", STV, 58, 82, 4, "core"), ("stv_fern_clump", STV, 44, 82, 2, False),
        ("stv_tree_vined", STV, 36, 44, 7, "core"), ("stv_tree_vined", STV, 68, 46, 7, "core"),
        ("stv_tree_strangler", STV, 40, 52, 6, "core"), ("stv_tree_strangler", STV, 66, 52, 6, "core"),
        ("stv_root_tangle", STV, 46, 47, 3, False), ("stv_root_tangle", STV, 60, 44, 3, False),
        ("stv_troll_idol_head", STV, 52, 52, 4, "core"), ("stv_moss_curtain", STV, 34, 38, 4, False),
        ("stv_mangrove", STV, 16, 56, 5, "core"), ("stv_mangrove", STV, 24, 50, 5, "core"),
        ("stv_lily_pads", STV, 27, 58, 2, False), ("stv_mangrove", STV, 90, 50, 5, "core"),
        ("stv_tree_leaning", STV, 82, 45, 6, "core"), ("stv_stump_fungus", STV, 88, 53, 2, False),
        ("stv_tree_cluster", STV, 20, 18, 6, "core"), ("stv_troll_obelisk", STV, 26, 16, 4, "core"),
        ("stv_tree_cluster", STV, 86, 16, 6, "core"), ("stv_turtle_shell", STV, 80, 18, 2, False),
    ],
)


# THE DROWNED IDOLS. A lagoon the jungle closed over: the Gurubashi sank their old gods here when
# the new ones took over, and the idols are still looking up out of the water.
SFP = "assets/tiles/shimmering_flats/props/"
SPECS["The Drowned Idols"] = dict(
    slug="drowned_idols", W=100, H=88, region="Northern Stranglethorn", seed=935,
    desc="A jungle lagoon behind the cliffs of Stranglethorn, where the Gurubashi drowned the gods "
         "they stopped praying to. The gods haven't stopped listening.",
    materials={"land": ("stranglethorn/materials/stv_jungle", "stranglethorn/materials/stv_jungle_b"),
               "mud": ("stranglethorn/materials/stv_mud", None),
               "ruin": ("stranglethorn/materials/stv_ruin", None),
               "water_s": ("stranglethorn/materials/stv_sea_s", None),
               "water_d": ("stranglethorn/materials/stv_sea_d", None),
               "rock": ("stranglethorn/materials/stv_cliff_a", "stranglethorn/materials/stv_cliff_b")},
    regions={"ruin": [(50, 40, 7, 5), (50, 12, 6, 4), (24, 56, 5, 4), (76, 58, 5, 4)],
             "mud": [(50, 78, 10, 4)]},
    tint=(0.86, 0.96, 0.90), dark=0.12,
    mode="islands", shore_w=3.0,
    # AN ATOLL. A ring of jungle round a lagoon, broken where the sea comes through, and out in the
    # lagoon the islets the Gurubashi sank their gods by. Nothing like the open sandbars elsewhere.
    land=[(52, 40, 6, 5, 0), (38, 30, 4, 3, 0), (66, 50, 4, 3, 0)],
    atoll_poly=[([(14, 30), (30, 12), (58, 8), (82, 18), (90, 40), (80, 62), (60, 72), (36, 70), (18, 56)],
                 7, [(15, 44, 4.5)])],
    flats=[(52, 58, 3.5, 12), (45, 35, 7, 3), (59, 45, 7, 3)],
    rocks=[(30, 12, 2.5, 2), (86, 30, 2.5, 2)],
    roads=[],
    portal=(50, 73),
    giver=("hz_idols_fizzle", (44, 71)),
    subzones=[("The Idol Landing", 30, 62, 44, 16), ("The Western Idols", 6, 20, 22, 46),
              ("The Eastern Idols", 74, 20, 22, 46), ("The Jade Isles", 24, 2, 62, 16),
              ("The Sunken Altar", 32, 24, 14, 12), ("The Last God's Isle", 44, 32, 18, 18)],
    props=[
        ("stv_troll_idol_head", STV, 38, 32, 3, "core"), ("stv_troll_idol_head", STV, 66, 52, 3, "core"),
        ("stv_troll_serpent_head", STV, 52, 40, 4, "core"), ("stv_troll_altar", STV, 54, 43, 3, "core"),
        ("stv_troll_obelisk", STV, 16, 40, 5, "core"), ("stv_troll_obelisk", STV, 84, 44, 5, "core"),
        ("stv_troll_column", STV, 30, 14, 5, "core"), ("stv_troll_column", STV, 70, 14, 5, "core"),
        ("stv_troll_column_fallen", STV, 20, 52, 3, False), ("stv_mangrove", STV, 36, 72, 5, "core"),
        ("stv_tree_vined", STV, 64, 74, 6, "core"), ("stv_tree_strangler", STV, 18, 28, 6, "core"),
        ("stv_tree_strangler", STV, 82, 28, 6, "core"), ("stv_troll_skull_pile", STV, 50, 12, 3, False),
        ("stv_palm_young", STV, 76, 66, 4, "core"), ("stv_palm_young", STV, 24, 66, 4, "core"),
    ],
)

# THE BURIED CARAVAN. A whole trading caravan, and the town it was going to, under the dunes in a
# bowl of sandstone. The sand moves at night. Things walk out of it.
SPECS["The Buried Caravan"] = dict(
    slug="buried_caravan", W=100, H=84, region="Northern Tanaris", seed=936,
    desc="A bowl of sandstone off the Tanaris trade road where a whole caravan, and the town it was "
         "bound for, went under the dunes in a single night. They're still trying to arrive.",
    materials={"land": ("shimmering_flats/materials/tan_sand_gold", None),
               "dune": ("shimmering_flats/materials/tan_dune_ripple", None),
               "paving": ("shimmering_flats/materials/tan_flagstone_buried", None),
               "road": ("shimmering_flats/materials/tan_wadi_gravel", None),
               "water_s": ("vot_cluster/vot_water_shallow", None),
               "water_d": ("vot_cluster/vot_water_deep", None),
               "rock": ("shimmering_flats/materials/tan_sandstone_floor", None)},
    regions={"dune": [(28, 52, 12, 9), (82, 24, 7, 7)], "paving": [(70, 50, 12, 8), (50, 30, 12, 7), (50, 10, 8, 4)]},
    tint=(1.02, 0.96, 0.88), dark=0.08,
    mode="canyon", shore_w=1.5,
    # A BURIED TOWN. Open dunes, and in the north the roofs of the town the caravan was bound for,
    # standing up out of the sand in rows, so the streets between them are still streets.
    lakes=[], flats=[],
    open=[],
    outline=[[(6, 34), (16, 18), (36, 10), (60, 10), (84, 16), (94, 32), (90, 52), (78, 44), (62, 36),
              (42, 38), (28, 48), (30, 62), (42, 70), (52, 74), (58, 80), (44, 82), (26, 74), (12, 62), (6, 48)]],
    passes=[([(50, 84), (48, 74)], 8)],
    rocks=[(14, 46, 3, 3)],
    rock_grid=[(28, 16, 76, 28, 8, 2.6, (3, 7))],
    roads=[([(50, 80), (40, 70), (28, 56), (22, 40), (34, 24), (52, 20), (76, 24), (88, 36)], 2.2)],
    portal=(50, 81),
    giver=("hz_caravan_rizzo", (46, 77)),
    subzones=[("The Last Dune", 30, 64, 32, 20), ("The Wagon Graves", 4, 36, 26, 30),
              ("The Drowned Market", 62, 24, 34, 30), ("The Buried Gate", 24, 10, 38, 24),
              ("The Caravan Master's Rest", 62, 6, 30, 16)],
    props=[
        ("vot_broken_cart", DP, 38, 66, 3, "core"), ("tan_skeleton", SFP, 50, 72, 2, False),
        ("tan_dead_palm", SFP, 14, 54, 5, "core"), ("vot_broken_cart", DP, 20, 48, 3, "core"),
        ("sf_wheel_stack", SFP, 12, 40, 3, "core"), ("sf_crate_stack", SFP, 82, 30, 3, "core"),
        ("tan_ruin_block", SFP, 88, 44, 3, "core"), ("tan_obelisk", SFP, 70, 12, 5, "core"),
        ("tan_obelisk", SFP, 82, 14, 5, "core"), ("tan_skeleton", SFP, 66, 40, 2, False),
        ("tan_thorn_scrub", SFP, 30, 58, 2, False),
    ],
)


EK = "assets/tiles/eastern_kingdoms/props/"
BR = "assets/tiles/barrens/props/"
AV = "assets/tiles/ashenvale/props/"
UF = "assets/tiles/undead_farmland/props/"

# THE SUNKEN KRAAL. A sinkhole in the Barrens that swallowed a whole quillboar kraal, thorn-walls and
# all. The quillboar down here never stopped worshipping, and never stopped dying.
SPECS["The Sunken Kraal"] = dict(
    slug="sunken_kraal", W=96, H=84, region="Central Barrens", seed=937,
    desc="A sinkhole under the Barrens that swallowed a quillboar kraal whole. The thorns kept "
         "growing in the dark, and so did whatever the quillboar were praying to.",
    materials={"land": ("vot_cluster/vot_clay_a", "vot_cluster/vot_clay_pebbles"),
               "bone": ("vot_cluster/vot_bonesand", None),
               "burrow": ("vot_cluster/vot_burrow", None),
               "road": ("vot_cluster/vot_hardpan", None),
               "water_s": ("vot_cluster/vot_water_shallow", None),
               "water_d": ("vot_cluster/vot_water_deep", None),
               "rock": ("vot_cluster/vot_cliff_a", None)},
    regions={"bone": [(70, 56, 10, 8), (48, 10, 7, 4)], "burrow": [(26, 56, 10, 8), (22, 20, 8, 6)]},
    tint=(0.96, 0.90, 0.84), dark=0.16,
    mode="canyon", shore_w=1.6,
    # ONE SINKHOLE, FOUR LEDGES. A round pit with ledges stepping down to a pool in the middle; every
    # ledge wall has one gate, each on a different side, so the way down goes round and round.
    lakes=[(57, 44, 4, 3, 0)], flats=[],
    open=[],
    outline=[[(12, 30), (22, 12), (42, 8), (58, 14), (74, 10), (88, 24), (86, 44), (78, 58), (62, 70),
              (54, 76), (42, 76), (30, 66), (16, 56), (10, 42)]],
    passes=[([(48, 84), (48, 72)], 8)],
    rock_rings=[(50, 40, 30, 22, 2.2, [100]), (54, 42, 20, 14, 2.0, [300]), (56, 44, 11, 7, 2.0, [150])],
    rocks=[],
    roads=[],
    portal=(48, 81),
    giver=("hz_kraal_brannoc", (51, 78)),
    subzones=[("The Sinkhole Floor", 38, 74, 22, 10), ("The Thornwalls", 8, 6, 80, 70),
              ("The Bone Pens", 21, 17, 54, 54), ("The Drowned Shrine-Pool", 31, 27, 34, 34),
              ("The Thorn-Mother's Seat", 38, 34, 20, 20)],
    props=[
        ("br_quilboar_hut", BR, 20, 40, 4, "core"), ("br_quilboar_hut", BR, 30, 20, 4, "core"),
        ("br_quilboar_hut", BR, 70, 16, 4, "core"), ("br_quilboar_hut", BR, 82, 36, 4, "core"),
        ("br_quilboar_hut", BR, 72, 60, 4, "core"), ("vot_totem_pole", DP, 68, 55, 4, "core"),
        ("vot_totem_pole", DP, 34, 54, 4, "core"), ("vot_totem_pole", DP, 34, 30, 4, "core"),
        ("vot_totem_pole", DP, 70, 30, 4, "core"), ("rf_sacrificial_altar", DP, 57, 40, 3, "core"),
        ("br_razorfen_bramble_gate", BR, 48, 74, 5, False), ("br_kodo_skeleton", BR, 26, 60, 3, False),
        ("bbc_skull_pile", DP, 50, 12, 3, False), ("vot_beast_ribcage", DP, 16, 32, 3, False),
    ],
)

# THE MOONLESS GLADE. A grove in Ashenvale where the moon has never been seen. The night elves
# sealed it with their own hands, and wrote nothing down about why.
SPECS["The Moonless Glade"] = dict(
    slug="moonless_glade", W=96, H=86, region="Ashenvale West", seed=938,
    desc="A grove behind Ashenvale's oldest trees where the moon has never been seen. The "
         "Kaldorei sealed it long ago and wrote down nothing about why.",
    materials={"land": ("ashenvale/materials/av_forest_floor", "ashenvale/materials/av_needle_mulch"),
               "night": ("ashenvale/materials/av_nightmare_glade", None),
               "fern": ("ashenvale/materials/av_fern_floor", None),
               "road": ("ashenvale/materials/av_mossy_cobble", None),
               "water_s": ("ashenvale/materials/av_moon_water", None),
               "water_d": ("ashenvale/materials/av_lake_deep", None),
               "rock": ("ashenvale/materials/av_cliff_a", "ashenvale/materials/av_cliff_b")},
    regions={"night": [(72, 58, 10, 9), (50, 8, 8, 4)], "fern": [(26, 58, 10, 9), (18, 26, 7, 7)]},
    tint=(0.78, 0.82, 1.0), dark=0.22,
    mode="canyon", shore_w=1.8,
    # ONE LONG WAY IN. A single gorge that winds back and forth across the map, a dark pool where
    # it widens, side pockets you'd miss, and the sealed shrine at the very end of it.
    lakes=[(40, 40, 4, 2.6, 0), (73, 17, 3.6, 2.4, 0)], flats=[],
    open=[(12, 60, 5, 4, 0), (62, 54, 5, 4, 0), (88, 36, 4, 5, 0), (22, 8, 9, 5, 0)],
    passes=[([(48, 84), (44, 74), (28, 68), (16, 56), (20, 44), (38, 38), (58, 46), (74, 42), (84, 30),
              (74, 16), (56, 12), (40, 18), (28, 10)], 9),
            ([(62, 46), (62, 54)], 4), ([(84, 32), (88, 36)], 4), ([(14, 58), (12, 60)], 4)],
    rocks=[],
    roads=[],
    portal=(48, 83),
    giver=("hz_glade_ithrael", (47, 78)),
    subzones=[("The Shadowed Path", 30, 62, 30, 24), ("The Silent Grove", 4, 36, 28, 28),
              ("The Dark Pool", 30, 30, 30, 22), ("The Twisted Hollow", 56, 22, 36, 34),
              ("The Sealed Shrine", 8, 2, 30, 16)],
    props=[
        ("canopy_tree_cluster", AV, 36, 80, 6, "core"), ("canopy_tree_cluster", AV, 58, 76, 6, "core"),
        ("ash_elf_statue_head", AV, 12, 62, 4, "core"), ("ash_moon_rune_stone", AV, 22, 48, 3, "core"),
        ("ash_glow_mushroom_ring", AV, 44, 42, 2, False), ("dead_corrupted_tree", AV, 62, 50, 6, "core"),
        ("dead_corrupted_tree", AV, 76, 46, 6, "core"), ("ash_root_curtain", AV, 88, 34, 4, False),
        ("ash_elven_ruin_wall", AV, 64, 14, 4, "core"), ("ash_moon_sigil_stone", AV, 46, 14, 3, "core"),
        ("ash_elune_statue", AV, 20, 7, 5, "core"), ("ash_root_arch", AV, 30, 12, 5, False),
        ("dead_corrupted_tree", AV, 28, 34, 6, "core"),
    ],
)

# THE STORMCRAG. A high table of moor above Arathi that's always under a storm. Old stones stand
# in rings up there, and the lightning comes down on them like it's being called.
SPECS["The Stormcrag"] = dict(
    slug="stormcrag", W=100, H=84, region="Arathi Central", seed=939,
    desc="A storm-wrapped table of moor high above the Arathi Highlands, ringed with standing "
         "stones the lightning keeps coming back to.",
    materials={"land": ("hillsbrad/materials/hb_meadow", "hillsbrad/materials/hb_meadow2"),
               "rocky": ("hillsbrad/materials/hb_rocky", None),
               "heath": ("hillsbrad/materials/hb_dry", None),
               "water_s": ("hillsbrad/materials/hb_pool_shallow", None),
               "water_d": ("hillsbrad/materials/hb_pool_deep", None),
               "rock": ("hillsbrad/materials/hb_cliff_a", "hillsbrad/materials/hb_cliff_b")},
    regions={"rocky": [(50, 28, 10, 7), (50, 8, 8, 4)], "heath": [(28, 52, 12, 9), (72, 52, 11, 9)]},
    tint=(0.84, 0.86, 0.96), dark=0.18,
    mode="canyon", shore_w=1.6,
    # A TABLE CUT BY CHASMS. One great plateau, and the storm has split it: deep clefts run through
    # it and what's left is a lattice of ridges and stone bridges. Two stone circles stand on it.
    lakes=[(30, 66, 3.5, 2.6, 0)], flats=[],
    open=[],
    outline=[[(30, 80), (20, 70), (14, 56), (18, 44), (30, 36), (36, 22), (48, 10), (62, 6), (80, 8),
              (90, 18), (86, 30), (74, 38), (68, 52), (58, 62), (54, 72), (58, 80)]],
    passes=[([(50, 84), (46, 74)], 8)],
    rocks=[(28, 58, 4, 6), (44, 46, 5, 3), (56, 30, 4, 6), (70, 22, 6, 3), (40, 26, 3, 4), (62, 44, 3, 4)],
    rock_rings=[(26, 48, 5.5, 1.3, [0, 90, 180, 270]), (64, 16, 5.5, 1.3, [45, 135, 225, 315])],
    roads=[],
    portal=(50, 81),
    giver=("hz_storm_halvard", (46, 76)),
    subzones=[("The Crag Path", 30, 64, 32, 20), ("The West Ring", 10, 38, 30, 26),
              ("The East Ring", 54, 6, 22, 22), ("The Thunder Table", 30, 18, 30, 30),
              ("The Calling Stone", 74, 4, 20, 16)],
    props=[
        ("vot_mesa_pillar", DP, 26, 43, 4, "core"), ("vot_mesa_pillar", DP, 26, 54, 4, "core"),
        ("vot_mesa_pillar", DP, 59, 13, 4, "core"), ("vot_mesa_pillar", DP, 69, 21, 4, "core"),
        ("ek_dead_oak", EK, 38, 72, 5, "core"), ("ek_thorn_bush", EK, 54, 68, 2, False),
        ("vot_trail_cairn", DP, 34, 32, 3, "core"), ("vot_trail_cairn", DP, 52, 20, 3, "core"),
        ("bbc_rune_pillar", DP, 82, 13, 5, "core"), ("bbc_rune_pillar", DP, 77, 10, 4, "core"),
    ],
)

# THE ASHEN ORCHARD. Before the plague, Tirisfal's best apples came from an orchard nobody can find
# any more. It's still there, behind the hills. The trees still fruit. Nobody should eat it.
SPECS["The Ashen Orchard"] = dict(
    slug="ashen_orchard", W=92, H=80, region="Western Tirisfal", seed=940,
    desc="Tirisfal's lost orchard, folded away behind the hills. The plague got here first, and "
         "the trees still fruit for the dead who tend them.",
    materials={"land": ("tirisfal/materials/tf_dead_grass", "tirisfal/materials/tf_withered_meadow"),
               "plague": ("tirisfal/materials/tf_plague_ground", None),
               "leaf": ("tirisfal/materials/tf_leaf_litter", None),
               "road": ("tirisfal/materials/tf_old_cobble", None),
               "water_s": ("tirisfal/materials/tf_pond_shallow", None),
               "water_d": ("tirisfal/materials/tf_plague_slime", None),
               "rock": ("tirisfal/materials/tf_cliff_a", "tirisfal/materials/tf_cliff_b")},
    regions={"plague": [(66, 48, 12, 9), (46, 24, 10, 6)], "leaf": [(26, 48, 12, 9)]},
    tint=(0.92, 0.94, 0.82), dark=0.14,
    mode="canyon", shore_w=1.6,
    # PLANTED IN ROWS. An orchard is a grid, and walking a dead one row by row is the whole feeling
    # of the place: long straight lanes of grey trees, the cider house at the end of them.
    lakes=[(78, 32, 4, 2.6, 0)], flats=[],
    open=[],
    outline=[[(8, 14), (54, 10), (60, 24), (84, 26), (86, 58), (66, 62), (58, 72), (36, 72), (28, 60), (10, 58)]],
    passes=[([(46, 80), (46, 68)], 8)],
    rocks=[],
    roads=[([(46, 78), (46, 56), (46, 20)], 2.2), ([(12, 36), (80, 40)], 1.8)],
    prop_rows=[("dead_tree_bare", UF, 14, 18, 40, 52, 6, 6, 4)],
    portal=(46, 77),
    giver=("hz_orchard_marta", (49, 74)),
    subzones=[("The Orchard Gate", 32, 62, 28, 18), ("The Grey Rows", 8, 14, 36, 46),
              ("The Cider House", 56, 24, 32, 38), ("The Old Tree", 40, 6, 22, 16)],
    props=[
        ("burned_house_ruin", "assets/tiles/haunted_forest/props/", 72, 46, 6, "core"), ("ek_plague_cauldron", EK, 64, 52, 3, "core"),
        ("ek_haystack", EK, 80, 52, 3, False), ("ek_farm_cart", EK, 40, 66, 3, "core"),
        ("ek_scarecrow", EK, 54, 60, 4, "core"), ("ek_willow", EK, 52, 16, 7, "core"),
        ("gravestone_cluster", UF, 44, 14, 3, False), ("ek_farm_well", EK, 66, 34, 3, "core"),
        ("ek_farm_fence", EK, 82, 44, 3, False),
    ],
)


# ============================================================================== THE LANDFORMS
ASP = "assets/tiles/aspen/props/"
STP = "assets/tiles/stonetalon/props/"

# THE PAINTED SPRINGS. A whole caldera of hot ground came through with the Integration and set
# itself down inside Stonetalon: boiling pools coloured like a bruise healing, sinter flats, mud
# that breathes, a geyser that keeps its own time, and a herd that grazes between them all.
SPECS["The Painted Springs"] = dict(
    slug="painted_springs", W=108, H=90, region="Stonetalon West", seed=941,
    desc="A caldera of boiling springs and steaming flats that came through the Integration whole. "
         "The pools are rings of colour round water so clear it looks like nothing's in it.",
    materials={"land": ("aspen/materials/asp_grass_dry", "aspen/materials/asp_grass_summer"),
               "sinter": ("stonetalon/materials/st_pumice_gravel", None),
               "sulphur": ("stonetalon/materials/st_sulphur", None),
               "mud": ("stonetalon/materials/st_mudflow", None),
               "steam": ("stonetalon/materials/st_steaming_ground", None),
               "burnt": ("aspen/materials/asp_char_ground", None),
               "water_s": ("stonetalon/materials/st_crater_shallow", None),
               "water_d": ("stonetalon/materials/st_crater_deep", None),
               "rock": ("stonetalon/materials/st_granite_cliff", "stonetalon/materials/st_basalt_cliff")},
    regions={"sinter": [(30, 40, 13, 11), (22, 25, 8, 6), (55, 17, 10, 7), (40, 54, 6, 4)],
             "sulphur": [(46, 26, 4, 3), (18, 48, 4, 3)],
             "mud": [(15, 19, 8, 6), (12, 58, 5, 4)],
             "steam": [(52, 70, 11, 6)], "burnt": [(88, 16, 11, 10)]},
    tint=(1.0, 0.98, 0.95), dark=0.06,
    mode="canyon", shore_w=1.6,
    # A CALDERA FLOOR, NOT A BOWL. The rim is broken and the floor runs off into bays: the boiling
    # pools in the west, the herd's meadow in the east, the mud in the north-west corner, the
    # burnt lodgepoles in the north-east, and the river crossing all of it on a long diagonal.
    prismatic=True,
    lakes=[(30, 40, 7.5, 5.8, 15), (20, 52, 2.8, 2.3, 0), (41, 50, 2.0, 1.8, 0), (24, 27, 3.0, 2.2, -20),
           (45, 31, 2.0, 1.7, 0), (61, 21, 2.4, 2.0, 0), (34, 22, 1.6, 1.4, 0)],
    rivers=[([(100, 22), (88, 25), (76, 33), (68, 45), (60, 54), (50, 61), (36, 63), (22, 61), (10, 57)], 3.0)],
    flats=[],
    open=[],
    outline=[[(44, 88), (40, 78), (26, 74), (12, 66), (6, 52), (13, 39), (8, 24), (19, 11), (37, 7), (52, 3),
              (71, 8), (88, 5), (101, 15), (99, 32), (90, 44), (99, 57), (93, 72), (76, 79), (62, 78), (58, 88)]],
    passes=[([(52, 90), (52, 76)], 8)],
    rocks=[(79, 61, 4, 3), (71, 15, 3, 4), (62, 37, 3, 2)],
    rock_rings=[(54, 13, 5.0, 1.2, [270]), (14, 19, 4.4, 1.3, [20])],
    roads=[],
    portal=(52, 87),
    giver=("hz_springs_dempsey", (48, 82)),
    subzones=[("The Steaming Mouth", 36, 64, 34, 24), ("The Painted Pools", 10, 28, 42, 30),
              ("The Grazing Flats", 64, 40, 36, 36), ("The Mud Pots", 4, 8, 26, 22),
              ("The Clockwork Geyser", 40, 2, 28, 22), ("The Burnt Lodgepoles", 74, 2, 30, 26)],
    props=[
        ("st_steam_vents", STP, 46, 70, 3, False), ("st_fumarole", STP, 60, 72, 4, "core"),
        ("st_steam_vents", STP, 40, 66, 3, False), ("st_pumice_pile", STP, 58, 66, 3, "core"),
        ("asp_pine_tall", ASP, 70, 74, 8, "core"), ("asp_pine_young", ASP, 34, 74, 5, "core"),
        ("asp_elk_skull", ASP, 18, 44, 2, False), ("st_steam_vents", STP, 38, 34, 3, False),
        ("st_steam_vents", STP, 24, 33, 3, False), ("st_fumarole", STP, 47, 24, 4, "core"),
        ("st_cinder_cone", STP, 54, 15, 5, "core"),
        ("asp_pine_tall", ASP, 86, 46, 8, "core"), ("asp_pine_tall", ASP, 94, 64, 8, "core"),
        ("asp_pine_young", ASP, 72, 52, 5, "core"), ("asp_grass_tussock", ASP, 80, 56, 2, False),
        ("asp_boulder_lichen", ASP, 88, 58, 3, "core"), ("asp_elk_skull", ASP, 76, 66, 2, False),
        ("asp_snag_charred", ASP, 84, 14, 7, "core"), ("asp_snag_charred", ASP, 92, 22, 6, "core"),
        ("asp_stump_burned", ASP, 80, 22, 2, False), ("asp_snag_charred", ASP, 96, 12, 7, "core"),
        ("asp_trunk_snapped", ASP, 88, 30, 3, False), ("asp_pine_young", ASP, 78, 10, 4, "core"),
        ("st_steam_vents", STP, 12, 24, 3, False), ("st_pumice_pile", STP, 20, 14, 3, "core"),
        ("asp_pine_bent", ASP, 10, 46, 6, "core"), ("asp_pine_tall", ASP, 8, 32, 8, "core"),
    ],
)

STV_P = "assets/tiles/stranglethorn/props/"
VEG_P = "assets/tiles/vegetation/"

# THE COAL FOREST. Under the basin, through ground that shouldn't open, a forest from before
# forests: black water, ferns as tall as houses, scale-trunked trees, and things with too many legs
# that grew big because the air let them. The air is thick enough to drink.
SPECS["The Coal Forest"] = dict(
    slug="coal_forest", W=110, H=96, region="Stonetalon West", seed=942,
    desc="A drowned forest of giant ferns and scaled trunks over black water, older than anything "
         "that has ever been alive in Azeroth. The air is so thick it's warm in the lungs.",
    materials={"land": ("stonetalon/materials/st_wet_moss", "stranglethorn/materials/stv_fern"),
               "fern": ("stonetalon/materials/st_sword_ferns", None),
               "roots": ("stranglethorn/materials/stv_root", None),
               "rot": ("stranglethorn/materials/stv_rot", None),
               "water_s": ("stranglethorn/materials/stv_swamp", None),
               "water_d": ("stranglethorn/materials/stv_swamp", None),
               "rock": ("stranglethorn/materials/stv_canopy", "stranglethorn/materials/stv_jungle")},
    regions={"fern": [(26, 66, 11, 8), (74, 30, 10, 7), (56, 86, 8, 4), (90, 64, 7, 6)],
             "roots": [(40, 30, 9, 6), (60, 12, 11, 5), (14, 40, 6, 7)],
             "rot": [(80, 46, 8, 6), (22, 20, 6, 5), (64, 70, 6, 4)]},
    tint=(0.90, 1.02, 0.86), dark=0.12, deep_tint=(0.30, 0.34, 0.26),
    mode="canyon", shore_w=1.5,
    # A FOREST STANDING IN WATER. The ground is what the roots hold up; black channels wind through
    # it and open into pools too deep to wade, and the thickets between are so dense they might as
    # well be walls, so the way through bends round them. No cliffs: the edge is forest.
    lakes=[(56, 53, 9.5, 6.0, 10), (20, 25, 5.0, 3.6, -15), (88, 44, 4.6, 6.0, 0), (71, 18, 4.0, 3.0, 20),
           (36, 46, 3.4, 2.6, 0), (14, 60, 3.0, 2.4, 0), (84, 78, 3.2, 2.4, 0)],
    rivers=[([(104, 38), (90, 47), (76, 51), (62, 55), (46, 60), (30, 58), (12, 51)], 5.0, 1.1),
            ([(56, 58), (54, 68), (47, 78), (38, 84)], 4.2, 1.0),
            ([(20, 28), (28, 36), (36, 46)], 4.0, 0.9),
            ([(71, 18), (80, 30), (88, 44)], 3.6, 0.9)],
    # the fords: where the channels run shallow enough to wade, and the only places they do
    flats=[(30, 58, 3.0, 3.5), (76, 51, 3.0, 3.5), (97, 42, 3.0, 3.0), (51, 71, 3.5, 2.6), (27, 36, 3.0, 3.0),
           (81, 31, 3.0, 3.0), (14, 51, 2.6, 2.6)],
    open=[],
    outline=[[(48, 95), (30, 88), (14, 80), (6, 62), (10, 44), (5, 28), (14, 12), (32, 5), (52, 8), (70, 4),
              (92, 8), (104, 22), (100, 40), (106, 56), (98, 74), (84, 86), (64, 88), (62, 95)]],
    passes=[([(55, 96), (55, 86)], 8)],
    rocks=[(32, 72, 6, 4), (76, 63, 7, 5), (50, 40, 5, 7), (24, 44, 4, 5), (80, 28, 6, 4), (42, 18, 5, 3),
           (96, 56, 3, 6)],
    roads=[],
    portal=(55, 91),
    giver=("hz_coal_vesna", (60, 87)),
    subzones=[("The Drowned Hummocks", 30, 62, 50, 32), ("The Scale-Tree Stand", 4, 30, 30, 40),
              ("The Black Water", 40, 42, 32, 22), ("The Griffinfly Reach", 66, 22, 40, 40),
              ("The Coal Seam", 10, 6, 34, 24), ("The First Grove", 44, 2, 34, 18)],
    props=[
        ("stv_tree_fern", STV_P, 47, 88, 7, "core"), ("stv_tree_fern", STV_P, 67, 84, 8, "core"),
        ("st_ferns_big", STP, 52, 82, 3, False), ("stv_tree_fern", STV_P, 30, 80, 8, "core"),
        ("stv_tree_fern", STV_P, 40, 72, 6, "core"), ("st_nurse_log", STP, 68, 76, 3, False),
        ("stv_tree_fern", STV_P, 70, 70, 9, "core"), ("stv_tree_fern", STV_P, 21, 68, 9, "core"),
        ("stv_tree_fern", STV_P, 26, 70, 10, "core"), ("st_ferns_big", STP, 22, 74, 3, False),
        ("stv_tree_fern", STV_P, 12, 40, 10, "core"), ("stv_tree_fern", STV_P, 16, 34, 9, "core"),
        ("st_moss_boulder", STP, 30, 30, 3, "core"), ("stv_tree_fern", STV_P, 36, 34, 9, "core"),
        ("stv_tree_fern", STV_P, 60, 40, 8, "core"), ("st_nurse_log", STP, 44, 50, 3, False),
        ("stv_tree_fern", STV_P, 76, 42, 10, "core"), ("stv_tree_fern", STV_P, 92, 66, 9, "core"),
        ("st_giant_snag", STP, 84, 58, 9, "core"), ("stv_tree_fern", STV_P, 68, 30, 9, "core"),
        ("stv_tree_fern", STV_P, 92, 20, 10, "core"), ("st_ferns_big", STP, 74, 34, 3, False),
        ("stv_tree_fern", STV_P, 24, 14, 9, "core"), ("st_giant_snag", STP, 32, 16, 8, "core"),
        ("stv_tree_fern", STV_P, 50, 12, 10, "core"), ("stv_tree_fern", STV_P, 68, 11, 11, "core"),
        ("st_redwood_burl", STP, 60, 9, 4, "core"), ("st_ferns_big", STP, 62, 15, 3, False),
        ("stv_tree_fern", STV_P, 99, 52, 9, "core"), ("stv_tree_fern", STV_P, 9, 45, 9, "core"),
    ],
)




# ============================================================================ THE PLAGUELANDS (16 Nov 2026)
# Kyle: "make TWO skull zones somewhere in the open world for plaguelands, I don't know which one or where". One off
# each of the Plaguelands' two halves, at the top of its parent's band. Where the doors are is build_secrets.py's.
PLG = "assets/tiles/plaguelands/props/"
#: Kyle's sheet 11 (17 Nov 2026): the Plaguelands' hidden places' own props
PSP = "assets/tiles/plaguelands_secrets/props/"
ASH = "assets/tiles/ashenvale/props/"

# THE LANTERNMERE. A cold fen where a river starts, two black meres with a neck of land between them, and an old
# Amani causeway that sank into the peat long before the plague. Lights move over the water at night, and the people
# who followed them are still out there, under it.
SPECS["The Lanternmere"] = dict(
    slug="lanternmere", W=100, H=88, region="Western Plaguelands North", seed=951,
    desc="A cold fen of black water and grey moss that the plague never found. Lights drift over the meres at "
         "night, and everyone who ever followed one is still out here.",
    mode="islands", shore_w=1.8,
    # A CHAIN OF ISLANDS, NOT A BOWL (Kyle: "Don't make all the shapes the same. You default to blobs").
    # The fen is black water, and the land is what stands out of it: a causeway of hummocks winding from the
    # south shore up to the Lamplighter's isle, one long reed island in the west, the barrow isles strung down
    # the east, and shallow fords you wade between them. Lose the causeway and you're swimming.
    lakes=[],
    rivers=[],
    flats=[(32, 52, 7, 3), (31, 33, 6, 3), (65, 37, 12, 3), (64, 58, 13, 3), (82, 36, 4, 4), (81, 47, 4, 3), (82, 57, 4, 3),
           (80, 66, 4, 3), (40, 18, 6, 3), (58, 14, 5, 3), (58, 79, 5, 2.5), (32, 62, 5, 2.5)],
    open=[],
    outline=[],
    passes=[],
    rocks=[],
    roads=[([(50, 84), (46, 73), (41, 64), (45, 55), (51, 47), (56, 38), (52, 29), (49, 20), (50, 12)], 1.6)],
    portal=(50, 85),
    giver=("hz_lanternmere_sami", (56, 80)),
    subzones=[("The Wisp-Lit Shallows", 36, 66, 34, 22), ("The Sunken Causeway", 36, 24, 26, 42),
              ("Sedge Hollow", 4, 22, 32, 46), ("The Barrow Isles", 66, 22, 30, 54),
              ("The Lamplighter's Rest", 34, 2, 34, 16)],
    # Kyle's sheet 9 (cold_lands), 17 Nov 2026, in place of the borrowed Plaguelands ground
    materials={"land": ("cold_lands/ground/cl_sphagnum", "cold_lands/ground/cl_barrow_turf"),
               "reed": ("cold_lands/ground/cl_reed_bed", "cold_lands/ground/cl_drowned_grass"),
               "mud": ("cold_lands/ground/cl_peat_water", "cold_lands/ground/cl_mud_bank"),
               "puddle": ("cold_lands/ground/cl_floating_moss", None),
               "road": ("cold_lands/ground/cl_causeway_stones", None),
               "water_s": ("cold_lands/ground/cl_fen_shallow", None),
               "water_d": ("cold_lands/ground/cl_mere_deep", None),
               "rock": ("silverpine/materials/sp_cliff_a", "silverpine/materials/sp_rock_wall")},
    regions={"reed": [(30, 52, 12, 5), (70, 54, 10, 5), (16, 40, 6, 8)], "mud": [(14, 56, 6, 6), (84, 34, 6, 5)],
             "puddle": [(50, 12, 12, 6), (20, 58, 6, 4)]},
    tint=(0.82, 0.90, 0.93), dark=0.16,
    land=[(50, 83, 8, 5, 0), (46, 73, 5, 4, 20), (41, 64, 5, 4, -10), (45, 55, 5, 4, 15), (51, 47, 5, 4, -10),
          (56, 38, 5, 4, 10), (52, 29, 5, 4, -15), (49, 20, 5, 4, 0), (50, 10, 14, 6, 0),
          (17, 40, 11, 16, 8), (26, 60, 5, 4, 0), (31, 22, 4, 3, 0),
          (77, 28, 6, 5, 0), (87, 42, 5, 4, 0), (75, 52, 6, 5, 0), (88, 62, 5, 4, 0), (73, 70, 5, 4, 0),
          (66, 16, 3, 2.5, 0), (64, 80, 3.5, 2.5, 0)],
    # the way on: an enormous dead oak on the reed island, and a hollow in its roots that goes down into the cold
    great_tree=("pl_dead_oak", PLG, 16, 42, 12),
    tree_leads_to="The Long Winter",
    scatter=[("dead_pine_cluster", HF, 6, False, 16, "land", 11, 9),
             ("ps_reed_clump", PSP, 3, False, 40, "shore", 12, 4),
             ("ps_bog_oak_stump", PSP, 4, False, 6, "land", 13, 14)],
    props=[
        # lanterns down the causeway, one on each hummock, and the Lamplighter's at the top
        ("ps_bog_lantern_post", PSP, 49, 74, 3, "core"), ("ps_bog_lantern_post", PSP, 38, 65, 3, "core"),
        ("ps_bog_lantern_post", PSP, 48, 56, 3, "core"), ("ps_bog_lantern_post", PSP, 54, 48, 3, "core"),
        ("ps_bog_lantern_post", PSP, 59, 39, 3, "core"), ("ps_bog_lantern_post", PSP, 49, 30, 3, "core"),
        ("ps_bog_lantern_post", PSP, 52, 21, 3, "core"), ("ps_bog_lantern_post", PSP, 43, 10, 3, "core"),
        ("ps_bog_lantern_post", PSP, 58, 11, 3, "core"), ("pl_ruin_arch", PLG, 55, 7, 5, "core"),
        # the Amani barrows, one on each of the east isles
        ("ps_barrow_mound", PSP, 77, 28, 5, "core"), ("ps_amani_head", PSP, 88, 42, 3, "core"),
        ("ps_fallen_lantern", PSP, 75, 53, 2, False), ("ps_troll_idol", PSP, 89, 62, 3, "core"),
        ("ps_barrow_mound", PSP, 73, 70, 4, "core"),
        # Sedge Hollow's roots
        ("twisted_root_arch", HF, 22, 30, 5, "core"), ("ps_bog_oak_stump", PSP, 12, 31, 4, "core"),
        ("pl_plague_mushrooms", PLG, 22, 52, 2, False),
    ],
)

# THE SUNWARD WAYSTATION. A high-elf waystation on the old road north to Quel'Thalas, sealed inside its wardstones
# when the Scourge came through, and it's been late afternoon in there ever since. The ward is failing at the north
# end, and something from the Plaguelands is chewing its way in.
SPECS["The Sunward Waystation"] = dict(
    slug="sunward_waystation", W=104, H=90, region="Eastern Plaguelands East", seed=952,
    desc="An elven waystation on the old road north, sealed in its wardstones when the Scourge came. It's been "
         "the same golden afternoon inside for years, and the ward is starting to fail.",
    mode="canyon", shore_w=1.6,
    lakes=[(52, 46, 3.5, 2.6, 0), (78, 56, 4.5, 3, 0)],
    rivers=[([(16, 40), (22, 50), (24, 62), (30, 70)], 2.4)],
    flats=[],
    open=[],
    outline=[[(52, 88), (46, 80), (34, 78), (22, 72), (14, 62), (10, 50), (12, 38), (18, 28), (28, 20), (38, 16),
              (44, 4), (50, 2), (58, 6), (56, 14), (66, 16), (76, 20), (86, 28), (92, 38), (94, 50), (90, 62),
              (82, 72), (70, 78), (58, 80)]],
    passes=[([(52, 90), (52, 80)], 8)],
    rocks=[(60, 8, 3, 2)],
    rock_rings=[(52, 46, 11, 1.5, [90, 270, 180]),
                (52, 46, 24, 2.0, [0, 30, 60, 90, 120, 150, 180, 210, 240, 300, 330])],
    roads=[([(52, 86), (52, 70), (52, 58), (52, 34), (52, 20), (50, 6)], 2.4), ([(52, 64), (66, 62), (78, 62)], 2.0),
           ([(40, 46), (28, 46), (20, 50)], 2.0)],
    portal=(52, 87),
    giver=("hz_sunward_lirael", (58, 82)),
    subzones=[("The Sunward Road", 36, 64, 32, 26), ("The Waystation", 38, 32, 28, 28),
              ("The Ranger's Rest", 66, 40, 30, 36), ("The Glimmering Wood", 8, 26, 30, 50),
              ("The Breach", 34, 0, 34, 20)],
    # Kyle's sheet 9 (cold_lands), 17 Nov 2026, in place of the borrowed Plaguelands ground
    materials={"land": ("cold_lands/ground/cl_golden_meadow", "cold_lands/ground/cl_silver_grass"),
               "gold": ("cold_lands/ground/cl_fallen_leaves", None),
               "pave": ("cold_lands/ground/cl_elven_paving", "cold_lands/ground/cl_elven_paving_broken"),
               "violet": ("cold_lands/ground/cl_plague_grass", "cold_lands/ground/cl_burned_leaves"),
               "blight": ("cold_lands/ground/cl_scourge_cracks", "cold_lands/ground/cl_bone_soil"),
               "road": ("cold_lands/ground/cl_elven_road", None),
               "water_s": ("plaguelands/ground/pl_lake_shallow", None),
               "water_d": ("plaguelands/ground/pl_lake_water", None),
               "rock": ("silverpine/materials/sp_cliff_a", "silverpine/materials/sp_rock_wall")},
    regions={"gold": [(52, 72, 10, 5), (76, 62, 8, 6)], "pave": [(52, 46, 8, 7)],
             "violet": [(22, 46, 8, 10)], "blight": [(50, 8, 8, 6), (46, 18, 10, 4)]},
    tint=(1.05, 0.99, 0.88), dark=0.03,
    scatter=[("ps_golden_tree", PSP, 6, "core", 22, "rock", 31, 7),
             ("ps_golden_sapling", PSP, 3, False, 14, "edge", 32, 6),
             ("ash_foxglove_patch", ASH, 2, False, 14, "land", 33, 7),
             ("ash_nightbloom_bush", ASH, 2, False, 10, (4, 28, 36, 64), 34, 5),
             ("pl_blight_pine", PLG, 7, "core", 6, (28, 2, 80, 20), 35, 8)],
    props=[
        # the waystation inside its ring of wardstones
        ("ps_reflecting_pool_rim", PSP, 52, 38, 4, "core"), ("ps_wardstone", PSP, 44, 34, 5, "core"),
        ("ps_crystal_wardstone", PSP, 60, 34, 5, "core"), ("ps_broken_wardstone", PSP, 42, 48, 4, "core"),
        ("ps_broken_wardstone", PSP, 62, 48, 4, "core"), ("ps_wardstone", PSP, 46, 52, 5, "core"),
        ("ps_crystal_wardstone", PSP, 58, 52, 5, "core"),
        # lanterns down the road
        ("ps_elven_lamp_post", PSP, 49, 76, 3, "core"), ("ps_elven_lamp_post", PSP, 55, 66, 3, "core"),
        ("ps_elven_lamp_post", PSP, 49, 60, 3, "core"), ("ps_elven_lamp_post", PSP, 55, 24, 3, "core"),
        ("ps_elven_arch", PSP, 52, 72, 5, "core"),
        # the rangers' lodge
        ("ps_ranger_lodge", PSP, 86, 54, 6, "core"), ("ps_quartermaster_stall", PSP, 78, 70, 3, "core"),
        ("ash_travel_trunks", ASH, 90, 66, 2, False),
        # the glimmering wood
        ("ps_golden_tree", PSP, 14, 40, 8, "core"), ("ps_golden_tree", PSP, 24, 58, 8, "core"),
        ("ps_golden_tree", PSP, 30, 46, 6, "core"), ("ps_golden_sapling", PSP, 18, 52, 3, False),
        ("ash_moonstone_crystals", ASH, 10, 54, 3, "core"), ("ps_golden_sapling", PSP, 28, 38, 3, False),
        # the breach: the ward is down at the north end, and the Plaguelands are coming through
        ("ps_bone_barricade", PSP, 40, 10, 3, "core"), ("ps_breach_wall", PSP, 64, 12, 4, False),
        ("ps_scourge_obelisk", PSP, 76, 10, 6, "core"), ("pl_blight_pine", PLG, 32, 14, 7, "core"),
        ("pl_blight_pine", PLG, 86, 18, 7, "core"), ("pl_plague_mushrooms", PLG, 58, 8, 2, False),
        # the edges of the meadow
        ("ps_golden_tree_bench", PSP, 22, 76, 5, "core"), ("ps_golden_tree", PSP, 82, 76, 6, "core"),
        ("ps_golden_tree", PSP, 90, 36, 6, "core"), ("ps_golden_sapling", PSP, 70, 30, 3, False),
    ],
)

# THE LONG WINTER. Under the Lanternmere, through ice that shouldn't be there: a whole stretch of Earth's last ice
# age that came through the Integration intact and has been snowing ever since. A frozen river across a steppe, a
# glacier wall to the north, a camp of bone huts, a painted cave, and the animals that walked all of it twenty
# thousand years ago and were never supposed to walk again.
UDP = "assets/tiles/underdark/props/"
ASPP = "assets/tiles/aspen/props/"
ASHXP = "assets/tiles/ashenvale_corruption/props/"
SPECS["The Long Winter"] = dict(
    slug="long_winter", W=112, H=96, region="Western Plaguelands North", seed=953,
    desc="A steppe under snow, a frozen river and a wall of glacier, with the breath of things that died out "
         "before anyone wrote anything down hanging in the air. It's been snowing here since the Integration.",
    # Kyle's sheet 9 (cold_lands), 17 Nov 2026, in place of Aspen's and the Underdark's snow and ice
    materials={"land": ("cold_lands/ground/cl_snow_wind", "aspen/materials/asp_snow_packed"),
               "steppe": ("cold_lands/ground/cl_snow_steppe", None),
               "frost": ("cold_lands/ground/cl_stone_frost", "cold_lands/ground/cl_lichen_rock_snow"),
               "scree": ("cold_lands/ground/cl_scree_snow", "cold_lands/ground/cl_moraine"),
               "camp": ("cold_lands/ground/cl_ochre_snow", "cold_lands/ground/cl_snow_trampled"),
               "glacier": ("cold_lands/ground/cl_glacier_ice", None),
               "water_s": ("cold_lands/ground/cl_river_ice", None),
               "water_d": ("cold_lands/ground/cl_mere_deep", None),
               "rock": ("underdark/materials/ud_frost_rock", "aspen/materials/asp_granite")},
    regions={"steppe": [(30, 72, 10, 6), (56, 82, 8, 5), (54, 34, 10, 6)], "frost": [(90, 30, 10, 5)],
             "scree": [(24, 40, 6, 4)], "camp": [(82, 72, 9, 6)], "glacier": [(88, 18, 14, 5)]},
    tint=(0.92, 0.97, 1.06), dark=0.05,
    mode="canyon", shore_w=3.0,
    # ONE WIDE PLAIN, CUT BY CREVASSES. No rooms and no tunnels: the steppe is open edge to edge, and what
    # shapes it is long cracks in the ice you have to walk round, the frozen river across the whole width, the
    # glacier's teeth biting down along the north edge, the painted cave a ring of rock with one way in, and the
    # lake under the ice front with one dark hole where the water's still open. You choose your own way across.
    lakes=[(90, 24, 6, 4, 10)],
    rivers=[([(4, 56), (24, 52), (46, 58), (70, 50), (92, 54), (108, 48)], 5.0, 0.9)],
    flats=[],
    open=[],
    outline=[[(46, 94), (26, 90), (10, 80), (5, 62), (7, 44), (4, 28), (10, 16), (24, 18), (32, 12), (42, 16),
              (50, 9), (58, 15), (66, 8), (74, 14), (82, 6), (92, 12), (104, 10), (108, 26), (104, 42), (108, 58),
              (102, 76), (88, 88), (66, 90), (64, 94)]],
    passes=[([(56, 96), (56, 86)], 8)],
    rocks=[(30, 40, 11, 1.3), (82, 42, 10, 1.3), (70, 70, 1.3, 9), (38, 76, 1.3, 7), (58, 30, 1.3, 6),
           (94, 66, 7, 1.3), (16, 64, 6, 1.3), (60, 12, 5, 3), (78, 10, 4, 4), (44, 10, 4, 2.5)],
    rock_rings=[(20, 30, 8.5, 1.8, [0])],
    roads=[],
    portal=(56, 92),
    giver=("hz_winter_ana", (62, 88)),
    subzones=[("The Mammoth Road", 30, 62, 40, 32), ("The Frozen River", 4, 46, 104, 16),
              ("The Bone-Hut Camp", 72, 60, 34, 28), ("The Painted Cave", 6, 12, 26, 26),
              ("The Aurora Field", 34, 16, 40, 28), ("The Ice Front", 70, 6, 38, 30)],
    scatter=[("ps_snow_pines", PSP, 5, "core", 26, "rock", 21, 6),
             ("asp_boulder_lichen", ASPP, 3, "core", 9, "edge", 22, 10),
             ("asp_grass_tussock", ASPP, 2, False, 24, "land", 23, 6),
             ("ps_glacier_seracs", PSP, 4, "core", 8, (70, 4, 108, 40), 24, 6),
             ("ps_bone_heap_snow", PSP, 2, False, 6, "land", 25, 14)],
    props=[
        # the camp: hide huts, a drying rack and the fire
        ("ps_bone_hut", PSP, 84, 70, 4, "core"), ("ps_bone_hut", PSP, 92, 76, 4, "core"),
        ("ps_bone_hut", PSP, 80, 78, 4, "core"), ("ps_hide_rack", PSP, 90, 68, 3, "core"),
        ("ps_stone_hearth", PSP, 86, 75, 2, False), ("ps_mammoth_skull", PSP, 96, 72, 3, False),
        ("ps_flint_tools", PSP, 78, 72, 2, False),
        # the painted cave: frozen hunters at its mouth
        ("ashx_frozen_warrior", ASHXP, 22, 30, 4, "core"), ("ps_painted_cave", PSP, 14, 20, 5, "core"),
        ("ps_painted_lion_slab", PSP, 22, 18, 4, "core"),
        # the ice front and its lake
        ("ps_glacier_seracs", PSP, 74, 16, 5, "core"), ("ps_ice_boulder_frozen", PSP, 98, 18, 4, "core"),
        ("ps_frozen_waterfall", PSP, 80, 12, 5, "core"), ("ps_glacier_seracs", PSP, 96, 40, 5, "core"),
        # the steppe: krummholz, boulders and old bones
        ("ps_snow_pines", PSP, 30, 74, 5, "core"), ("ps_snow_pines", PSP, 72, 80, 5, "core"),
        ("asp_pine_krummholz", ASPP, 14, 66, 4, "core"), ("asp_pine_krummholz", ASPP, 100, 60, 4, "core"),
        ("ps_snow_boulder", PSP, 44, 70, 3, "core"), ("ps_snow_boulder", PSP, 66, 72, 3, "core"),
        ("asp_talus_pile", ASPP, 16, 40, 3, "core"), ("ps_bone_heap_snow", PSP, 52, 78, 2, False),
        ("ps_frozen_dead_tree", PSP, 40, 30, 5, "core"), ("asp_pine_bent", ASPP, 64, 36, 5, "core"),
        ("ps_snow_boulder", PSP, 50, 22, 3, "core"), ("asp_pine_krummholz", ASPP, 30, 40, 4, "core"),
        ("asp_grass_tussock", ASPP, 58, 70, 2, False), ("asp_grass_tussock", ASPP, 24, 76, 2, False),
    ],
)


# ============================================================================ THE WORLD TREE (20 Nov 2026)
# Kyle: "Yeah please do" (a skull zone and a frontier for the tree). Not to be told where either is.
WTG = "worldtree/ground/"
WTP_ = "assets/tiles/worldtree/props/"

# THE RAINCATCH. A basin in the bark where the rain has pooled for longer than the trolls have been climbing: a rim of
# moss round a lake of rainwater, the first climbers' rain-shrine drowned in the middle of it, lilies on the east
# shallows, and a crown of leaves hanging so low over the north rim that it touches the water.
SPECS["The Raincatch"] = dict(
    slug="raincatch", W=100, H=92, region="The Lower Boughs", seed=961,
    desc="Terraces of rain pools stepping down the bark, each held behind a lip of moss, where the rain has pooled "
         "for longer than anyone's been climbing. A drowned shrine on the middle terrace, and a crown of leaves over "
         "the top pool.",
    mode="islands", shore_w=2.0,
    # TERRACES, NOT A RING (Kyle: "Don't make all the shapes the same", and 20 Nov: "Prevents you from making
    # everything blobs"; the first cut was a ring round a lake, which the Drowned Idols already are). Five curved lips
    # of moss step down the map like rimstone dams, each holding back a pool, sagging downhill in the middle. You climb
    # by switchbacks: each lip joins the next at alternate ends, and two pools have a shallow ford across them for
    # whoever doesn't mind wet feet.
    land=[(50, 85, 14, 5, 0), (50, 51, 9, 4.5, 0), (52, 15, 12, 4.5, 0), (24, 52, 6, 4, 0)],
    atoll_poly=[([(22.0, 10.4), (29.8, 14.3), (37.5, 16.2), (45.2, 18.0), (53.0, 15.3), (60.8, 16.6), (68.5, 15.9), (76.2, 15.8), (84.0, 10.8), (76.2, 15.8), (68.5, 15.9), (60.8, 16.6), (53.0, 15.3), (45.2, 18.0), (37.5, 16.2), (29.8, 14.3)], 4.5, []), ([(8.0, 27.2), (18.5, 23.0), (29.0, 25.3), (39.5, 24.7), (50.0, 20.6), (60.5, 23.4), (71.0, 26.4), (81.5, 23.6), (92.0, 25.8), (81.5, 23.6), (71.0, 26.4), (60.5, 23.4), (50.0, 20.6), (39.5, 24.7), (29.0, 25.3), (18.5, 23.0)], 5.5, []), ([(10.0, 43.8), (20.0, 46.4), (30.0, 49.9), (40.0, 50.9), (50.0, 50.1), (60.0, 50.8), (70.0, 50.2), (80.0, 46.2), (90.0, 43.5), (80.0, 46.2), (70.0, 50.2), (60.0, 50.8), (50.0, 50.1), (40.0, 50.9), (30.0, 49.9), (20.0, 46.4)], 4.5, []), ([(8.0, 59.0), (17.2, 60.6), (26.5, 62.3), (35.8, 62.8), (45.0, 59.9), (54.2, 62.2), (63.5, 64.0), (72.8, 58.6), (82.0, 59.2), (72.8, 58.6), (63.5, 64.0), (54.2, 62.2), (45.0, 59.9), (35.8, 62.8), (26.5, 62.3), (17.2, 60.6)], 4.5, []), ([(14.0, 76.2), (23.8, 78.7), (33.5, 79.6), (43.2, 80.1), (53.0, 81.3), (62.8, 81.5), (72.5, 78.8), (82.2, 77.8), (92.0, 77.5), (82.2, 77.8), (72.5, 78.8), (62.8, 81.5), (53.0, 81.3), (43.2, 80.1), (33.5, 79.6), (23.8, 78.7)], 5.0, []), ([(83, 13), (90, 20), (91, 27), (90, 20)], 5.0, []), ([(9, 29), (12, 37), (11, 45), (12, 37)], 5.0, []), ([(89, 46), (86, 53), (81, 60), (86, 53)], 5.0, []), ([(9, 61), (13, 69), (15, 77), (13, 69)], 5.0, []), ([(50, 80), (50, 86)], 5.0, [])],
    flats=[(30, 53, 3, 7), (64, 20, 13, 5), (70, 36, 3, 7), (40, 68, 3, 6)],
    lakes=[], rivers=[], open=[], outline=[], passes=[],
    # the basin's sides: the trunk's own bark closes the pools in at either end, top and bottom, so each pool is held
    # between its lips and the walls instead of running off into open water
    rocks=[(-5, 46, 10, 70), (105, 46, 10, 70), (50, -5, 72, 9), (50, 99, 72, 8)],
    roads=[([(50, 89), (50, 82)], 1.6)],
    portal=(50, 89),
    giver=("hz_raincatch_maluu", (57, 85)),
    subzones=[("The Mossrim", 0, 56, 100, 36), ("The Overflow", 72, 56, 28, 36), ("The Drowned Shrine", 34, 38, 32, 18),
              ("The Lily Shallows", 50, 14, 50, 22), ("The Low Crown", 28, 0, 44, 18)],
    materials={"land": (WTG + "wt_bark_moss", WTG + "wt_root_moss"),
               "leaf": (WTG + "wt_gold_leaves", None),
               "moss": (WTG + "wt_trunk_moss_wall", None),
               "road": (WTG + "wt_lashed_planks", None),
               "water_s": (WTG + "wt_branch_river", None),
               "water_d": ("plaguelands/ground/pl_lake_water", None),
               "rock": (WTG + "wt_trunk_wall", WTG + "wt_trunk_moss_wall")},
    regions={"leaf": [(50, 11, 10, 4), (20, 62, 6, 3)], "moss": [(84, 76, 6, 3)]},
    tint=(0.92, 1.0, 0.96), dark=0.06,
    # the way on: a crown of leaves hanging so low over the top pool it touches the water, and a hollow behind it
    great_tree=("wt_leaf_crown", WTP_, 52, 17, 13),
    tree_leads_to="The Kapok Crowns",
    scatter=[("wt_bromeliads", WTP_, 3, False, 18, "shore", 41, 5),
             ("wt_ferns", WTP_, 3, False, 22, "land", 42, 5),
             ("wt_moss_curtain", WTP_, 6, "core", 8, "land", 43, 12),
             ("wt_pool_reeds", WTP_, 3, False, 18, "shore", 44, 5)],
    props=[
        # the drowned shrine on the middle terrace: the first climbers prayed for rain here, and got it
        ("wt_old_shrine", WTP_, 50, 51, 6, "core"), ("wt_stone_cairn", WTP_, 43, 51, 4, "core"),
        ("wt_stone_cairn", WTP_, 57, 51, 4, "core"),
        # the bottom terrace, where you come in, and the old rain-priestess's lean-to
        ("wt_bark_leanto", WTP_, 62, 85, 5, "core"), ("wt_hammock", WTP_, 40, 86, 4, "core"),
        # where each pool spills over its lip into the next
        ("wt_branch_falls", WTP_, 88, 79, 6, "core"), ("wt_branch_falls", WTP_, 12, 63, 6, "core"),
        # the terraces' own life
        ("wt_blossoms", WTP_, 24, 14, 3, False), ("wt_seed_pod", WTP_, 78, 15, 4, "core"),
        ("wt_shelf_fungus", WTP_, 20, 46, 4, "core"), ("wt_knot_hole", WTP_, 82, 31, 5, "core"),
        ("wt_vine_curtain", WTP_, 30, 79, 6, "core"), ("wt_fallen_branch", WTP_, 72, 63, 5, "core"),
    ],
)

# THE KAPOK CROWNS. Behind the low crown, through the leaves: the tops of the Amazon's tallest trees, a stretch of the
# canopy over the flooded forest below Manaus that came through the merge whole and caught in a bigger tree. One great
# limb, forking and forking again out to its crowns, a fork drowned in a flood where the river's mother lives, and the
# animals of the canopy, none of whom have any idea where they are.
SPECS["The Kapok Crowns"] = dict(
    slug="kapok_crowns", W=112, H=96, region="The Lower Boughs", seed=962,
    desc="The crowns of the Amazon's tallest trees, caught in the World Tree with everything living in them. It "
         "rains every afternoon, the howlers start every morning, and nothing here knows it's moved.",
    mode="canyon", shore_w=2.4,
    # A TREE FROM ABOVE, NOT PODS ON NECKS (the first cut was round crowns joined by branches, which the Saltgrave and
    # the Tanglewood Shoals already are). One great limb comes up from where you arrive and forks, and forks again,
    # each branch thinner than the one it grew from, out to crowns of leaves that aren't the same shape twice. Two
    # branches touch near the top, so there's one loop; everything else is a choice of which way to climb. The west
    # fork is drowned in a flood, a lake you walk round.
    open=[(34, 58, 11, 8, -20), (14, 22, 10, 6, 25), (38, 13, 13, 5, -8), (80, 15, 11, 7, 18), (101, 30, 6, 10, 0),
          (96, 50, 6, 5, 0), (56, 82, 9, 6, 0)],
    passes=[([(56, 94), (56, 74)], 9), ([(56, 76), (36, 60)], 7), ([(56, 76), (78, 62)], 7),
            ([(34, 56), (20, 44), (15, 26)], 5.5), ([(36, 56), (44, 40), (40, 16)], 4.5),
            ([(78, 62), (96, 50), (101, 32)], 5), ([(78, 62), (70, 42), (79, 18)], 4.5),
            ([(44, 40), (70, 42)], 3.5)],
    outline=[],
    lakes=[(33, 58, 6, 4, -20)],
    rivers=[],
    flats=[],
    rocks=[],
    roads=[],
    portal=(56, 92),
    giver=("hz_kapok_luana", (59, 84)),
    subzones=[("The First Crown", 40, 66, 32, 30), ("The Flooded Crown", 20, 46, 28, 22), ("The Howler Crown", 2, 12, 26, 32),
              ("The Spotted Crown", 26, 4, 28, 26), ("The Strangler Crown", 84, 20, 28, 42), ("The Emergent", 62, 4, 22, 36)],
    materials={"land": (WTG + "wt_leaf_mat", WTG + "wt_jungle_grass"),
               "bark": (WTG + "wt_branch_bark", None),
               "bloom": (WTG + "wt_bark_ferns", None),
               "water_s": (WTG + "wt_lagoon_shallow", None),
               "water_d": (WTG + "wt_lagoon_deep", None),
               "rock": (WTG + "wt_drop_canopy", WTG + "wt_drop_tiers")},
    regions={"bark": [(56, 82, 3, 9), (46, 68, 6, 3), (67, 69, 6, 3), (26, 50, 3, 5), (40, 48, 3, 5), (86, 56, 5, 3),
                      (74, 52, 3, 5), (57, 41, 8, 2)],
             "bloom": [(14, 22, 6, 4), (80, 15, 6, 4)]},
    tint=(0.96, 1.04, 0.94), dark=0.02,
    scatter=[("wt_leaf_crown", WTP_, 8, "core", 18, "rock", 51, 9),
             ("wt_bromeliads", WTP_, 3, False, 24, "land", 52, 5),
             ("wt_vine_curtain", WTP_, 6, False, 8, "edge", 53, 9),
             ("wt_blossoms", WTP_, 3, False, 12, "land", 54, 6)],
    props=[
        # the ecologist's camp at the foot of the limb: a lean-to and a hammock, both made of what's here
        ("wt_bark_leanto", WTP_, 62, 80, 5, "core"), ("wt_hammock", WTP_, 50, 82, 4, "core"),
        # the flooded fork: drowned branch-ends round the river's mother's water
        ("wt_dead_stub", WTP_, 26, 62, 5, "core"), ("wt_mangrove_roots", WTP_, 42, 55, 5, "core"),
        # the strangler crown: a fig that's eaten its host from the outside in
        ("wt_side_branch", WTP_, 102, 26, 7, "core"), ("wt_vine_curtain", WTP_, 97, 52, 5, "core"),
        # the emergent: the tallest crown, where the old jaguar lies up in the afternoon heat
        ("wt_blossoms", WTP_, 84, 13, 3, False), ("wt_seed_pod", WTP_, 75, 17, 4, "core"),
        # the howler crown and the spotted crown
        ("wt_seed_pod", WTP_, 11, 22, 4, "core"), ("wt_bromeliads", WTP_, 34, 12, 3, False),
        ("wt_moss_curtain", WTP_, 44, 13, 5, "core"),
    ],
)


# ============================================================================ CAELORA (21 Nov 2026)
# Kyle: "I want at least 3 skull zones and 1 frontier in the 48-60 region of Caelora", then "Ok hidden zones". Three skull
# zones off the Expanse, the Anchorfields and the Bastions, and a frontier behind the third. Not to be told where any of
# them is. These are SKY maps (fields: "sky"): the cloud's deep part is the drop, its shallow part walkable cloud, and the
# only water is the wellstone pools on the islands, each spilling off the nearest edge. Bridges and bands are nine wide
# (Kyle: "dont make them too hard to travel on with tiny paths and snag points"). No two of them the same shape.
SKG = "sky/ground/"
SKP = "assets/tiles/sky/props/"
BLD = "assets/buildings/"
CSP = "assets/tiles/caelora/props/"
WTPS = "assets/tiles/worldtree/props/"


def _line(pts):
    """An open line for atoll_poly (which closes its outline): out along the points and back the same way."""
    return list(pts) + list(reversed(pts[1:-1]))


def _orbit(cx, cy, rx, ry, deg):
    import math
    a = math.radians(deg)
    return (round(cx + rx * math.cos(a), 1), round(cy + ry * math.sin(a), 1))


# THE STORMROOST. An eyrie the Veyr left so long ago the Aetherians have no name for it, grown on an island shaped like a
# feather: a long quill up the middle, barbs off either side to the nesting ledges, and a thunderhead parked over the
# tip that's never moved off. The thunderbirds came back to the nests when the Veyr didn't.
_SR_C = (50, 52)
SPECS["The Stormroost"] = dict(
    slug="stormroost", W=100, H=100, region="The Celestial Expanse", seed=971, sky=True,
    desc="An old Veyr eyrie on an island shaped like a feather, under a thunderhead that never moves. The thunderbirds "
         "nest in it now.",
    mode="islands", shore_w=1.0,
    # A FEATHER, NOT BLOBS: the quill curves from the landing at the foot up to the tip, and the barbs go off it at an
    # angle, sweeping up toward the tip the way a real feather's do. The outer ends of the lower barbs are joined by the
    # vane's edge on each side, so there are two loops; the top barbs end at the nests.
    land=[(50, 90, 11, 6, 0),                    # the landing at the quill's foot
          (14, 62, 7, 5, 0.2), (12, 38, 7, 5, -0.2), (15, 11, 10, 6, 0.3),    # the west ledges
          (86, 56, 7, 5, -0.2), (86, 30, 7, 5, 0.2), (79, 8, 9, 5, 0),        # the east ledges
          (46, 12, 9, 6, 0)],                    # the tip, under the thunderhead
    atoll_poly=[(_line([(50, 92), (52, 80), (52, 66), (50, 52), (47, 38), (45, 24), (46, 12)]), 10.0, []),
                (_line([(52, 80), (32, 70), (15, 62)]), 9.0, []),
                (_line([(50, 58), (30, 46), (12, 38)]), 9.0, []),
                (_line([(46, 32), (28, 20), (17, 11)]), 9.0, []),
                (_line([(52, 72), (70, 62), (86, 56)]), 9.0, []),
                (_line([(49, 46), (68, 36), (86, 30)]), 9.0, []),
                (_line([(46, 22), (62, 13), (77, 8)]), 9.0, []),
                (_line([(14, 62), (10, 50), (12, 38)]), 9.0, []),       # the west vane's edge
                (_line([(86, 56), (90, 43), (86, 30)]), 9.0, [])],      # the east vane's edge
    flats=[], lakes=[], rivers=[], open=[], outline=[], passes=[],
    # the roost spires: old nesting columns standing on the ledges, which you walk round
    rocks=[(8, 9, 1.8, 1.6)],
    pools=[(9, 64, 2.4, 1.8, 0), (21, 7, 2.2, 1.6, 0), (41, 9, 2.4, 1.8, 0)],
    roads=[([(50, 92), (52, 80), (52, 66), (50, 52), (47, 38), (45, 24), (46, 16)], 2.2)],
    portal=(50, 93),
    giver=("hz_stormroost_kelsey", (56, 88)),
    subzones=[("The Quill", 38, 40, 24, 60), ("The West Vane", 0, 30, 38, 46), ("The East Vane", 62, 20, 38, 48),
              ("The Old Nests", 0, 0, 30, 30), ("The Thunderhead", 30, 0, 34, 22)],
    materials={"land": (SKG + "sk_wind_grass", SKG + "sk_rain_grass"),
               "nest": (SKG + "vy_nest_floor", None),
               "ledge": (SKG + "vy_talon_stone", None),
               "road": (SKG + "vy_feather_ledge", None),
               "pool_s": (SKG + "vy_rain_pool_clean", None),
               "pool_d": (SKG + "sk_lake_deep", None),
               "water_s": (SKG + "sk_cloud_storm", None),
               "water_d": (SKG + "sk_cloud_storm", SKG + "sk_cloud_shadow"),
               "rock": (SKG + "vy_spire_rock", SKG + "vy_storm_rock")},
    regions={"nest": [(17, 11, 7, 4), (77, 8, 6, 3), (86, 30, 5, 3), (14, 62, 5, 3)],
             "ledge": [(46, 12, 8, 5), (50, 89, 7, 4), (12, 38, 5, 3), (86, 56, 5, 3)]},
    tint=(0.90, 0.94, 1.04), dark=0.10,
    scatter=[("sk_wind_tuft", SKP, 2, False, 26, "land", 71, 5),
             ("sk_wind_tree", SKP, 6, "core", 7, "edge", 72, 11),
             ("vy_rune_pillar_broken", SKP, 4, "core", 6, "edge", 73, 13)],
    props=[
        # the landing at the quill's foot, where the storm chaser's camped in what's left of a perch
        ("vy_watch_perch", BLD, 41, 90, 6, "core"), ("vy_signal_fire", BLD, 57, 92, 4, "core"),
        # the old nests on the ledges, and the thunderbirds' great nest at the top of the west vane
        ("vy_nest_bowl", BLD, 10, 15, 5, "core"), ("vy_nest_bowl", BLD, 85, 10, 4, "core"),
        ("vy_war_roost", BLD, 90, 35, 6, "core"), ("vy_eyrie", BLD, 6, 40, 6, "core"),
        ("vy_hanging_cage", BLD, 6, 12, 4, False), ("vy_prayer_stone", BLD, 18, 66, 4, False),
        # the storm altar at the tip, under the thunderhead, where the last stormcaller still sings
        ("vy_storm_altar", BLD, 50, 11, 5, "core"), ("vy_wind_chimes", BLD, 54, 15, 4, False),
    ],
)

# THE ORRERY. A model of the heavens built to walk on: rings of carved stone in orbit round a sun dais, moons and
# planets of turf set into the rings, spokes between them, and gaps where a ring's broken so the long way round is the
# only way round. Something in it still turns the rings, very slowly. Nobody's worked out what it's counting toward.
_OR_C = (52, 48)
_OA = (22, 21)          # the inner ring's radii
_OB = (40, 38)          # the outer ring's
SPECS["The Orrery"] = dict(
    slug="orrery", W=104, H=104, region="The Anchorfields", seed=972, sky=True,
    desc="A walkable model of the heavens hidden in the clouds: stone rings in orbit round a sun dais, with moons set in "
         "them. It's still turning, very slowly.",
    mode="islands", shore_w=1.0,
    # RINGS, NOT BLOBS: a dais in the middle, an inner ring and an outer ring, each broken in two places, so the way in
    # winds: from the landing round the outer ring's west arc to the inner ring, round that to the dais, out the far side
    # and back out to the outer ring's north arc. Moons sit on the rings like planets on their orbits.
    land=[(_OR_C[0], _OR_C[1], 9, 8, 0),                         # the sun dais
          (52, 96, 8, 5, 0),                                    # the landing
          (*_orbit(*_OR_C, *_OB, 120), 9.5, 8.5, 0), (*_orbit(*_OR_C, *_OB, 205), 6, 5, 0),
          (*_orbit(*_OR_C, *_OB, 290), 6, 5, 0), (*_orbit(*_OR_C, *_OB, 355), 9.5, 8.5, 0),
          (*_orbit(*_OR_C, *_OA, 15), 5, 5, 0), (*_orbit(*_OR_C, *_OA, 195), 5, 5, 0)],
    atolls=[(_OR_C[0], _OR_C[1], _OA[0], _OA[1], 9.0, [105, 285]),
            (_OR_C[0], _OR_C[1], _OB[0], _OB[1], 9.0, [20, 250])],
    atoll_poly=[(_line([(52, 86), (52, 96)]), 9.0, []),                                       # landing to the outer ring
                (_line([_orbit(*_OR_C, *_OA, 150), _orbit(*_OR_C, *_OB, 150)]), 9.0, []),   # the west spoke
                (_line([_orbit(*_OR_C, *_OA, 330), _orbit(*_OR_C, *_OB, 330)]), 9.0, []),   # the north-east spoke
                (_line([_OR_C, _orbit(*_OR_C, *_OA, 60)]), 9.0, []),                       # the dais to the inner ring
                (_line([_OR_C, _orbit(*_OR_C, *_OA, 240)]), 9.0, [])],
    flats=[], lakes=[], rivers=[], open=[], outline=[], passes=[], rocks=[],
    # the pools sit on the big moons' outer sides, off the ring
    pools=[(*_orbit(*_OR_C, 46.5, 44.5, 120), 2.6, 2.0, 0), (*_orbit(*_OR_C, 47, 45, 355), 2.0, 2.6, 0)],
    roads=[],
    portal=(52, 98),
    giver=("hz_orrery_tessaly", (58, 95)),
    subzones=[("The Sun Dais", 40, 37, 24, 22), ("The Inner Orbit", 24, 22, 56, 54), ("The Outer Orbit", 0, 0, 104, 104),
              ("The Red Moon", 22, 72, 20, 18), ("The North Moon", 56, 2, 20, 20)],
    materials={"land": (SKG + "sk_ancient_inlay", SKG + "sk_broken_inlay"),
               "turf": (SKG + "sk_skyflower_meadow", SKG + "sk_clover"),
               "dais": (SKG + "ae_star_floor", None),
               "pool_s": (SKG + "sk_temple_pond", None),
               "pool_d": (SKG + "sk_lake_deep", None),
               "water_s": (SKG + "sk_cloud_gold", None),
               "water_d": (SKG + "sk_cloud_gold", SKG + "sk_cloud_sun"),
               "rock": (SKG + "sk_island_cliff", None)},
    regions={"turf": [(*_orbit(*_OR_C, *_OB, a), 5, 4) for a in (120, 205, 290, 355)]
                     + [(*_orbit(*_OR_C, *_OA, a), 4, 4) for a in (15, 195)] + [(52, 96, 6, 3)],
             "dais": [(_OR_C[0], _OR_C[1], 7, 6)]},
    tint=(1.04, 0.98, 0.92), dark=0.04,
    scatter=[("sk_clover_patch", SKP, 2, False, 14, "land", 81, 6),
             ("sk_float_crystal", SKP, 3, False, 10, "edge", 82, 12)],
    props=[
        # the sun dais: the orrery's own armillary, and the four instruments that read it
        ("ae_armillary", BLD, 52, 47, 9, "core"), ("ae_sun_dial", BLD, 46, 43, 4, False),
        ("ae_star_globe", BLD, 60, 44, 4, "core"),
        # the landing, and the House of Measures' scholar who found it, camped in a survey skiff
        ("ae_survey_skiff", BLD, 46, 97, 5, "core"), ("ae_astrolabe", BLD, 60, 99, 4, "core"),
        # the moons: the red moon's ring of crystal, the pale moon's broken ring, the crystal ones on the inner orbit
        # (on the inner side of each moon, off the ring, or standing in the turf where you can walk through)
        ("sk_crystal_ring", SKP, *_orbit(*_OR_C, 33, 31, 120), 4, "core"),
        ("ae_broken_ring", BLD, *_orbit(*_OR_C, *_OB, 290), 6, False),
        ("sk_orbiting_ruins", SKP, *_orbit(*_OR_C, *_OB, 205), 6, False),
        ("sk_rune_ring", SKP, *_orbit(*_OR_C, *_OA, 15), 4, False), ("sk_rune_ring", SKP, *_orbit(*_OR_C, *_OA, 195), 4, False),
        ("ae_orbit_tower", BLD, *_orbit(*_OR_C, 33, 31, 355), 6, "core"),
    ],
)

# THE CLOUDWRECK. Where the Ascendancy's lost ships end up. A shelf of cloud thick enough to walk on catches whatever
# falls out of the storm, and a century of airships has fallen out of it: hulls lying in the cloud like whales, skiffs
# in pieces, cannon and cargo everywhere, and the biggest wreck of all at the far end of the shelf, a ship so old
# nobody in the Bastions has its name in a ledger. Its crews never left either.
SPECS["The Cloudwreck"] = dict(
    slug="cloudwreck", W=112, H=100, region="The Ascendant Bastions", seed=973, sky=True,
    desc="A shelf of cloud thick enough to walk on, where a century of the Ascendancy's lost ships came down. The "
         "crews never left them.",
    mode="islands", shore_w=2.0,
    # CLOUD YOU WALK ON, NOT ISLANDS: the shelf (flats) is the ground here, wide and winding, and the islands are the
    # wreck-heaps lying in it. The drop shows through wherever the shelf thins. The hulls are long walls in the cloud
    # you go round, so the way north is a choice of which side of each wreck.
    land=[(56, 90, 10, 5, 0),                   # the salvage raft where you come in
          (30, 60, 7, 4, 0.3), (84, 50, 7, 4, -0.2), (56, 36, 8, 5, 0), (90, 80, 6, 4, 0),
          (20, 30, 5, 4, 0), (56, 13, 13, 6, 0)],   # ... and the great wreck's heap at the far end
    flats=[(56, 76, 24, 11), (34, 58, 18, 13), (78, 52, 19, 12), (56, 36, 28, 11), (56, 18, 22, 9),
           (88, 78, 10, 7), (22, 34, 10, 9),
           # where the shelf runs between its broad parts, wide enough to walk two abreast and then some
           (44, 47, 11, 9), (68, 63, 10, 9), (70, 44, 11, 8), (56, 26, 14, 8), (80, 70, 9, 8), (28, 44, 7, 9)],
    lakes=[], rivers=[], open=[], outline=[], passes=[],
    # the hulls: long walls of wreck lying in the cloud
    rocks=[(42, 72, 8, 2.2), (70, 68, 2.4, 6), (22, 50, 2.4, 6), (88, 40, 8, 2.2), (40, 28, 7, 2.2), (74, 24, 2.4, 5)],
    pools=[(30, 60, 2.6, 1.8, 0.3), (84, 50, 2.6, 1.8, 0), (90, 80, 2.4, 1.8, 0)],
    roads=[],
    portal=(56, 93),
    giver=("hz_cloudwreck_ressa", (63, 89)),
    subzones=[("The Salvage Raft", 40, 82, 32, 18), ("The Hull Field", 10, 44, 92, 40), ("The Gun Graveyard", 66, 30, 46, 34),
              ("The Long Shelf", 26, 22, 60, 22), ("The Old Flagship", 34, 0, 44, 22)],
    materials={"land": (SKG + "sk_torn_boards", SKG + "sk_deck_planks"),
               "brass": (SKG + "sk_deck_brass", None),
               "rubble": (SKG + "ae_fallen_rubble", None),
               "pool_s": (SKG + "sk_sky_pool", None),
               "pool_d": (SKG + "sk_lake_deep", None),
               "water_s": (SKG + "sk_cloud_solid", None),
               "water_d": (SKG + "sk_cloud_shadow", SKG + "sk_cloud_storm"),
               "rock": (SKG + "sk_hull_wall", None)},
    regions={"brass": [(56, 13, 10, 4), (56, 90, 6, 3)], "rubble": [(84, 50, 5, 3), (20, 30, 4, 3)]},
    tint=(0.94, 0.96, 1.02), dark=0.08,
    scatter=[("ab_chain_coil", SKP, 2, False, 10, "cloud", 91, 9),
             ("sk_cloud_wisp", SKP, 3, False, 14, "cloud", 92, 8)],
    props=[
        # the salvage raft: the deserter's skiff, her winch and what she's pulled out of the cloud
        ("ae_evac_skiff", BLD, 49, 90, 5, "core"), ("ae_capstan", BLD, 66, 92, 4, "core"),
        ("ae_supply_crates", BLD, 62, 86, 3, "core"),
        # the hull field: ribs and broken skiffs lying in the cloud
        ("ab_ship_ribs", SKP, 34, 76, 6, "core"), ("ff_wrecked_skiff", SKP, 76, 78, 5, "core"),
        ("ff_wrecked_skiff", SKP, 26, 62, 4, "core"), ("ae_mast", BLD, 48, 62, 6, "core"),
        ("ab_ship_ribs", SKP, 18, 41, 5, "core"),
        # the gun graveyard: the guns that went over the side with their ships
        ("ae_deck_cannon", BLD, 82, 46, 4, "core"), ("ae_deck_cannon", BLD, 94, 54, 4, "core"),
        ("ae_deck_cargo", BLD, 85, 61, 4, "core"),
        # the long shelf, and the wheel of a ship that isn't there any more
        ("ae_ship_wheel", BLD, 60, 38, 4, "core"), ("ae_deck_cargo", BLD, 50, 34, 4, "core"),
        ("ff_wrecked_skiff", SKP, 20, 31, 4, "core"), ("sk_sky_chain", SKP, 66, 30, 5, False),
    ],
    # the way on: the oldest wreck's ribs at the far end of the shelf, and the dark behind them
    great_tree=("ab_ship_ribs", SKP, 56, 16, 12),
    tree_leads_to="The Lost Tepui",
)

# THE LOST TEPUI. Behind the old flagship's ribs, through the dark of its hold and out of a hole in the cloud: the
# summit of a table mountain from the Gran Sabana, come through the change whole and sitting in the sky, waterfalls
# pouring off its edges into nothing. Black rock worn into a maze, a valley of quartz, pools in the stone, pitcher
# plants and the strange things of the summit, and a guide who'd been up and down it a hundred times.
SPECS["The Lost Tepui"] = dict(
    slug="lost_tepui", W=116, H=108, region="The Ascendant Bastions", seed=974, sky=True,
    desc="The summit of a table mountain from the Gran Sabana, sitting in the sky with its waterfalls pouring off into "
         "the cloud. Black rock worn into a maze, a valley of quartz, and the strange plants of the top of the world.",
    mode="islands", shore_w=0.8,
    # A TABLETOP, NOT RINGS OR BARBS: one big summit drawn as an outline (long, ragged, with a prow at the north end the
    # way Roraima's has), the labyrinth's black blocks standing up out of its south half, the quartz valley in a
    # hollow on the east side, and the pools in the rock. Two small outliers off the west side are joined to it by
    # necks of rock wide enough to walk.
    land=[(18, 40, 8, 6, 0.2), (20, 74, 7, 6, -0.2)],
    land_poly=[[(40, 104), (30, 96), (30, 84), (36, 72), (32, 60), (34, 48), (40, 36), (44, 24), (52, 10), (62, 4),
                (70, 10), (78, 22), (90, 30), (102, 40), (106, 54), (100, 66), (102, 80), (94, 92), (80, 100),
                (64, 104)]],
    atoll_poly=[(_line([(20, 40), (38, 44)]), 9.0, []), (_line([(20, 74), (36, 74)]), 9.0, [])],
    flats=[], lakes=[], rivers=[], open=[], outline=[], passes=[],
    # the summit's pinnacles: black rock standing up on its own, out on the open ground
    # ...and THE LABYRINTH: the black sandstone worn into blocks and fins of every shape across the south half, with
    # lanes between them six to eight wide that wind instead of running straight
    rocks=[(62, 30, 3, 2.4), (86, 50, 2.6, 2.2), (46, 52, 2.6, 2.2),
           (50, 66, 4.5, 2.5), (62, 61, 3, 4), (77, 64, 6, 2.5), (93, 62, 3, 3.5),
           (45, 78, 3, 4.5), (58, 76, 5, 3), (72, 77, 3, 5.5), (86, 74, 5.5, 2.6), (98, 79, 2.5, 4),
           (51, 90, 5, 2.5), (66, 88, 3, 3.5), (80, 88, 5.5, 3), (92, 90, 3, 2.5)],
    pools=[(70, 50, 3.2, 2.4, 0.3), (58, 40, 2.6, 2.0, 0), (64, 22, 2.6, 2.0, 0), (20, 76, 2.4, 1.8, 0),
           (64, 97, 2.6, 1.8, 0)],
    roads=[],
    portal=(52, 101),
    giver=("hz_tepui_mireya", (58, 98)),
    subzones=[("The Black Labyrinth", 38, 58, 66, 38), ("The Valley of Crystals", 74, 30, 34, 34),
              ("The Prow", 40, 0, 40, 26), ("The Jacuzzis", 50, 30, 30, 26), ("The Outliers", 0, 30, 34, 56)],
    materials={"land": (SKG + "sk_gold_sandstone", SKG + "sk_sandstone"),
               "black": (SKG + "vy_storm_rock", SKG + "sk_storm_rock"),
               "quartz": (SKG + "kh_quartz_granite", SKG + "sk_crystal_sand"),
               "bog": (SKG + "sk_gold_moss", SKG + "sk_gold_reeds"),
               "pool_s": (SKG + "vy_rain_pool_clean", None),
               "pool_d": (SKG + "sk_lake_deep", None),
               "water_s": (SKG + "sk_cloud_thin", None),
               "water_d": (SKG + "sk_cloud_sun", SKG + "sk_cloud_thin"),
               "rock": (SKG + "vy_spire_rock", SKG + "sk_mountain_rock")},
    regions={"black": [(70, 78, 26, 14), (40, 96, 8, 5)],
             "quartz": [(90, 46, 11, 10)],
             "bog": [(58, 42, 10, 7), (20, 74, 5, 4), (60, 14, 9, 6)]},
    tint=(0.96, 0.98, 1.02), dark=0.04,
    scatter=[("wt_bromeliads", WTPS, 3, False, 22, "land", 61, 6),
             ("sk_crystal_blue", SKP, 3, False, 9, (78, 36, 104, 60), 62, 6),
             ("sk_rock_pillar", SKP, 5, "core", 8, "edge", 63, 12)],
    props=[
        # the guide's camp where she came out of the cloud, under the overhang
        ("vy_signal_fire", BLD, 46, 98, 4, "core"),
        # the valley of crystals: quartz everywhere underfoot, and the big ones standing up
        ("sk_crystal_spire", SKP, 92, 44, 6, "core"), ("sk_crystal_boulder", SKP, 98, 52, 4, "core"),
        ("sk_crystal_spire", SKP, 84, 40, 5, "core"),
        # the prow: the summit's north end, the highest rock, where the eagle sits
        ("sk_crag", SKP, 64, 15, 5, "core"),
        # the outliers off the west side
        ("sk_wind_tree", SKP, 13, 43, 5, "core"),
    ],
)


def fields(spec, gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    W, H = spec["W"], spec["H"]
    if spec["mode"] == "islands":
        land = np.full(np.shape(gx), -30.0)
        for n, (cx, cy, rx, ry, rot) in enumerate(spec["land"]):
            land = np.maximum(land, ell(gx, gy, cx, cy, rx, ry, rot) + 0.9 * wob(gx, gy, n * 1.3))
        # an ATOLL: a ring of land round a lagoon, with gaps in it where the sea comes through
        for n, (cx, cy, rx, ry, w, gaps) in enumerate(spec.get("atolls", [])):
            r = np.hypot((gx - cx) / rx, (gy - cy) / ry) * (rx + ry) / 2
            a = np.degrees(np.arctan2(gy - cy, gx - cx)) % 360
            band = w / 2 - np.abs(r - (rx + ry) / 2) + 0.8 * wob(gx, gy, 5.0 + n)
            for g in gaps:
                d = np.minimum(np.abs(a - g), 360 - np.abs(a - g))
                band = np.where(d < 9, np.minimum(band, (d - 9) * 0.6), band)
            land = np.maximum(land, band)
        # an atoll drawn as a polygon: the land is a band along the outline, cut where the sea gets in
        for n, (pts, w, cuts) in enumerate(spec.get("atoll_poly", [])):
            closed = list(pts) + [pts[0]]
            band = w / 2 - seg_dist(gx, gy, closed) + 0.9 * wob(gx, gy, 7.0 + n)
            for (cx_, cy_, rc) in cuts:
                band = np.where(np.hypot(gx - cx_, gy - cy_) < rc, np.minimum(band, -1.0), band)
            land = np.maximum(land, band)
        # land drawn as any shape at all (a tabletop's outline, a prow), its edge roughened
        for n, pts in enumerate(spec.get("land_poly", [])):
            land = np.maximum(land, poly_field(gx, gy, pts, 1.2, 11.0 + n))
        flat = np.full(np.shape(gx), -30.0)
        for (cx, cy, rx, ry) in spec["flats"]:
            flat = np.maximum(flat, ell(gx, gy, cx, cy, rx, ry))
        wet = -land
        deep = np.minimum(wet - spec["shore_w"], -flat)
        edge = np.full(np.shape(gx), -9.0)
    if spec["mode"] == "canyon":
        # ground where the chambers and the passes between them are; rock everywhere else
        opn = np.full(np.shape(gx), -30.0)
        for n, (cx, cy, rx, ry, rot) in enumerate(spec["open"]):
            opn = np.maximum(opn, ell(gx, gy, cx, cy, rx, ry, rot) + 0.9 * wob(gx, gy, n * 1.7))
        for n, (pts, w) in enumerate(spec["passes"]):
            opn = np.maximum(opn, w / 2 - seg_dist(gx, gy, pts) + 0.5 * wob(gx * 1.3, gy * 1.3, n))
        for n, pts in enumerate(spec.get("outline", [])):
            opn = np.maximum(opn, poly_field(gx, gy, pts, 1.4, n * 1.9))
        e = np.minimum.reduce([gx, W - gx, gy, H - gy])
        opn = np.minimum(opn, e - 2.5)
    if spec["mode"] != "islands":
        lake = np.full(np.shape(gx), -30.0)
        for n, (cx, cy, rx, ry, rot) in enumerate(spec["lakes"]):
            lake = np.maximum(lake, ell(gx, gy, cx, cy, rx, ry, rot) + 0.7 * wob(gx, gy, n * 2.1))
        # RIVERS: a band of water along a line, wobbling a little so it doesn't read as ruled
        for n, riv in enumerate(spec.get("rivers", [])):
            pts, w = riv[0], riv[1]
            amp = riv[2] if len(riv) > 2 else 0.35
            lake = np.maximum(lake, w / 2 - seg_dist(gx, gy, pts) + amp * wob(gx * 0.9, gy * 0.9, 3.0 + n)
                              + 0.5 * amp * wob(gx * 2.3, gy * 2.3, 5.0 + n))
        land = -lake
        wet = lake
        flat = np.full(np.shape(gx), -30.0)
        for (cx, cy, rx, ry) in spec["flats"]:
            flat = np.maximum(flat, ell(gx, gy, cx, cy, rx, ry))
        deep = np.minimum(wet - spec["shore_w"], -flat)
        edge = -opn
    rock = edge
    for n, (cx, cy, rx, ry) in enumerate(spec["rocks"]):
        rock = np.maximum(rock, ell(gx, gy, cx, cy, rx, ry) + 0.5 * wob(gx * 1.6, gy * 1.6, n))
    # LINES OF ROCK: a hedge, a shell's septum, a ridge of bark. (pts, width): solid along the line, so a maze is drawn
    # as its walls and the gaps are wherever a line stops (29 Nov 2026)
    for n, (pts, w) in enumerate(spec.get("rock_lines", [])):
        rock = np.maximum(rock, w / 2 - seg_dist(gx, gy, pts) + 0.25 * wob(gx * 1.4, gy * 1.4, 20.0 + n))
    # RINGS OF ROCK with gates: the ledges of a sinkhole, the walls of a stone circle
    for n, ring in enumerate(spec.get("rock_rings", [])):
        if len(ring) == 5:
            cx, cy, r, w, gates = ring
            ry_ = r
        else:
            cx, cy, r, ry_, w, gates = ring
        rr = np.hypot(gx - cx, (gy - cy) * r / ry_)
        a = np.degrees(np.arctan2(gy - cy, gx - cx)) % 360
        band = w / 2 - np.abs(rr - r) + 0.3 * wob(gx * 1.5, gy * 1.5, n)
        for g in gates:
            d = np.minimum(np.abs(a - g), 360 - np.abs(a - g)) * np.pi / 180 * r     # arc length, tiles
            band = np.where(d < 2.6, np.minimum(band, d - 2.6), band)
        rock = np.maximum(rock, band)
    # A GRID of blocks: the roofs of a buried town, standing up out of the sand
    for (x0, y0, x1, y1, step, half, skip) in spec.get("rock_grid", []):
        for bx in range(x0, x1 + 1, step):
            for by in range(y0, y1 + 1, step):
                if (bx * 7 + by * 3) % 11 in skip:
                    continue
                blk = np.minimum(half - np.abs(gx - bx), half - 0.4 - np.abs(gy - by))
                rock = np.maximum(rock, blk)
    # POOLS on dry ground (a sky map's own water, where the wellstones fill it): fishing water, kept clear of rock
    pool = np.full(np.shape(gx), -30.0)
    for n, (cx, cy, rx, ry, rot) in enumerate(spec.get("pools", [])):
        pool = np.maximum(pool, ell(gx, gy, cx, cy, rx, ry, rot) + 0.45 * wob(gx * 1.2, gy * 1.2, 9.0 + n))
    rock = np.where(pool > -1.0, np.minimum(rock, -0.6), rock)
    rd = np.full(np.shape(gx), 99.0)
    for pts, w in spec["roads"]:
        rd = np.minimum(rd, seg_dist(gx, gy, pts) - w / 2)
    rock = np.where(rd < 1.2, np.minimum(rock, -0.6), rock)
    # the way in and out is never rock, and neither is the column you arrive on
    px, py = spec["portal"]
    near_portal = np.maximum(np.abs(gx - (px + 0.5)) - 2.5, np.abs(gy - (py - 1.0)) - 4.0)
    rock = np.where(near_portal < 0, np.minimum(rock, -0.6), rock)
    return dict(land=land, wet=wet, deep=deep, rock=rock, road=-rd, pool=pool)


#: SKY MAPS (Caelora's hidden places, 21 Nov 2026). The "sea" is the cloud: its deep part is the drop (a wall you can't
#: walk into, and no water, so nobody fishes off an island's edge), its shallow part is cloud you can walk on, and the
#: only water is the pools on the islands themselves.
SKY_DROP, SKY_CLOUD = 5, 6


# THE LOWFOLD. Long ago a farming fold slid off its island in a night and came to rest, tilted and
# whole, on a shelf of cloud far below. Its people stayed with it. Three long terraces of what were its fields, its lane
# and its orchard step down the shelf one under another, joined at alternate ends, so you climb it like a switchback:
# the slipped rows at the bottom, the tilted houses in the middle, and the dark orchard at the top with the fold's
# wellstone gone black in the middle of it.
#: PARKED for the Shattered Reaches (Kyle, 28 Nov 2026: "Keep lowfold for next zone"): not generated until it moves back
#: into SPECS with its parent's region.
PARKED_SPECS = {}
PARKED_SPECS["The Lowfold"] = dict(
    slug="lowfold", W=104, H=96, region=None, seed=981, sky=True, sky_depth=4.0,
    desc="A farming fold that slid off its island centuries ago and came to rest on a shelf of cloud, tilted and whole. "
         "Its fields, its houses and its orchard step down the cloud one under another, and its people never left.",
    mode="islands", shore_w=1.4,
    # THE SWITCHBACK: three long terraces, one under another, joined at alternate ends
    land=[(52, 80, 34, 6, 0.0),                 # the slipped rows, where you come in
          (84, 66, 7, 10, 0.0),                 # the old lane up the east end
          (52, 52, 34, 6, 0.0),                 # the tilted houses
          (20, 38, 7, 10, 0.0),                 # the lane up the west end
          (52, 24, 34, 7, 0.0)],                # the dark orchard
    flats=[(30, 66, 10, 4), (70, 38, 10, 4), (52, 10, 16, 4)],
    lakes=[], rivers=[], open=[], outline=[], passes=[],
    rocks=[],
    pools=[(52, 22, 2.6, 1.8, 0.0)],
    roads=[],
    portal=(24, 84),
    giver=("hz_lowfold_maud", (30, 81)),
    subzones=[("The Slipped Rows", 12, 72, 82, 18), ("The Old Lane", 74, 56, 22, 22), ("The Tilted Houses", 14, 44, 80, 16),
              ("The West Lane", 8, 28, 22, 22), ("The Dark Orchard", 14, 12, 80, 20)],
    materials={"land": (SKG + "sk_orchard_grass", SKG + "sk_wind_grass"),
               "brass": (SKG + "sk_farm_earth", None),
               "rubble": (SKG + "sk_ruin_rubble", None),
               "pool_s": (SKG + "sk_sky_pool", None),
               "pool_d": (SKG + "sk_lake_deep", None),
               "water_s": (SKG + "sk_cloud_solid", None),
               "water_d": (SKG + "sk_cloud_shadow", SKG + "sk_cloud_storm"),
               "rock": (SKG + "sk_island_rock", None)},
    regions={"brass": [(52, 80, 26, 4)], "rubble": [(52, 52, 20, 4)]},
    tint=(0.92, 0.94, 1.0), dark=0.14,
    scatter=[("sk_cloud_wisp", SKP, 3, False, 10, "cloud", 981, 9)],
    props=[
        # the slipped rows: the fold's fields, gone to seed, the scarecrow still at its post
        ("cs_haystack", CSP, 40, 78, 3, "core"), ("cs_scarecrow", CSP, 60, 77, 4, "core"),
        ("cs_hay_cart", CSP, 74, 82, 3, "core"), ("cs_farm_wall", CSP, 50, 84, 3, "core"),
        # the tilted houses: the fold's lane, every house leaning the same way
        ("cs_patched_cottage", BLD, 30, 50, 7, "core"), ("cs_cottage_ruin", CSP, 46, 54, 5, "core"),
        ("ae_damaged_house", BLD, 64, 50, 6, "core"), ("sk_dry_fountain", SKP, 54, 56, 4, "core"),
        ("cs_keepsake_memorial", CSP, 76, 54, 3, "core"),
        # the dark orchard, and the fold's wellstone gone black in the middle of it
        ("cs_empty_basin", CSP, 52, 26, 4, "core"), ("cs_scorched_tree", CSP, 36, 22, 5, "core"),
        ("cs_scorched_tree", CSP, 68, 22, 5, "core"), ("sk_ruin_tree", SKP, 28, 28, 6, "core"),
        ("sk_ruin_tree", SKP, 76, 28, 6, "core"), ("ae_gold_doorway", SKP, 44, 20, 5, "core"),
    ],
)
#: REVIVED for the Shattered Reaches (28 Nov 2026): its door is behind the toppled watchtower at the end of the
#: Chainwalk (tools/handbuilt_caelora_shattered_reaches.LOWFOLD_DOOR), 11-12.
SPECS["The Lowfold"] = dict(PARKED_SPECS.pop("The Lowfold"), region="The Shattered Reaches")

# ===================================================================================== CAELORA 1-24 (29 Nov 2026)
# Kyle: "Build the skull and frontier zones first." The Lowfold already serves the Shattered Reaches; these four skull
# zones and one frontier fill the rest of the road to Aurelion. Not to be told where any of them is. Every shape here is
# new: a run of channels inside a trunk, a starburst, a spiral, a hedge maze, and a salt flat you can see across.
import math as _m


def _spiral(cx, cy, r0, r1, turns, end_deg, step=10):
    """An Archimedean spiral as a polyline, from r0 at the middle out to r1, its outer end at end_deg (screen degrees,
    0 east, 90 south)."""
    pts = []
    total = turns * 360.0
    n = int(total / step) + 1
    for i in range(n + 1):
        t = i / n
        a = _m.radians(end_deg - total * (1 - t))
        r = r0 + (r1 - r0) * t
        pts.append((round(cx + r * _m.cos(a), 1), round(cy + r * _m.sin(a), 1)))
    return pts


def _ray(c, deg, r):
    a = _m.radians(deg)
    return (round(c[0] + r * _m.cos(a), 1), round(c[1] + r * _m.sin(a), 1))


CG = "caelora/ground/"


# THE AMBER RUN. A gold-wood that fell before the Aetherians kept records lies in the cloud with a hollow down its heart,
# and the sap ran through that hollow for a thousand years and set. Inside it's all channels and pools of amber under
# walls of heartwood, lit gold from the amber itself, with things standing caught in it where the sap took them. It's
# softening now. Some of the things inside are getting out.
SPECS["The Amber Run"] = dict(
    slug="amber_run", W=104, H=100, region="The Gilded Canopy", seed=991, sky=False,
    desc="A hollow down the heart of a fallen gold-wood, where the sap ran for a thousand years and set into amber. It's "
         "softening, and the things caught in it are getting out.",
    mode="canyon", shore_w=1.0,
    # CHANNELS AND POOLS, NOT A ROUND CAVE: every chamber is drawn as its own outline (the run's pools set at angles, the
    # gallery long and narrow, the wound a ragged split), and the passes between them are the channels the sap cut. Two
    # loops, so there's always a second way round.
    open=[],
    outline=[[(38, 95), (35, 85), (43, 78), (58, 78), (67, 84), (62, 95)],                 # the Seep
             [(29, 66), (36, 56), (50, 51), (66, 53), (75, 62), (69, 72), (52, 75), (36, 73)],  # the Pooling
             [(9, 60), (11, 40), (17, 29), (29, 31), (29, 48), (22, 62)],                 # the Glass Gallery
             [(77, 52), (83, 39), (95, 37), (97, 50), (91, 61), (80, 61)],                # the Gecko Ledges
             [(35, 41), (39, 27), (54, 25), (59, 34), (52, 43), (40, 45)],                # the Drip Hall
             [(47, 19), (53, 5), (72, 3), (86, 11), (81, 23), (62, 25)],                  # the Wound
             [(71, 87), (75, 76), (88, 73), (95, 82), (89, 93), (76, 93)]],               # the Resin Cells
    passes=[([(50, 81), (50, 71)], 8), ([(35, 62), (24, 55)], 7), ([(69, 59), (82, 53)], 7), ([(64, 70), (79, 80)], 7),
            ([(25, 37), (38, 36)], 7), ([(54, 29), (59, 20)], 7), ([(88, 39), (79, 20)], 7), ([(48, 54), (46, 42)], 6)],
    lakes=[], rivers=[], flats=[],
    # amber pillars: sap that set standing, with something inside most of them (the props say what)
    rocks=[(17, 44, 1.6, 2.2), (22, 36, 1.4, 1.8), (14, 52, 1.5, 2.0), (62, 13, 2.2, 1.6), (88, 46, 1.4, 1.8)],
    pools=[],
    roads=[],
    portal=(50, 93),
    giver=("hz_amber_ramon", (56, 89)),
    subzones=[("The Seep", 34, 76, 34, 24), ("The Pooling", 28, 50, 48, 26), ("The Glass Gallery", 8, 28, 22, 36),
              ("The Gecko Ledges", 76, 36, 22, 26), ("The Drip Hall", 34, 24, 26, 22), ("The Wound", 46, 2, 42, 24),
              ("The Resin Cells", 70, 72, 26, 22)],
    materials={"land": (CG + "cs_sap_glaze", CG + "cs_amber_litter"),
               "set": (CG + "cs_sap_rock", "sky/ground/sk_gold_sap"),
               "raw": ("sky/ground/sk_gold_sap", CG + "cs_sap_glaze"),
               "water_s": ("sky/ground/sk_gold_sap", None),
               "water_d": (CG + "cs_sap_glaze", None),
               "rock": ("sky/ground/sk_crown_bark", CG + "cs_wall_deep_bark")},
    regions={"set": [(17, 44, 7, 10), (86, 48, 7, 7), (82, 84, 8, 6)],
             "raw": [(52, 63, 12, 6), (64, 13, 12, 5), (47, 34, 7, 5)]},
    tint=(1.06, 0.98, 0.84), dark=0.08,
    scatter=[("cs_sap_crystal_cluster", CSP, 2, False, 14, "edge", 991, 7),
             ("cs_withered_ferns", CSP, 2, False, 8, "edge", 992, 9)],
    props=[
        # the seep, where Ramon's camped by the hole he came in through
        ("cs_patched_shelter", CSP, 44, 88, 4, "core"), ("cs_camp_kettle", CSP, 60, 91, 2, "core"),
        # the pooling: the sap's biggest pool, half of it still soft
        ("cs_amber_sap_pool", CSP, 52, 64, 3, False), ("cs_sap_column", CSP, 40, 60, 5, "core"),
        ("cs_sap_column", CSP, 66, 66, 5, "core"),
        # the glass gallery: the long hall where the sap set round whatever was standing in it
        ("cs_specimen_case", CSP, 19, 40, 4, "core"), ("cs_sap_column", CSP, 13, 48, 5, "core"),
        ("cs_root_cocoon", CSP, 24, 54, 4, "core"), ("cs_sap_column", CSP, 24, 33, 4, "core"),
        # the gecko ledges, stepped like shelf fungus up the wall
        ("cs_hollow_trunk", CSP, 92, 56, 5, "core"), ("cs_gold_fern", CSP, 82, 44, 3, False),
        # the drip hall, where it still drips
        ("cs_sap_crystal_cluster", CSP, 44, 36, 3, False), ("cs_root_knot", CSP, 52, 40, 3, "core"),
        # the wound: the split where the tree broke, and where the sap's still coming from
        ("cs_root_heart", CSP, 66, 16, 6, "core"), ("cs_gnawed_root", CSP, 56, 10, 4, "core"),
        ("cs_sap_column", CSP, 78, 16, 5, "core"),
        # the resin cells: small chambers the sap closed off, one after another
        ("cs_root_cocoon", CSP, 84, 80, 4, "core"), ("cs_mite_eggs", CSP, 78, 88, 2, False),
    ],
)


# THE SPLITLIGHT. A natural prism the height of a tower stands on a rag of island in the cloud and splits the sun into
# its colours, and the colours run off it in six long rays of ground, one colour each, because the light's been falling
# on the same rock for so long the rock took the colour. What lives on each ray grew into its colour too. Two broken arcs
# of a rim join the rays' ends on either side; the far ray runs out where the light does.
_SL_C = (54, 50)
_SL_R = 42
_SL_A = {"red": 90, "orange": 150, "gold": 210, "green": 270, "blue": 330, "violet": 30}
SPECS["The Splitlight"] = dict(
    slug="splitlight", W=108, H=104, region="The South Shardcut", seed=992, sky=True, sky_depth=4.0,
    desc="A prism the height of a tower splits the sun into six rays of coloured ground, and everything on each ray has "
         "grown into its colour.",
    mode="islands", shore_w=1.0,
    # A STARBURST: the prism's island in the middle and six rays off it, each ending in a wider lens of ground, and two
    # arcs of rim joining neighbouring ends on the east and the west, so the middle isn't the only way across
    land=[(_SL_C[0], _SL_C[1], 10, 9, 0)] + [(*_ray(_SL_C, a, _SL_R), 7, 6, 0) for a in _SL_A.values()],
    atoll_poly=[(_line([_SL_C, _ray(_SL_C, a, _SL_R)]), 9.0, []) for a in _SL_A.values()]
               + [(_line([_ray(_SL_C, a, _SL_R) for a in (330, 0, 30)]), 7.0, []),
                  (_line([_ray(_SL_C, a, _SL_R) for a in (150, 180, 210)]), 7.0, [])],
    flats=[], lakes=[], rivers=[], open=[], outline=[], passes=[],
    rocks=[],
    pools=[(*_ray(_SL_C, 30, _SL_R + 2), 2.4, 1.8, 0), (*_ray(_SL_C, 210, _SL_R + 2), 2.2, 1.8, 0)],
    roads=[],
    portal=(54, 98),
    giver=("hz_splitlight_ingrid", (59, 93)),
    subzones=[("The Prism", 42, 39, 24, 22), ("The Red Ray", 46, 61, 16, 43), ("The Orange Ray", 8, 56, 38, 36),
              ("The Gold Ray", 8, 10, 38, 36), ("The Green Ray", 46, 0, 16, 39), ("The Blue Ray", 62, 10, 38, 36),
              ("The Violet Ray", 62, 56, 40, 36)],
    materials={"land": (CG + "cs_crystal_dust", "sky/ground/sk_white_stone"),
               "prism": ("sky/ground/sk_crystal_glass", CG + "cs_sawn_crystal_floor"),
               "red": ("southern_needles/materials/sn_salt_crust", CG + "cs_rose_sand"),
               "orange": ("sky/ground/sk_gold_sandstone", CG + "cs_amber_litter"),
               "gold": (CG + "cs_gold_sand", "sky/ground/sk_gold_flowers"),
               "green": (CG + "cs_emerald_moss", CG + "cs_crystal_grass"),
               "blue": (CG + "cs_sapphire_gravel", CG + "cs_sapphire_dust"),
               "violet": (CG + "cs_amethyst_gravel", CG + "cs_amethyst_dust"),
               "pool_s": ("sky/ground/sk_sky_pool", None),
               "pool_d": ("sky/ground/sk_lake_deep", None),
               "water_s": ("sky/ground/sk_cloud_solid", None),
               "water_d": ("sky/ground/sk_cloud_sun", None),
               "rock": ("sky/ground/sk_island_rock", None)},
    regions=dict({k: [(*_ray(_SL_C, a, r), 5.5, 5.5) for r in range(11, 46, 3)] for k, a in _SL_A.items()},
                 prism=[(_SL_C[0], _SL_C[1], 8, 7)]),
    tint=(1.02, 1.0, 1.04), dark=0.03,
    scatter=[("sk_crystal_dim", SKP, 2, False, 18, "edge", 993, 7)],
    props=[
        # the prism itself, and the six crystals round its foot that each catch one colour
        ("sk_crystal_spire", SKP, 54, 47, 10, "core"),
        ("sk_crystal_gold", SKP, 46, 54, 3, "core"), ("sk_crystal_blue", SKP, 62, 44, 3, "core"),
        # the red ray where you come in: Ingrid's camp, her lenses on a stand
        ("ff_patched_tent", SKP, 50, 90, 4, "core"), ("cs_lens_telescope", CSP, 60, 90, 4, "core"),
        # along the rays: crystal grown in each one's colour
        ("cs_gem_rose_bed", "assets/tiles/caelora/gems/", 50, 78, 2, False),
        ("cs_crystal_burst", CSP, *_ray(_SL_C, 150, 30), 3, "core"),
        ("sk_crystal_gold", SKP, *_ray(_SL_C, 210, 28), 4, "core"),
        ("cs_crystal_tree_blue", CSP, *_ray(_SL_C, 330, 34), 5, "core"),
        ("cs_crystal_tree_violet", CSP, *_ray(_SL_C, 30, 30), 5, "core"),
        ("cs_gem_amethyst_spires", "assets/tiles/caelora/gems/", *_ray(_SL_C, 30, 40), 4, "core"),
        ("cs_gem_sapphire_spires", "assets/tiles/caelora/gems/", *_ray(_SL_C, 330, 41), 4, "core"),
        # the green ray's far end, where the light runs out and the crystal's gone grey
        ("cs_crystal_grey_core", CSP, 54, 9, 5, "core"), ("cs_crystal_dark", CSP, 51, 15, 3, "core"),
    ],
)


# THE COIL. The Lenswold's founders found a fossil shell the size of an island in the cloud, coiled like a ram's horn,
# and walled it off and wrote nothing down. You walk it from the mouth inward, round and round, through the walls it
# grew between its chambers, each with one gap in it, to the chamber at the middle where the animal lived. The shell's
# been dead for longer than the sky's been falling, and it's still not empty.
_CO_C = (54, 52)
_CO_PATH = _spiral(_CO_C[0], _CO_C[1], 6, 43, 2.15, 100)
SPECS["The Coil"] = dict(
    slug="coil", W=108, H=104, region="The Lenswold", seed=993, sky=True, sky_depth=4.5,
    desc="A fossil shell the size of an island, coiled like a ram's horn. You walk it from the mouth inward, through the "
         "walls between its chambers, to where the animal lived.",
    mode="islands", shore_w=1.0,
    # A SPIRAL: one wide band coiling in from the mouth to the living chamber, with the drop between the whorls. The
    # septa cross the band with one gap each, on alternate sides, so the walk weaves; two breaches through the shell let
    # you cut across a whorl when you know where they are.
    land=[(_CO_C[0], _CO_C[1], 9, 8, 0), (*_CO_PATH[-1], 7, 5, 0)],
    atoll_poly=[(_line(_CO_PATH), 11.0, []),
                (_line([(54, 26), (54, 14)]), 7.0, []),          # a breach through the north whorls
                (_line([(78, 64), (90, 70)]), 7.0, [])],         # and one through the east
    flats=[], lakes=[], rivers=[], open=[], outline=[], passes=[],
    rocks=[],
    pools=[(46, 56, 2.2, 1.6, 0)],
    roads=[],
    portal=(int(_CO_PATH[-1][0]), int(_CO_PATH[-1][1]) + 3),
    giver=("hz_coil_gwen", (int(_CO_PATH[-1][0]) + 6, int(_CO_PATH[-1][1]) + 1)),
    subzones=[("The Living Chamber", 42, 41, 24, 22), ("The Inner Whorl", 26, 24, 56, 56),
              ("The Middle Whorl", 12, 8, 84, 88), ("The Mouth", 30, 84, 50, 20), ("The Outer Whorl", 0, 0, 108, 104)],
    materials={"land": (CG + "cs_travertine", "sky/ground/sk_white_stone"),
               "nacre": (CG + "cs_pool_stone", "sky/ground/kh_white_marble_clean"),
               "suture": ("sky/ground/sk_sandstone", CG + "cs_white_scree"),
               "pool_s": (CG + "cs_turquoise_pool", None),
               "pool_d": ("sky/ground/sk_lake_deep", None),
               "water_s": ("sky/ground/sk_cloud_solid", None),
               "water_d": ("sky/ground/sk_cloud_dusk", None),
               "rock": ("sky/ground/sk_gold_sandstone", "sky/ground/sk_sandstone")},
    regions={"nacre": [(_CO_C[0], _CO_C[1], 9, 8)] + [(*_CO_PATH[i], 5, 5) for i in range(4, 30, 6)],
             "suture": [(*_CO_PATH[i], 4, 4) for i in range(33, len(_CO_PATH), 7)]},
    # the septa: walls across the band, every one with a gap at one side (the gap side alternates)
    rock_lines=[],
    tint=(1.0, 0.98, 1.02), dark=0.06,
    scatter=[("sk_rubble_flowers", SKP, 2, False, 10, "edge", 994, 9)],
    props=[
        # the mouth, where Gwen's camped with her hammer and her notebooks
        ("ff_patched_tent", SKP, int(_CO_PATH[-1][0]) + 11, int(_CO_PATH[-1][1]) + 3, 4, "core"),
        ("cs_notetaking_desk", CSP, int(_CO_PATH[-1][0]) + 2, int(_CO_PATH[-1][1]) - 4, 3, "core"),
        # along the whorls: what the founders left, and what the shell grew
        ("cs_specimen_case", CSP, *_CO_PATH[60], 4, "core"), ("cs_scholar_statue", CSP, *_CO_PATH[44], 5, "core"),
        ("sk_crystal_slab", SKP, *_CO_PATH[34], 4, "core"), ("cs_broken_lens", CSP, *_CO_PATH[24], 3, "core"),
        ("sk_dome_fragment", SKP, *_CO_PATH[14], 4, "core"),
    ],
    # the way on: a door of shell at the back of the living chamber, and the light behind it from somewhere else
    great_tree=("wt_crystal_door", SKP, _CO_C[0], _CO_C[1] + 6, 9),
    tree_leads_to="The Salar",
)


def _coil_septa():
    """Walls across the Coil's band at every sixth point of the spiral, starting a whorl in, each with its gap on
    alternate sides (the inner side, then the outer)."""
    out = []
    path = _CO_PATH
    for k, i in enumerate(range(10, len(path) - 6, 7)):
        (x0, y0), (x1, y1) = path[i - 1], path[i + 1]
        tx, ty = x1 - x0, y1 - y0
        L = _m.hypot(tx, ty) or 1.0
        nx, ny = -ty / L, tx / L
        cx, cy = path[i]
        # the band is 11 wide: the wall runs from one side to about 4 tiles short of the other
        if k % 2 == 0:
            a, b = (cx + nx * 5.0, cy + ny * 5.0), (cx - nx * 1.5, cy - ny * 1.5)
        else:
            a, b = (cx - nx * 5.0, cy - ny * 5.0), (cx + nx * 1.5, cy + ny * 1.5)
        out.append(([(round(a[0], 1), round(a[1], 1)), (round(b[0], 1), round(b[1], 1))], 2.2))
    return out


SPECS["The Coil"]["rock_lines"] = _coil_septa()


# THE HEDGEWILD. House Delacorte planted a maze on its own island for the pleasure of its guests, and when the house fell
# nobody came to cut it. Three centuries on the hedges are twice a man's height, the paths between them have gone to
# meadow, and the guests who went in on the last night of the last party never came out. The maze still keeps its
# shape: three rings round a folly, every ring with its gate somewhere you don't expect, and a long walk outside the
# hedges along the island's north edge to the family's tomb.
SPECS["The Hedgewild"] = dict(
    slug="hedgewild", W=104, H=104, region="The Crownlands", seed=994, sky=True, sky_depth=4.0,
    desc="A garden maze three centuries overgrown on an island of its own. The guests who went in on the house's last "
         "night never came out.",
    mode="islands", shore_w=1.2,
    land=[(52, 97, 9, 5, 0)],
    land_poly=[[(8, 10), (30, 5), (70, 4), (96, 9), (99, 40), (97, 70), (98, 90), (82, 96), (64, 95), (52, 101),
                (40, 95), (24, 96), (6, 91), (4, 60), (7, 34)]],
    flats=[], lakes=[], rivers=[], open=[], outline=[], passes=[],
    rocks=[],
    # THE MAZE, drawn as its hedges: an outer ring, a middle ring and an inner ring round the folly, each broken where
    # its gates are, and spurs between the rings that close off the obvious way round
    rock_lines=[
        # the outer ring: the gate's in the south; a breach in the north-west corner lets out onto the long walk, and a
        # second at the north-east lets back in
        ([(28, 16), (78, 16)], 2.8), ([(90, 26), (90, 86)], 2.8), ([(14, 86), (46, 86)], 2.8), ([(58, 86), (90, 86)], 2.8),
        ([(14, 86), (14, 28)], 2.8),
        # the middle ring: its gates are in the north and the east
        ([(28, 30), (46, 30)], 2.6), ([(58, 30), (76, 30)], 2.6), ([(76, 30), (76, 46)], 2.6), ([(76, 58), (76, 72)], 2.6),
        ([(28, 72), (76, 72)], 2.6), ([(28, 30), (28, 72)], 2.6),
        # the inner ring round the folly: its gate's in the west
        ([(40, 40), (64, 40)], 2.4), ([(64, 40), (64, 62)], 2.4), ([(40, 62), (64, 62)], 2.4), ([(40, 40), (40, 46)], 2.4),
        ([(40, 56), (40, 62)], 2.4),
        # the spurs: east of the south gate (so you go west first), across the north corridor (so the long walk's the
        # way round), and between the middle and inner rings in the south-east and north
        ([(60, 72), (60, 86)], 2.4), ([(52, 16), (52, 30)], 2.4), ([(64, 62), (76, 62)], 2.4), ([(52, 30), (52, 40)], 2.4),
    ],
    pools=[(20, 22, 2.0, 1.6, 0), (82, 23, 2.0, 1.6, 0)],
    roads=[],
    portal=(52, 99),
    giver=("hz_hedgewild_arthur", (59, 96)),
    subzones=[("The Folly", 40, 40, 24, 22), ("The Inner Walks", 28, 30, 48, 42), ("The Outer Walks", 14, 16, 76, 70),
              ("The Long Walk", 4, 2, 96, 14), ("The Carriage Sweep", 36, 86, 34, 18)],
    materials={"land": (CG + "cs_manicured_turf", CG + "cs_flower_meadow"),
               "gravel": (CG + "cs_white_gravel", CG + "cs_overgrown_paving"),
               "court": (CG + "cs_mossy_courtyard", CG + "cs_overgrown_paving"),
               "pool_s": (CG + "cs_turquoise_pool", None),
               "pool_d": ("sky/ground/sk_lake_deep", None),
               "water_s": ("sky/ground/sk_cloud_solid", None),
               "water_d": ("sky/ground/sk_cloud_gold", None),
               "rock": (CG + "cs_fern_floor", CG + "cs_emerald_moss")},
    regions={"court": [(52, 51, 9, 8), (52, 96, 8, 4)],
             "gravel": [(52, 9, 30, 3), (20, 22, 5, 4), (84, 22, 5, 4)]},
    tint=(1.03, 1.0, 0.94), dark=0.03,
    scatter=[("cs_rose_sapling", CSP, 2, False, 16, "edge", 995, 8)],
    props=[
        # the carriage sweep, outside the gate: Arthur's barrow and his shears, the house's gate standing open
        ("cs_estate_gate", CSP, 52, 90, 6, False), ("cs_wheelbarrow", CSP, 44, 96, 2, "core"),
        # the folly in the middle, and the fountain in front of it
        ("cs_tiered_fountain", CSP, 52, 49, 4, "core"), ("cs_pergola_bench", CSP, 46, 56, 3, "core"),
        ("cs_guardian_statue", CSP, 58, 45, 5, "core"),
        # the walks: topiary gone shaggy, benches nobody's sat on
        ("cs_spiral_topiary", CSP, 22, 78, 4, "core"), ("cs_spiral_topiary", CSP, 84, 78, 4, "core"),
        ("cs_cube_hedge", CSP, 34, 36, 3, "core"), ("cs_star_bench", CSP, 70, 36, 3, "core"),
        ("cs_marble_planter", CSP, 70, 66, 3, "core"), ("cs_flower_arch", CSP, 21, 40, 4, False),
        # the long walk: a line of cypress along the edge, and the family's tomb at the east end
        ("cs_cypress_row", CSP, 30, 10, 5, "core"), ("cs_cypress_row", CSP, 64, 10, 5, "core"),
        ("cs_keepsake_memorial", CSP, 88, 12, 4, "core"), ("sk_temple_gate", SKP, 80, 12, 6, "core"),
    ],
)


# THE SALAR. Behind the Coil's shell door, and out of a hole in the cloud: the salt flat of Uyuni from the Bolivian
# altiplano, whole, sitting in the sky. White salt in plates to the edge of the world, a stretch where the rain's lying
# on it and it shows the sky back so well you can't tell which way is up, an island of black rock and giant cactus in
# the middle of the white, the red lagoon where the flamingos are, and the geysers steaming at the south end. It's open
# all the way across. Everything out there can see you coming, and you can see it.
SPECS["The Salar"] = dict(
    slug="salar", W=128, H=112, region="The Lenswold", seed=995, sky=True, sky_depth=5.0,
    desc="The salt flat of Uyuni, whole, sitting in the sky. White salt to the edge of the world, a mirror of rainwater "
         "you can't tell from the sky, a cactus island, a red lagoon and the geysers.",
    mode="islands", shore_w=0.8,
    # ONE GREAT OPEN FLAT, NOTHING LIKE A MAZE: a ragged white outline as big as the map will hold, bitten into by the
    # drop in deep bays, and split almost across by the Crack, a rift in the salt you cross at either end or at the
    # salt bridge in the middle. The open ground is the point: you're seen, and you see.
    land=[(18, 96, 8, 6, 0.3)],
    land_poly=[[(10, 30), (22, 14), (44, 8), (54, 20), (64, 12), (86, 6), (110, 14), (122, 32), (104, 44), (124, 62),
                (114, 90), (96, 104), (78, 92), (58, 106), (36, 102), (20, 92), (30, 76), (12, 76), (18, 60), (6, 46)]],
    flats=[], lakes=[(84, 78, 4.0, 3.0, 0), (94, 84, 2.4, 2.0, 0), (78, 88, 2.4, 2.0, 0)],
    rivers=[], open=[], outline=[], passes=[],
    # the black rock of the cactus island standing up in a broken ring, and the Crack: a rift in the salt nearly all the
    # way across, with two salt bridges over it
    rocks=[],
    rock_lines=[([(14, 60), (24, 57), (34, 59)], 3.2), ([(42, 58), (54, 55), (66, 57), (78, 54), (86, 55)], 3.2),
                ([(94, 53), (104, 50)], 3.2)],
    rock_rings=[(42, 30, 11, 2.6, [20, 140, 250])],
    pools=[(96, 28, 7.0, 4.5, 0.2),                                          # the red lagoon
           (84, 78, 3.0, 2.2, 0), (94, 84, 1.8, 1.4, 0), (78, 88, 1.8, 1.4, 0)],    # the geysers
    roads=[],
    portal=(58, 103),
    giver=("hz_salar_wilmer", (65, 100)),
    subzones=[("The White", 0, 0, 128, 112), ("The Mirror", 52, 40, 44, 34), ("Incahuasi", 28, 16, 28, 28),
              ("The Red Lagoon", 84, 14, 36, 28), ("The Morning Geysers", 68, 70, 38, 30), ("The Crack", 18, 46, 100, 16)],
    materials={"land": ("shimmering_flats/materials/sf_salt_white", "shimmering_flats/materials/sf_salt_polygon"),
               "crust": ("shimmering_flats/materials/sf_salt_plates", None),
               "mirror": ("shimmering_flats/materials/sf_salt_glazed", "sky/ground/ae_reflecting_pool"),
               "black": ("sky/ground/vy_storm_rock", "sky/ground/sk_storm_rock"),
               "pink": ("southern_needles/materials/sn_salt_crust", None),
               "pool_s": (CG + "cs_violet_pool", None),
               "pool_d": (CG + "cs_violet_pool", "sky/ground/sk_lake_deep"),
               "water_s": ("sky/ground/sk_cloud_solid", None),
               "water_d": ("sky/ground/sk_cloud_sun", None),
               "rock": ("sky/ground/vy_spire_rock", "sky/ground/sk_storm_rock")},
    regions={"mirror": [(74, 46, 18, 10)], "crust": [(26, 82, 12, 9), (106, 70, 9, 11), (70, 22, 12, 8), (44, 72, 10, 7)],
             "black": [(42, 30, 9, 9)], "pink": [(96, 28, 10, 7)]},
    prismatic=True,
    tint=(1.03, 1.02, 1.04), dark=0.0,
    scatter=[("sk_rock_pillar", SKP, 4, "core", 6, "edge", 996, 14),
             # the giant cactus on the island, a grove of them (rows would read as planted)
             ("10_tall_saguaro_cactus", "assets/tiles/durotar/", 5, "core", 12, (33, 21, 51, 39), 997, 4)],
    props=[
        # where you come out: Wilmer's camp, a fire and his maps
        ("vy_signal_fire", BLD, 52, 101, 4, "core"), ("ae_supply_crates", BLD, 66, 98, 3, "core"),
        # the stone tree, standing alone on the white
        ("sk_crag", SKP, 26, 88, 6, "core"),
    ],
)



# ============================================================================ WINTERSPRING (4 Dec 2026)
# Kyle: "maybe have 2 skull zones and 1 frontier zone in all of WS". Two skull maps off two of Winterspring's open
# maps, and a frontier behind one of them. Not to be told where any of them is. No two the same topology as anything
# already hidden (docs/secret_rules.md): THE COMB, THE BRANCHED GORGE and THE HOURGLASS are new.
WSP_PS = "assets/tiles/plaguelands_secrets/props/"
WSP_AS = "assets/tiles/aspen/props/"
WSP_ST = "assets/tiles/stonetalon/props/"
WSP_FW = "assets/tiles/felwood/props/"
WSP_AZ = "assets/tiles/azshara/props/"

# THE HOLLOW FANGS. Where the first frostsaber riders were laid to rest with their cats, long before Everlook. A
# ridge runs along the top of the map, and five long valleys hang off it like the teeth of a comb, each one ending in
# a barrow. The riders and their sabers never quite left, and the cold keeps them company.
SPECS["The Hollow Fangs"] = dict(
    slug="hollow_fangs", W=110, H=96, region="Winterspring West", seed=1021,
    desc="Five long valleys hanging off one ridge like the teeth of a comb, a barrow at the end of every one. The "
         "first frostsaber riders were buried here with their cats, and neither of them ever quite left.",
    # THE COMB: the spine is the broad ridge-top along the north; the teeth are five valleys running south from it,
    # split by ribs of rock that start a little below the spine, so every tooth opens onto it. You come up the middle
    # tooth from the south, walk the spine, and go down the others one by one.
    mode="canyon", shore_w=1.6,
    lakes=[(28, 80, 3.5, 2.4, 0), (78, 72, 3.0, 2.2, 0)],
    rivers=[],
    flats=[],
    open=[],
    outline=[[(6, 10), (30, 6), (55, 8), (80, 5), (104, 10), (106, 30), (104, 60), (102, 86), (90, 88), (78, 86),
              (64, 90), (55, 94), (46, 90), (32, 88), (18, 86), (6, 84), (4, 56), (5, 30)]],
    passes=[([(55, 96), (55, 86)], 8)],
    rocks=[],
    rock_lines=[([(24, 30), (23, 60), (24, 88)], 5.0), ([(44, 28), (45, 58), (44, 90)], 5.0),
                ([(66, 28), (65, 58), (66, 90)], 5.0), ([(86, 30), (87, 60), (86, 88)], 5.0)],
    roads=[],
    portal=(55, 93),
    giver=("hz_fangs_ysolde", (60, 88)),
    subzones=[("The Spine", 0, 0, 110, 26), ("The Westmost Fang", 0, 26, 24, 70), ("The Long Fang", 24, 26, 21, 70),
              ("The Middle Fang", 45, 26, 21, 70), ("The Broken Fang", 66, 26, 20, 70),
              ("The Eastmost Fang", 86, 26, 24, 70), ("The Rider's Barrow", 40, 2, 30, 18)],
    materials={"land": ("cold_lands/ground/cl_snow_wind", "aspen/materials/asp_snow_packed"),
               "frost": ("cold_lands/ground/cl_lichen_rock_snow", "cold_lands/ground/cl_stone_frost"),
               "barrow": ("cold_lands/ground/cl_barrow_turf", "cold_lands/ground/cl_snow_trampled"),
               "scree": ("cold_lands/ground/cl_scree_snow", "cold_lands/ground/cl_moraine"),
               "water_s": ("cold_lands/ground/cl_river_ice", None),
               "water_d": ("cold_lands/ground/cl_icehole_water", None),
               "rock": ("underdark/materials/ud_frost_rock", "cold_lands/ground/cl_glacier_wall")},
    regions={"frost": [(55, 16, 40, 6)], "barrow": [(14, 80, 6, 4), (34, 82, 6, 4), (76, 82, 6, 4), (96, 80, 6, 4),
                                                    (55, 10, 8, 4)],
             "scree": [(14, 40, 5, 6), (96, 44, 5, 6), (76, 40, 4, 5)]},
    tint=(0.90, 0.96, 1.08), dark=0.08,
    scatter=[("ps_snow_pines", WSP_PS, 5, "core", 22, "edge", 1022, 6),
             ("asp_pine_krummholz", WSP_AS, 4, "core", 10, "land", 1023, 9),
             ("ps_bone_heap_snow", WSP_PS, 2, False, 8, "land", 1024, 12)],
    props=[
        # a barrow at the end of every tooth but the middle one, and the riders' captain's on the spine
        ("ps_barrow_mound", WSP_PS, 14, 80, 5, "core"), ("ps_barrow_mound", WSP_PS, 34, 82, 5, "core"),
        ("ps_barrow_mound", WSP_PS, 76, 82, 5, "core"), ("ps_barrow_mound", WSP_PS, 55, 10, 6, "core"),
        ("ps_wardstone", WSP_PS, 48, 12, 5, "core"), ("ps_wardstone", WSP_PS, 62, 12, 5, "core"),
        ("ps_elven_lamp_post", WSP_PS, 20, 20, 4, "core"), ("ps_elven_lamp_post", WSP_PS, 90, 20, 4, "core"),
        ("ps_broken_wardstone", WSP_PS, 34, 46, 4, "core"), ("ps_broken_wardstone", WSP_PS, 76, 48, 4, "core"),
        ("ps_mammoth_skull", WSP_PS, 14, 52, 3, False), ("ps_bone_heap_snow", WSP_PS, 96, 60, 2, False),
        ("ps_glacier_seracs", WSP_PS, 100, 18, 5, "core"), ("ps_glacier_seracs", WSP_PS, 10, 16, 5, "core"),
    ],
    # the way on: a frozen fall at the foot of the eastmost tooth, and a hollow behind the ice that goes down and out
    # into somewhere that smells of sulphur
    great_tree=("ps_frozen_waterfall", WSP_PS, 96, 84, 11),
    tree_leads_to="The Ten Thousand Smokes",
)

# THE TEN THOUSAND SMOKES. Behind the Fangs' frozen fall, and a long way from it: the Valley of Ten Thousand Smokes,
# out of Katmai in Alaska, whole. In 1912 the ground there opened and filled the valley with ash hundreds of feet
# deep, and the ash smoked for years. Rivers have cut narrow gorges down through it since. A dome of lava stands
# where the ground opened, snow volcanoes ring the valley, and at the far end a river comes over a falls where the
# brown bears fish.
SPECS["The Ten Thousand Smokes"] = dict(
    slug="ten_thousand_smokes", W=128, H=104, region="Winterspring West", seed=1031,
    desc="A valley floored with ash hundreds of feet deep, smoking from ten thousand vents. Rivers have cut narrow "
         "gorges down through it, a dome of black lava stands where the ground opened, and the bears fish at the "
         "falls.",
    # THE BRANCHED GORGE: the valley floor is open from wall to wall, but two rivers have cut gorges through the ash
    # from the north-west and the north-east, meeting in the middle and running out south-east as one. The gorges are
    # deep, cold and fast: you cross where the ash has fallen in and made a ford, or not at all. The lava dome stands
    # in the fork between them.
    mode="canyon", shore_w=1.0,
    lakes=[],
    rivers=[([(6, 18), (20, 26), (36, 38), (50, 50), (62, 58)], 7.0, 0.6),
            ([(122, 14), (106, 24), (90, 36), (76, 48), (62, 58)], 7.0, 0.6),
            ([(62, 58), (74, 68), (90, 76), (104, 84), (120, 90)], 8.0, 0.6)],
    flats=[(28, 32, 4.2, 4.2), (98, 30, 4.2, 4.2), (82, 72, 4.6, 4.6), (52, 50, 4.0, 4.0)],
    open=[],
    outline=[[(4, 8), (24, 5), (44, 10), (64, 6), (84, 10), (104, 5), (124, 8), (124, 36), (120, 60), (124, 98),
              (100, 100), (80, 96), (60, 100), (36, 98), (14, 100), (4, 80), (8, 56), (4, 32)]],
    passes=[([(26, 104), (26, 94)], 8)],
    rocks=[(118, 70, 4, 6)],
    rock_rings=[(64, 24, 7, 1.8, [270])],          # the dome: a ring of black lava with one way in
    roads=[],
    portal=(26, 101),
    giver=("hz_smokes_hal", (32, 97)),
    subzones=[("The Ash Floor", 0, 0, 128, 104), ("The Lethe Gorges", 0, 10, 128, 84),
              ("Novarupta", 50, 10, 28, 28), ("The Fumarole Fields", 20, 60, 40, 36),
              ("Baked Mountain", 96, 36, 32, 40), ("The Falls", 100, 80, 28, 24)],
    materials={"land": ("stonetalon/materials/st_ash_plain", "stonetalon/materials/st_pumice_gravel"),
               "dunes": ("stonetalon/materials/st_ash_dunes", "stonetalon/materials/st_ash_gully"),
               "steam": ("stonetalon/materials/st_steaming_ground", "stonetalon/materials/st_sulphur"),
               "snow": ("cold_lands/ground/cl_snow_wind", "cold_lands/ground/cl_scree_snow"),
               "basalt": ("stonetalon/materials/st_basalt", "stonetalon/materials/st_scoria"),
               "water_s": ("stonetalon/materials/st_creek_gravel", None),
               "water_d": ("cold_lands/ground/cl_mere_deep", None),
               "rock": ("stonetalon/materials/st_basalt_cliff", "stonetalon/materials/st_obsidian")},
    regions={"dunes": [(40, 80, 12, 8), (90, 50, 10, 6)], "steam": [(38, 76, 10, 8), (24, 66, 6, 5)],
             "snow": [(112, 52, 10, 14), (14, 14, 10, 6), (64, 92, 12, 6)], "basalt": [(64, 24, 8, 7)]},
    tint=(1.02, 0.97, 0.92), dark=0.07,
    scatter=[("st_fumarole", WSP_ST, 4, "core", 14, (16, 58, 60, 96), 1032, 6),
             ("st_steam_vents", WSP_ST, 3, "core", 10, "land", 1033, 12),
             ("st_pumice_pile", WSP_ST, 2, False, 14, "land", 1034, 8),
             ("st_obsidian_boulder", WSP_ST, 3, "core", 8, "edge", 1035, 12)],
    props=[
        # where you come out: Hal's camp, a tent, a fire and his instruments
        ("st_scout_camp", WSP_ST, 38, 96, 4, "core"),
        # Novarupta: the dome inside its ring
        ("st_cinder_cone", WSP_ST, 64, 22, 7, "core"),
        # the falls at the far end, and the bears' fishing rocks
        ("asp_boulder_split", WSP_AS, 112, 96, 3, "core"), ("asp_boulder_lichen", WSP_AS, 116, 82, 3, "core"),
        # baked mountain: snow over black rock
        ("ps_snow_boulder", WSP_PS, 110, 46, 3, "core"), ("ps_snow_pines", WSP_PS, 116, 56, 5, "core"),
        ("st_lava_tube_mouth", WSP_ST, 120, 64, 4, "core"),
    ],
)

# THE SINGING ICE. Two frozen basins joined by a narrow neck, high under the peaks. In the north basin the wind blows
# through a forest of ice blades as tall as a house and they sing, all of them, in a chord. In the south a pine wood
# froze in a single night with every branch mid-sway, round a lake that never thawed. Something keeps the choir in
# tune.
SPECS["The Singing Ice"] = dict(
    slug="singing_ice", W=104, H=100, region="Winterspring North", seed=1041,
    desc="Two frozen basins joined by a narrow neck. In one, a forest of ice blades sings in the wind; in the other, "
         "a pine wood froze in a single night round a lake that never thawed.",
    # THE HOURGLASS: two broad basins, north and south, and nothing between them but one narrow neck through the
    # rock. The north basin is crowded with ice blades standing in rows (the choir), so it's walked in lanes; the south
    # is open round its frozen lake.
    mode="canyon", shore_w=1.6,
    lakes=[(52, 74, 10, 6, 0)],
    rivers=[],
    flats=[],
    open=[(52, 28, 42, 20, 0), (52, 74, 40, 20, 0)],
    outline=[],
    passes=[([(52, 46), (52, 56)], 7), ([(52, 100), (52, 90)], 8)],
    rocks=[],
    rock_grid=[(20, 14, 84, 42, 10, 2.4, (0, 4, 7))],     # the choir: ice blades in rows, a few fallen out
    roads=[],
    portal=(52, 97),
    giver=("hz_singing_pete", (58, 93)),
    subzones=[("The Choir", 8, 6, 88, 44), ("The Neck", 42, 42, 20, 16), ("The Still Wood", 8, 54, 88, 42),
              ("The Unthawed Lake", 38, 64, 28, 20), ("The Conductor's Stand", 40, 6, 24, 14)],
    materials={"land": ("cold_lands/ground/cl_snow_wind", "cold_lands/ground/cl_snow_steppe"),
               "ice": ("cold_lands/ground/cl_glacier_ice", "underdark/materials/ud_ice_floor"),
               "trampled": ("cold_lands/ground/cl_snow_trampled", "cold_lands/ground/cl_scree_snow"),
               "water_s": ("cold_lands/ground/cl_river_ice", None),
               "water_d": ("cold_lands/ground/cl_river_ice", None),
               "rock": ("underdark/materials/ud_ice_wall", "cold_lands/ground/cl_glacier_wall")},
    regions={"ice": [(52, 28, 34, 14)], "trampled": [(52, 90, 8, 5), (52, 12, 8, 4)]},
    tint=(0.88, 0.95, 1.10), dark=0.05,
    scatter=[("ps_frozen_dead_tree", WSP_PS, 6, "core", 26, (14, 58, 90, 92), 1042, 6),
             ("ps_snow_pines", WSP_PS, 5, "core", 14, "edge", 1043, 7)],
    props=[
        ("ps_ice_boulder_frozen", WSP_PS, 40, 12, 4, "core"), ("ps_ice_boulder_frozen", WSP_PS, 64, 12, 4, "core"),
        ("ps_elven_arch", WSP_PS, 52, 10, 6, "core"),
        ("ps_stone_hearth", WSP_PS, 46, 92, 2, False),
    ],
)


def tile_kind(spec, gx, gy):
    """0 land, 1 shallow, 2 deep, 3 rock; on a sky map 5 the drop and 6 walkable cloud."""
    f = fields(spec, gx, gy)
    kind = np.zeros(np.shape(gx), int)
    if spec.get("sky"):
        kind[f["wet"] > 0] = SKY_CLOUD
        kind[f["deep"] > 0] = SKY_DROP
        dry = f["wet"] <= 0
        kind[dry & (f["pool"] > 0)] = 1
        kind[dry & (f["pool"] > spec.get("pool_shore", 1.3))] = 2
        kind[f["rock"] > 0] = 3
        return kind
    kind[f["wet"] > 0] = 1
    kind[f["deep"] > 0] = 2
    kind[f["rock"] > 0] = 3
    return kind


# =============================================================================== THE TILE MAP
_ASPECT = {}


def _aspect(path):
    if path not in _ASPECT:
        with Image.open(path) as im:
            _ASPECT[path] = im.size[0] / im.size[1]
    return _ASPECT[path]


def build_zone(name):
    spec = SPECS[name]
    W, H = spec["W"], spec["H"]
    z = Tilemap(name, W, H, spec["desc"])
    z.region = spec["region"]
    z.is_town = False
    z.hidden_skull = True
    z.fill("grass", "base")
    ys, xs = np.mgrid[0:H, 0:W]
    gx, gy = xs + 0.5, ys + 0.5
    f = fields(spec, gx, gy)
    kind = tile_kind(spec, gx, gy)
    for y in range(H):
        for x in range(W):
            k = kind[y, x]
            if k == 1:
                z.set_tile(x, y, "shallow_water", "base")
            elif k == 2:
                z.set_tile(x, y, "deep_water", "base")
            elif k in (3, SKY_DROP):
                z.set_tile(x, y, "dirt", "base")
                z.set_tile(x, y, "cliff", "collision")
            elif f["road"][y, x] > 0:
                z.set_tile(x, y, "path", "base")
            elif k == SKY_CLOUD or spec.get("sky"):
                pass
            elif spec["mode"] == "islands" and f["land"][y, x] < 1.5:
                z.set_tile(x, y, "sand", "base")
    px, py = spec["portal"]
    z.collision_layer[py][px] = None
    z.set_tile(px, py, "portal", "interaction")
    gid, (gx0, gy0) = spec["giver"]
    npcs = [(gx0, gy0)]
    # props: guarded, never on water, a portal, the giver or the road
    placed, skipped = 0, []
    props = list(spec["props"])
    # ROWS: an orchard is planted in lines, and the lines are the point of it
    for (pname, pdir, x0, y0, x1, y1, dx, dy, h) in spec.get("prop_rows", []):
        for yy in range(y0, y1 + 1, dy):
            for xx in range(x0, x1 + 1, dx):
                props.append((pname, pdir, xx + ((yy // dy) % 2), yy, h, "core"))
    props += _scatter(spec, kind)
    props += _wellstone_falls(spec, kind)
    for (pname, pdir, cx, by, h, solid) in props:
        cx, by = int(round(cx)), int(round(by))
        path = f"{pdir}{pname}.png"
        if not os.path.exists(path):
            raise FileNotFoundError(path)
        wt = max(1, round(h * _aspect(path)))
        ax, ay = cx - wt // 2, by - h + 1
        core = []
        if solid:
            rows = max(1, round(h * 0.4))
            for yy in range(ay + h - rows, ay + h):
                for xx in range(ax + int(wt * 0.2), max(ax + int(wt * 0.8), ax + int(wt * 0.2) + 1)):
                    core.append((xx, yy))
        bad = None
        for (xx, yy) in core or [(cx, by)]:
            if not (0 <= xx < W and 0 <= yy < H):
                bad = "off-map"
            elif kind[yy, xx] in (1, 2, SKY_DROP):
                bad = "water"
            elif abs(xx - px) <= 2 and abs(yy - py) <= 4:
                bad = "portal"
            elif any(abs(xx - nx) <= 1 and abs(yy - ny) <= 1 for nx, ny in npcs):
                bad = "npc"
            elif f["road"][yy, xx] > -0.6:
                bad = "road"
        if bad:
            skipped.append((pname, cx, by, bad))
            continue
        z.add_landmark(path, ax, ay, wt, h, solid=False)
        for (xx, yy) in core:
            if z.interaction_layer[yy][xx] is None:
                z.collision_layer[yy][xx] = "landmark"
        placed += 1
    if spec.get("great_tree"):
        z.great_tree_door = _great_tree(z, spec, kind)
    z.add_subzone(name, 0, 0, W, H)
    for (sn, x, y, w, h) in spec["subzones"]:
        z.add_subzone(sn, x, y, w, h)
    _seal_unreachable(z, (px, py - 2))
    z.props_skipped = skipped
    return z


def _scatter(spec, kind):
    """SCATTER: props spread by rule rather than one by one, so a map's edges and shores are dressed all the
    way round (Kyle: "make it cool... not just a boring map"). Each entry is
    (sprite, dir, height, solid, how many, where, seed[, spacing]) and `where` is "shore" (dry ground beside
    water), "edge" (dry ground beside the rock), "rock" (the rock's lip, so trees frame the walls), "land", or a
    box (x0, y0, x1, y1) of dry ground. Seeded, so the same map comes out every time. The usual guard still
    turns away anything on water, the road, the portal or the giver."""
    import random
    H, W = kind.shape
    out = []
    for entry in spec.get("scatter", []):
        pname, pdir, h, solid, n, where, seed = entry[:7]
        gap = entry[7] if len(entry) > 7 else 4
        rng = random.Random(seed)

        def near(x, y, kinds, r):
            for yy in range(max(0, y - r), min(H, y + r + 1)):
                for xx in range(max(0, x - r), min(W, x + r + 1)):
                    if kind[yy, xx] in kinds:
                        return True
            return False
        cands = []
        for y in range(2, H - 2):
            for x in range(2, W - 2):
                k = kind[y, x]
                if isinstance(where, tuple):
                    ok = k == 0 and where[0] <= x <= where[2] and where[1] <= y <= where[3]
                elif where == "shore":
                    ok = k == 0 and near(x, y, (1, 2), 1)
                elif where == "edge":
                    ok = k == 0 and near(x, y, (3, SKY_DROP), 2)
                elif where == "rock":
                    ok = k == 3 and near(x, y, (0,), 2)
                elif where == "cloud":
                    ok = k == SKY_CLOUD and not near(x, y, (SKY_DROP,), 2)
                else:
                    ok = k == 0
                if ok and spec.get("scatter_clear"):       # never on top of anything placed by hand
                    ok = not any(abs(x - q[2]) < (h + q[4]) * 0.6 + 1 and -(q[4] + 1) < y - q[3] < h + 1
                                 for q in spec.get("props", []))
                if ok:
                    cands.append((x, y))
        rng.shuffle(cands)
        took = []
        for (x, y) in cands:
            if len(took) >= n:
                break
            if all(abs(x - tx) + abs(y - ty) >= gap for tx, ty in took):
                took.append((x, y))
        out += [(pname, pdir, x, y, h, solid) for (x, y) in took]
    return out


def _wellstone_falls(spec, kind):
    """On a sky map every pool spills off the nearest edge (docs/worldtree_brief.md, the wellstones: Kyle, "unlimited
    water pouring off the island"). From each pool's middle, the nearest way to the drop in eight directions; the fall
    stands on the last ground before it."""
    if not spec.get("sky"):
        return []
    H, W = kind.shape
    out = []
    for (cx, cy, rx, ry, rot) in spec.get("pools", []):
        best = None
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1)):
            x, y, n = int(cx), int(cy), 0
            while 0 < x + dx < W - 1 and 0 < y + dy < H - 1 and kind[y + dy, x + dx] != SKY_DROP:
                x, y, n = x + dx, y + dy, n + 1
            if 0 < x + dx < W - 1 and 0 < y + dy < H - 1 and kind[y, x] not in (1, 2, SKY_DROP) \
                    and (best is None or n < best[0]):
                best = (n, x, y)
        if best:
            pass  # the edge falls prop is gone (Kyle, 21 Nov 2026: "lets remove this prop... it doesnt work")
    return out


def _great_tree(z, spec, kind):
    """The great tree: drawn over everything under it, its roots solid, the ground under its crown
    walkable. Returns the tile behind the trunk where a secret door can stand (world/secrets.py,
    kind "behind"): the renderer draws the tree back over whatever is hidden there, and goes
    see-through only when you're standing under it yourself."""
    pname, pdir, cx, by, h = spec["great_tree"]
    path = f"{pdir}{pname}.png"
    wt = max(1, round(h * _aspect(path)))
    ax, ay = cx - wt // 2, by - h + 1
    z.add_landmark(path, ax, ay, wt, h, solid=False)
    z.landmarks[-1]["occluder"] = True
    # the trunk and roots: the bottom three rows, the middle half
    for yy in range(by - 2, by + 1):
        for xx in range(ax + wt // 4, ax + wt - wt // 4):
            if 0 <= xx < z.width and 0 <= yy < z.height and kind[yy, xx] == 0:
                z.collision_layer[yy][xx] = "landmark"
    # under the crown: open ground, so you can get round behind the trunk
    for yy in range(ay + 1, by - 2):
        for xx in range(ax + 1, ax + wt - 1):
            if 0 <= xx < z.width and 0 <= yy < z.height and kind[yy, xx] == 0 \
                    and z.collision_layer[yy][xx] == "landmark":
                z.collision_layer[yy][xx] = None
    return (cx, by - 6)


def _seal_unreachable(z, start):
    from collections import deque
    seen = {start}
    q = deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if 0 <= n[0] < z.width and 0 <= n[1] < z.height and n not in seen and z.is_walkable(*n):
                seen.add(n)
                q.append(n)
    sealed = 0
    for y in range(z.height):
        for x in range(z.width):
            if (x, y) not in seen and z.is_walkable(x, y) and (x, y) != start:
                if z.base_layer[y][x] == "shallow_water":
                    z.set_tile(x, y, "deep_water", "base")
                else:
                    z.set_tile(x, y, "cliff", "collision")
                sealed += 1
    z.sealed = sealed


def register_baked(zone, baked_dir, chunk=20):
    for cy in range(0, zone.height, chunk):
        for cx in range(0, zone.width, chunk):
            fn = f"{baked_dir}/ground_{cx}_{cy}.jpg"
            if not _chunk_exists(fn):
                return False
            w, h = min(chunk, zone.width - cx), min(chunk, zone.height - cy)
            zone.add_ground_chunk(fn, cx, cy, w, h)
            zone.ground_chunks[-1]["exact"] = True
            zone.add_water_chunk(fn, cx, cy, w, h)
            zone.add_obstacle_chunk(fn, cx, cy, w, h)
    return True


# ============================================================================ THE WETLANDS (8 Dec 2026)
# One skull map off the Wetlands' south, placed blind (Kyle is never told where). Kyle: skull zones "should be fun".
# A new topology, not one already hidden (docs/secret_rules.md): THE BRAID.
WET_STV = "assets/tiles/stranglethorn/props/"
WET_FE = "assets/tiles/feralas/props/"
WET_EK = "assets/tiles/eastern_kingdoms/props/"
WET_PS = "assets/tiles/plaguelands_secrets/props/"
WET_MG = "assets/tiles/moonglade/props/"
WET_BLD = "assets/buildings/"

# THE ROUGAROU'S RUN. The bayou families brought their stories through with their water, and one of them came true.
# Three black channels braid across the map from west to east, crossing and parting again, so the dry ground between
# them is a string of long diamond-shaped hummocks joined where the channels run shallow. The rougarou hunts the
# hummocks at night, the feux follets lead travellers off the fords, and an old traiteuse keeps a fire at the near end.
SPECS["The Rougarou's Run"] = dict(
    slug="rougarous_run", W=118, H=92, region="Wetlands South", seed=1061,
    desc="Three black channels braiding across the swamp, crossing and parting again, and long hummocks of cypress "
         "between them. The families tell a story about what hunts out here at night. Out here it isn't a story.",
    # THE BRAID: three channels run west to east, and each one swaps places with its neighbour twice, so the dry
    # ground is cut into diamonds. Where two channels cross, the water spreads and runs shallow: those are the fords,
    # and the only ways from one hummock to the next. You come in at the south-west and work east.
    mode="canyon", shore_w=1.5,
    lakes=[],
    rivers=[([(2, 24), (24, 30), (42, 46), (60, 60), (78, 46), (96, 30), (116, 24)], 7.0, 0.5),
            ([(2, 46), (22, 46), (42, 30), (60, 24), (78, 30), (96, 46), (116, 46)], 7.0, 0.5),
            ([(2, 68), (24, 62), (42, 46), (60, 32), (78, 46), (96, 62), (116, 68)], 7.0, 0.5)],
    flats=[(42, 46, 5.0, 5.0), (60, 28, 4.6, 4.6), (78, 46, 5.0, 5.0), (60, 56, 4.4, 4.4), (22, 46, 4.0, 4.0),
           (96, 46, 4.0, 4.0), (32, 36, 3.6, 3.6), (88, 36, 3.6, 3.6)],
    open=[],
    outline=[[(4, 8), (30, 5), (60, 9), (90, 5), (114, 9), (114, 40), (112, 64), (114, 86), (90, 88), (60, 86),
              (34, 89), (18, 86), (6, 84), (4, 60), (6, 34)]],
    passes=[([(14, 92), (14, 82)], 8)],
    rocks=[],
    roads=[],
    portal=(14, 89),
    giver=("hz_run_eulalie", (20, 80)),
    subzones=[("The Braid", 0, 0, 118, 92), ("The Near Hummock", 0, 66, 44, 26), ("The Crossing of Three", 34, 20, 52, 48),
              ("The Feux Follets", 80, 48, 38, 30), ("The Rougarou's Hummock", 80, 0, 38, 30),
              ("The Drowned Cabin", 0, 0, 34, 30)],
    materials={"land": ("tirisfal/materials/tf_marsh_moss", "feralas/ground/fe_moss"),
               "bog": ("stranglethorn/materials/stv_bog", "silverpine/materials/sp_peat"),
               "camp": ("feralas/ground/fe_gnoll_dirt", "tirisfal/materials/tf_shore_mud"),
               "grass": ("feralas/ground/fe_marsh_grass", None),
               "water_s": ("stranglethorn/materials/stv_swamp", None),
               "water_d": ("tirisfal/materials/tf_pond_deep", None),
               "rock": ("silverpine/materials/sp_cliff_a", "silverpine/materials/sp_moss_rock")},
    regions={"bog": [(100, 14, 12, 8), (14, 14, 10, 8), (100, 64, 10, 8)], "camp": [(20, 80, 6, 4)],
             "grass": [(60, 76, 18, 6), (60, 12, 16, 5)]},
    tint=(0.92, 1.0, 0.92), dark=0.14,
    scatter=[("fe_moss_curtain_tree", WET_FE, 10, "core", 26, "edge", 1062, 6),
             ("ek_willow", WET_EK, 9, "core", 10, "land", 1063, 9),
             ("ps_reed_clump", WET_PS, 3, False, 14, "land", 1064, 8)],
    props=[
        # the traiteuse's fire at the near end, and the cabin the families' story says the rougarou took
        ("ps_bog_lantern_post", WET_PS, 24, 78, 4, "core"), ("ev_home_stilts", WET_BLD, 14, 22, 8, "core"),
        ("stv_boat_wreck", WET_STV, 26, 20, 3, "core"), ("stv_fish_rack", WET_STV, 30, 82, 3, "core"),
        # the crossing of three: a dead cypress standing in the middle of the water, lanterns on the fords
        ("stv_tree_dead_giant", WET_STV, 60, 46, 8, "core"), ("ps_bog_lantern_post", WET_PS, 42, 50, 4, "core"),
        ("ps_bog_lantern_post", WET_PS, 78, 50, 4, "core"),
        # the rougarou's hummock: bones and a den under the roots
        ("stv_raptor_nest", WET_STV, 100, 16, 3, "core"), ("fe_sinking_tree", WET_FE, 104, 12, 7, "core"),
        ("stv_moss_curtain", WET_STV, 92, 20, 5, "core"),
        # the feux follets' water: lily rafts and drowned snags
        ("fe_dead_snag", WET_FE, 100, 70, 7, "core"), ("mg_reed_bed", WET_MG, 90, 72, 4, False),
    ],
)


# ============================================================================ THE BADLANDS (8 Dec 2026)
# One skull map off the Badlands' north, placed blind (Kyle is never told where). A new topology: THE GRAND STAIR.
BAD_SN = "assets/tiles/southern_needles/props/"
BAD_DP = "assets/tiles/dungeon_props/"
BAD_CL = "assets/tiles/cave_landmarks/"

# THE GRAND STAIR. The doubling brought a piece of the Grand Staircase through whole: five long cliff terraces, one
# above the other, each its own colour (chocolate, vermilion, white, grey and pink), climbing to the north-east. Each
# terrace is a long tilted shelf, and the only way up from one to the next is a single ramp, never where the last one
# was. You come in on the lowest step and climb.
def _step(i):
    """The i-th terrace, from the bottom: a long shelf tilted up to the east, 18 tiles above the one below it."""
    y0, x0, x1 = 92 - 18 * i, 4 + 8 * i, 76 + 8 * i
    return [(x0, y0 + 2), (x1, y0 - 5), (x1, y0 + 6), (x0, y0 + 12)]


def _ramp(i, x):
    """The one ramp up from step i to step i+1, at x."""
    a, b = _step(i), _step(i + 1)
    top = a[0][1] + (a[1][1] - a[0][1]) * (x - a[0][0]) / (a[1][0] - a[0][0])
    bot = b[3][1] + (b[2][1] - b[3][1]) * (x - b[3][0]) / (b[2][0] - b[3][0])
    return ([(x, int(top) + 2), (x + 2, int(bot) - 2)], 4)


_STEPS = [_step(i) for i in range(5)]
SPECS["The Grand Stair"] = dict(
    slug="grand_stair", W=118, H=112, region="Badlands North", seed=1081,
    desc="Five cliffs stacked like steps, each one a different colour, climbing out of the red toward a sky that's "
         "too big. Somebody's built a camp on the bottom step. Something lives on the top one.",
    mode="canyon", shore_w=1.5,
    lakes=[(32, 100, 3.0, 2.0, 0)],
    rivers=[],
    flats=[],
    open=[],
    outline=_STEPS,
    # the ramps: one up from each step, at a different place every time
    passes=[([(16, 111), (16, 102)], 8), _ramp(0, 58), _ramp(1, 30), _ramp(2, 92), _ramp(3, 54)],
    rocks=[(46, 98, 2.4, 2.0), (82, 82, 2.2, 2.0), (62, 64, 2.4, 2.0), (42, 46, 2.2, 2.0), (98, 26, 2.4, 2.0)],
    roads=[],
    portal=(16, 109),
    giver=("hz_stair_ezra", (22, 100)),
    subzones=[("The Grand Stair", 0, 0, 118, 112), ("The Chocolate Step", 0, 84, 84, 28),
              ("The Vermilion Step", 10, 66, 84, 24), ("The White Step", 18, 48, 84, 24),
              ("The Grey Step", 26, 30, 84, 24), ("The Pink Step", 34, 0, 84, 30)],
    materials={"land": ("southern_needles/materials/sn_hardpan", "southern_needles/materials/sn_dust_pebbles"),
               "choc": ("southern_needles/materials/sn_shaded_red", "southern_needles/materials/sn_camp_dirt"),
               "verm": ("southern_needles/materials/sn_red_sand", None),
               "white": ("southern_needles/materials/sn_sandstone_pale", "southern_needles/materials/sn_salt_crust"),
               "grey": ("southern_needles/materials/sn_stone_cracks", "southern_needles/materials/sn_scree"),
               "pink": ("southern_needles/materials/sn_layered_stone", None),
               "camp": ("southern_needles/materials/sn_camp_dirt", None),
               "water_s": ("southern_needles/materials/sn_pool_shallow", None),
               "water_d": ("southern_needles/materials/sn_pool_deep", None),
               "rock": ("stonetalon/materials/st_sandstone_cliff", "southern_needles/materials/sn_layered_stone")},
    regions={k: [(x0 + 14 + 24 * j, y0 + 4 - 2 * j, 14, 5) for j in range(3)]
             for k, (x0, y0) in zip(("choc", "verm", "white", "grey", "pink"),
                                    ((4 + 8 * i, 92 - 18 * i) for i in range(5)))} | {"camp": [(22, 100, 6, 4)]},
    tint=(1.0, 0.96, 0.9), dark=0.06,
    scatter=[("sn_saguaro", BAD_SN, 7, "core", 10, "land", 1082, 10),
             ("sn_desert_sage", BAD_SN, 3, False, 18, "land", 1083, 8),
             ("sn_dead_shrub", BAD_SN, 4, False, 12, "land", 1084, 9)],
    props=[
        # the hermit's camp on the bottom step
        ("sn_hide_tent", BAD_SN, 18, 96, 5, "core"), ("sn_cook_fire", BAD_SN, 26, 102, 3, "core"),
        ("sn_water_trough", BAD_SN, 36, 102, 3, "core"), ("sn_windsock", BAD_SN, 10, 100, 5, "core"),
        # cairns beside every ramp, the old surveyors' marks
        ("sn_cairn", BAD_SN, 64, 86, 3, "core"), ("sn_cairn", BAD_SN, 36, 72, 3, "core"),
        ("sn_cairn", BAD_SN, 98, 48, 3, "core"), ("sn_cairn", BAD_SN, 60, 36, 3, "core"),
        # an arch on the white step, bones on the grey, the lion's den on the pink
        ("sn_rock_arch", BAD_SN, 74, 60, 7, "core"), ("sn_rib_bones", BAD_SN, 70, 42, 3, "core"),
        ("sn_kodo_skull", BAD_SN, 96, 20, 3, "core"), ("sn_layered_stack", BAD_SN, 106, 14, 6, "core"),
        ("dino_skeleton", BAD_CL, 46, 78, 6, "core"),
    ],
)

# ============================================================================ THE SEARING GORGE (8 Dec 2026)
# One skull map off the Gorge Rim, placed blind (Kyle is never told where). A new topology: THE BOULDER MAZE.
SG_ST = "assets/tiles/stonetalon/props/"
SG_PS = "assets/tiles/plaguelands_secrets/props/"
SG_DP = "assets/tiles/skull_rock/props/"

# THE HIDDEN FOLK'S FIELD. Iceland came through with its lava fields, and with the people who live in the rocks: the
# huldufolk, who Icelanders still build roads around. Here nobody built a road at all. The whole map is an old lava
# field crowded with great moss-grown hummocks, and the only ground between them is a maze of narrow moss lanes. In the
# middle stands the Elf Church, one huge rock with a ring of open ground round it. The trolls who were caught by the
# sunrise stand where they stopped, Gryla keeps her cave in the north-west, and her cat waits by the hot spring.
def _maze():
    """A real maze, grown and then braided: a 7 x 6 grid of 14-tile cells over the field, a seeded depth-first walk
    knocks the walls through, a few more walls fall so there are loops (a maze with only one way is a chore, not
    fun), and the walls that stay are drawn as chains of uneven lava mounds, never one round blob. The middle six cells
    are opened into the Elf Church's ring. You come in at the east, in the middle row."""
    import random
    rnd = random.Random(1101)
    C, R, S, X0, Y0 = 7, 6, 14, 6, 6
    walls = {("v", i, j) for i in range(C - 1) for j in range(R)} | {("h", i, j) for i in range(C) for j in range(R - 1)}
    seen, stack = {(6, 3)}, [(6, 3)]
    while stack:
        i, j = stack[-1]
        nxt = [(ni, nj) for ni, nj in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1))
               if 0 <= ni < C and 0 <= nj < R and (ni, nj) not in seen]
        if not nxt:
            stack.pop()
            continue
        ni, nj = rnd.choice(nxt)
        walls.discard(("v", min(i, ni), j) if ni != i else ("h", i, min(j, nj)))
        seen.add((ni, nj))
        stack.append((ni, nj))
    for w in rnd.sample(sorted(walls), 3):          # the braid: loops, so a dead end isn't the only answer
        walls.discard(w)
    church = {(i, j) for i in (2, 3, 4) for j in (2, 3)}
    walls = {w for w in walls if not ((w[1], w[2]) in church and
                                      ((w[1] + 1, w[2]) if w[0] == "v" else (w[1], w[2] + 1)) in church)}
    out = []
    for kind, i, j in sorted(walls):
        steps = [t + rnd.uniform(-0.8, 0.8) for t in (0.5, 4.0, 7.5, 11.0, 14.0)]
        if kind == "v":
            x, ya = X0 + S * (i + 1), Y0 + S * j
            pts = [(x + rnd.uniform(-1.6, 1.6), ya + t) for t in steps]
        else:
            xa, y = X0 + S * i, Y0 + S * (j + 1)
            pts = [(xa + t, y + rnd.uniform(-1.6, 1.6)) for t in steps]
        for px, py in pts:
            big = rnd.random() < 0.3
            out.append((round(px, 1), round(py, 1), round(rnd.uniform(2.0, 3.0) + big, 1),
                        round(rnd.uniform(1.8, 2.8) + big * 0.8, 1)))
    return out + [(55, 48, 6.0, 4.4), (51, 45, 3.0, 2.6)]          # the Elf Church itself, a split rock


SPECS["The Hidden Folk's Field"] = dict(
    slug="hidden_folks_field", W=110, H=96, region="The Gorge Rim", seed=1101,
    desc="An old lava field so crowded with moss-grown mounds that there's no straight line across it. The Icelanders "
         "who came through with it leave milk out on the rocks, and they say the rocks aren't empty.",
    mode="canyon", shore_w=1.5,
    lakes=[(13, 82, 3.6, 2.8, 0)],
    rivers=[],
    flats=[],
    open=[],
    outline=[[(4, 6), (40, 3), (80, 5), (106, 4), (107, 40), (107, 60), (105, 92), (70, 93), (36, 92), (4, 91),
              (3, 60), (5, 30)]],
    passes=[([(110, 48), (100, 48)], 8)],
    rocks=_maze(),
    roads=[],
    portal=(108, 48),
    giver=("hz_field_gudrun", (98, 54)),
    subzones=[("The Hidden Folk's Field", 0, 0, 110, 96), ("The Milk Stones", 90, 34, 20, 28),
              ("The Elf Church", 34, 34, 42, 28), ("The Stoned Trolls", 62, 0, 48, 34),
              ("Gryla's Cave", 0, 0, 34, 34), ("The Cat's Spring", 0, 62, 34, 34)],
    materials={"land": ("stonetalon/materials/st_wet_moss", "hillsbrad/materials/hb_moss_rock"),
               "lava": ("stonetalon/materials/st_basalt", "stonetalon/materials/st_scoria"),
               "church": ("stonetalon/materials/st_ash_plain", None),
               "steam": ("stonetalon/materials/st_steaming_ground", "stonetalon/materials/st_sulphur"),
               "camp": ("stonetalon/materials/st_camp_earth", None),
               "water_s": ("stonetalon/materials/st_crater_shallow", None),
               "water_d": ("stonetalon/materials/st_crater_deep", None),
               "rock": ("stonetalon/materials/st_basalt_cliff", "stonetalon/materials/st_obsidian")},
    regions={"lava": [(64, 6, 40, 20), (8, 36, 24, 20)], "church": [(48, 42, 14, 12)],
             "steam": [(6, 74, 16, 14)], "camp": [(96, 52, 6, 4)]},
    tint=(0.94, 1.0, 0.95), dark=0.12,
    scatter=[("st_moss_boulder", SG_ST, 5, "core", 16, "land", 1102, 9),
             ("st_pumice_pile", SG_ST, 3, False, 14, "land", 1103, 8)],
    props=[
        # Gudrun's place at the near end: the milk stones, a cairn
        ("st_rim_cairn", SG_ST, 92, 44, 4, "core"), ("st_moss_boulder", SG_ST, 104, 58, 5, "core"),
        # the trolls the sunrise caught, standing where they stopped
        ("st_obsidian_boulder", SG_ST, 69, 14, 6, "core"), ("st_obsidian_boulder", SG_ST, 97, 27, 6, "core"),
        ("st_obsidian_boulder", SG_ST, 83, 12, 5, "core"),
        # Gryla's cave mouth and her pots
        ("st_lava_tube_mouth", SG_ST, 12, 12, 7, "core"), ("bone_pile", SG_DP, 16, 16, 3, "core"),
        # the cat's spring: steam and seracs off the glacier's edge
        ("st_fumarole", SG_ST, 17, 86, 4, "core"), ("ps_glacier_seracs", SG_PS, 9, 78, 5, "core"),
    ],
)

# ============================================================================ THE BURNING STEPPES (8 Dec 2026)
# One skull map off the West Steppes, placed blind (Kyle is never told where). A new topology: THE WORM-RUN.
BS_CL = "assets/tiles/cave_landmarks/"

# THE FLAMING CLIFFS. Mongolia came through with the herders, and a piece of the Gobi came with it: Bayanzag, the red
# cliffs where the dinosaur eggs were found. Nothing here was cut by water. The only ground is a net of trenches the
# Olgoi-Khorkhoi ploughed through the red rock, and a worm's trail branches the way a worm does: one trunk out of the
# camp, splitting in two, and each of those splitting again, each branch narrower than the one it came from, until
# they end in the chambers where it stopped to turn. Most branches go nowhere else. One old pair of tunnels has met
# in the north, so there's a single loop. You come in at the bottom of the trunk.
def _trench(*pts):
    return list(pts)


SPECS["The Flaming Cliffs"] = dict(
    slug="flaming_cliffs", W=120, H=104, region="The West Steppes", seed=1121,
    desc="Red cliffs in a grey desert, cut through and through with trenches too smooth and too round for water to have "
         "made. The herders won't graze here. They say the trenches are still being dug.",
    mode="canyon", shore_w=1.2,
    lakes=[(70, 91, 2.6, 1.8, 0)],
    rivers=[],
    flats=[],
    # the chambers: the camp, the two forks, and the turning chambers at the ends of the branches
    open=[(58, 88, 13, 8, 0), (60, 68, 6, 5, 0), (32, 58, 6, 5, 20), (88, 58, 6, 5, -20), (30, 32, 5, 5, 0),
          (90, 32, 5, 5, 0), (14, 82, 9, 7, 15), (14, 12, 9, 7, -10), (54, 16, 9, 6, 0), (104, 86, 9, 7, -15),
          (106, 12, 10, 8, 10), (64, 40, 8, 6, 0)],
    outline=[],
    passes=[([(60, 104), (60, 94)], 8),
            # the trunk, out of the camp
            (_trench((60, 88), (56, 80), (62, 74), (60, 68)), 9),
            # the first split, and the second
            (_trench((60, 68), (50, 70), (42, 64), (32, 58)), 7),
            (_trench((60, 68), (70, 66), (78, 60), (88, 58)), 7),
            (_trench((32, 58), (24, 66), (18, 72), (14, 82)), 6),
            (_trench((32, 58), (36, 48), (30, 40), (30, 32)), 6),
            (_trench((88, 58), (96, 66), (100, 76), (104, 86)), 6),
            (_trench((88, 58), (84, 48), (90, 40), (90, 32)), 6),
            # the last splits, narrowest
            (_trench((30, 32), (22, 26), (16, 18), (14, 12)), 5),
            (_trench((30, 32), (38, 24), (46, 22), (54, 16)), 5),
            (_trench((90, 32), (98, 24), (104, 18), (106, 12)), 5),
            (_trench((90, 32), (80, 36), (72, 40), (64, 40)), 5),
            # the one place two tunnels met
            (_trench((54, 16), (60, 26), (64, 40)), 4)],
    rocks=[(12, 84, 1.8, 1.5), (18, 78, 1.4, 1.2), (102, 88, 1.6, 1.4), (110, 10, 1.8, 1.6), (50, 14, 1.4, 1.2)],
    roads=[],
    portal=(60, 101),
    giver=("hz_cliffs_bolormaa", (53, 87)),
    subzones=[("The Flaming Cliffs", 0, 0, 120, 104), ("The Herders' Well", 44, 78, 32, 26),
              ("The Egg Ledges", 0, 68, 30, 30), ("The Almas Cave", 0, 0, 30, 26),
              ("The Saxaul Grove", 40, 4, 28, 22), ("The Singing Dunes", 54, 30, 22, 18),
              ("The Bone Pit", 90, 72, 30, 32), ("The Worm's Nest", 90, 0, 30, 26)],
    materials={"land": ("southern_needles/materials/sn_cracked_clay", "southern_needles/materials/sn_gravel_scatter"),
               "sand": ("southern_needles/materials/sn_rippled_sand", "southern_needles/materials/sn_dust_drift"),
               "red": ("southern_needles/materials/sn_red_sand", "southern_needles/materials/sn_shaded_red"),
               "salt": ("southern_needles/materials/sn_salt_crust", None),
               "camp": ("southern_needles/materials/sn_camp_dirt", None),
               "water_s": ("southern_needles/materials/sn_pool_shallow", None),
               "water_d": ("southern_needles/materials/sn_pool_deep", None),
               "rock": ("southern_needles/materials/sn_layered_stone", "southern_needles/materials/sn_undercut")},
    regions={"sand": [(64, 40, 8, 5), (54, 16, 7, 4)], "red": [(14, 82, 7, 5), (106, 12, 8, 6), (104, 86, 6, 5)],
             "salt": [(70, 88, 5, 3)], "camp": [(54, 88, 6, 4)]},
    tint=(1.0, 0.95, 0.9), dark=0.08,
    scatter=[("sn_dead_shrub", BAD_SN, 4, False, 14, "land", 1122, 9),
             ("sn_thornbush", BAD_SN, 4, False, 10, (40, 4, 68, 26), 1123, 6),
             ("sn_boulder_red", BAD_SN, 4, "core", 10, "edge", 1124, 10)],
    props=[
        # Bolormaa's camp by the well: her tent, her fire, her water jars
        ("sn_hide_tent", BAD_SN, 50, 84, 5, "core"), ("sn_cook_fire", BAD_SN, 58, 90, 3, "core"),
        ("sn_clay_vessel", BAD_SN, 66, 88, 2, "core"), ("sn_drying_rack", BAD_SN, 64, 84, 3, "core"),
        # the egg ledges: the old bones in the red
        ("dino_skeleton", BS_CL, 14, 80, 6, "core"), ("sn_split_stone", BAD_SN, 8, 86, 3, "core"),
        # the almas cave: the stones he piles at its mouth (the mouth itself is the great_tree below)
        ("sn_stone_pile", BAD_SN, 22, 16, 3, "core"),
        # the saxaul grove
        ("sn_dead_shrub", BAD_SN, 56, 14, 4, "core"), ("sn_thornbush", BAD_SN, 50, 18, 3, "core"),
        # the bone pit: what the worm didn't finish
        ("dragon_bones", BS_CL, 104, 84, 6, "core"), ("sn_rib_bones", BAD_SN, 98, 88, 3, "core"),
        ("sn_kodo_skull", BAD_SN, 108, 90, 3, "core"),
        # the worm's nest: the hoodoos round the hole it turns in
        ("sn_rock_spire", BAD_SN, 100, 10, 6, "core"), ("sn_rock_spire", BAD_SN, 112, 16, 5, "core"),
        # a cairn where every fork splits, the way the herders mark a road
        ("sn_cairn", BAD_SN, 60, 64, 3, "core"), ("sn_cairn", BAD_SN, 34, 54, 3, "core"),
        ("sn_cairn", BAD_SN, 86, 54, 3, "core"),
    ],
    # the way on (9 Dec 2026): the Almas's cave goes further back than anyone's followed it, and comes out a long way
    # north, somewhere cold and green
    great_tree=("cave_entrance", BS_CL, 14, 17, 11),
    tree_leads_to="The Eight Lakes",
)

# THE EIGHT LAKES. Behind the Almas's cave, and a long way north of the Gobi: Naiman Nuur, in Mongolia's Khangai
# mountains, whole. A high volcanic plateau where old lava flows dammed eight lakes, with golden larch round their
# shores and a cinder cone standing over the east end. The herders say every lake has a lus, a spirit of the water,
# and every mountain a savdag, its master, and you ask before you take anything from either. Here nobody asked.
EL_NB = "assets/tiles/burning_steppes/props/"
SPECS["The Eight Lakes"] = dict(
    slug="eight_lakes", W=128, H=104, region="The West Steppes", seed=1131,
    desc="A high plateau of old lava and golden larch, cold even in summer, with eight lakes strung across it and a "
         "black cinder cone over the east end. Every lake has a spirit, and none of them is happy.",
    # THE NECKLACE: the cone's last flow came down in a ring and dammed the eighth lake, the biggest, inside it; the
    # other seven are strung round the outside. So the plateau is two worlds: the wide outer ground, lake after lake
    # through the larch and over the lava, and the eighth lake's own shore inside the wall, reached only through the
    # three places the flow never closed. The cone stands in the north-east corner, with one way into its crater.
    mode="canyon", shore_w=1.4,
    lakes=[(24, 74, 11, 7, 20), (16, 66, 5, 4, 0), (30, 80, 6, 4, 0),          # the first, by Tseveen's shore
           (18, 42, 9, 11, -10), (26, 34, 6, 5, 0),                             # the second, in the larch
           (44, 16, 12, 6, 5), (36, 22, 5, 4, 0),                               # the third, under the lava
           (80, 14, 11, 6, -5), (90, 20, 5, 4, 0),                              # the fourth
           (104, 40, 8, 10, 10), (110, 32, 5, 4, 0),                            # the fifth
           (110, 70, 9, 9, 0), (102, 78, 6, 4, 0),                              # the sixth, the cold lake
           (82, 90, 12, 6, 0), (70, 94, 6, 4, 0),                               # the seventh
           (64, 54, 15, 10, 0), (54, 60, 7, 5, 0), (76, 48, 7, 5, 0)],         # the eighth
    rivers=[],
    flats=[],
    open=[],
    outline=[[(4, 12), (22, 4), (46, 6), (70, 3), (96, 6), (124, 4), (126, 34), (121, 58), (126, 84), (118, 100),
              (90, 99), (62, 101), (34, 97), (10, 100), (3, 78), (7, 52), (2, 30)]],
    passes=[([(14, 104), (14, 94)], 7)],
    rocks=[(30, 58, 2, 3), (98, 84, 3, 2), (62, 24, 3, 2)],       # lava tongues off the ring
    rock_rings=[(115, 13, 7, 1.8, [230]),           # the cone: a crater with one way in, from the south-west
                (64, 54, 30, 22, 4.6, [200, 330, 100])],   # the flow round the eighth lake, open in three places
    roads=[],
    portal=(14, 101),
    giver=("hz_lakes_tseveen", (22, 92)),
    subzones=[("The Eight Lakes", 0, 0, 128, 104), ("Tseveen's Shore", 0, 82, 40, 22),
              ("The Larch Woods", 0, 22, 34, 50), ("The Lava Fields", 30, 0, 64, 26),
              ("The Cone", 102, 0, 26, 26), ("The Cold Lake", 94, 56, 34, 30), ("The Eighth Lake", 44, 38, 42, 30)],
    materials={"land": ("aspen/materials/asp_grass_summer", "aspen/materials/asp_turf_grazed"),
               "larch": ("aspen/materials/asp_duff_gold", "aspen/materials/asp_needle_mat"),
               "lava": ("stonetalon/materials/st_basalt", "stonetalon/materials/st_scoria"),
               "shore": ("aspen/materials/asp_wet_stone", "aspen/materials/asp_creek_gravel"),
               "water_s": ("aspen/materials/asp_pond_shallow", None),
               "water_d": ("aspen/materials/asp_pond_deep", None),
               "rock": ("stonetalon/materials/st_basalt_cliff", "aspen/materials/asp_granite_lichen")},
    regions={"larch": [(10, 40, 12, 22), (98, 94, 14, 6), (36, 66, 8, 6)],
             "lava": [(62, 14, 18, 7), (115, 13, 5, 4), (60, 26, 5, 4), (94, 58, 4, 4)],
             "shore": [(64, 54, 19, 13), (110, 70, 12, 12)]},
    tint=(0.98, 1.0, 1.02), dark=0.06,
    scatter=[("asp_pine_tall", WSP_AS, 6, "core", 14, (4, 30, 42, 70), 1132, 8),
             ("asp_pine_young", WSP_AS, 4, "core", 10, "land", 1133, 10),
             ("asp_boulder_lichen", WSP_AS, 3, "core", 8, "edge", 1134, 10),
             ("st_obsidian_boulder", WSP_ST, 3, "core", 8, (30, 0, 94, 26), 1135, 9)],
    props=[
        # Tseveen's camp where you come out: his ger, his rack and the ovoo he keeps on the shore
        ("nb_ger_small", EL_NB, 30, 94, 5, "core"), ("nb_felt_rack", EL_NB, 38, 98, 4, "core"),
        ("nb_ovoo", EL_NB, 18, 86, 5, "core"),
        # an ovoo on the neck between every pair of lakes, the way the herders mark a place they ask before crossing
        ("nb_ovoo", EL_NB, 20, 56, 4, "core"), ("nb_ovoo", EL_NB, 30, 24, 4, "core"), ("nb_ovoo", EL_NB, 62, 8, 4, "core"),
        ("nb_ovoo", EL_NB, 96, 26, 4, "core"), ("nb_ovoo", EL_NB, 112, 54, 4, "core"), ("nb_ovoo", EL_NB, 96, 86, 4, "core"),
        ("nb_ovoo", EL_NB, 48, 88, 4, "core"),
        # the cone: black rock round its crater
        ("st_obsidian_boulder", WSP_ST, 106, 22, 3, "core"), ("st_obsidian_boulder", WSP_ST, 122, 24, 3, "core"),
        # the eighth lake: a fallen larch into the water, and the bones of what the spirit took
        ("asp_snag_standing", WSP_AS, 48, 50, 6, "core"), ("ps_bone_heap_snow", WSP_PS, 80, 64, 2, False),
    ],
)

# ============================================================================ UN'GORO (22 Dec 2026)
# LOST PROPERTY. The crater's machines sort everything that comes in by where it belongs. What belongs to nobody they can
# find goes here. A new topology, THE COMB: one long aisle up the west side with straight bays running off it like the
# teeth of a comb, every bay a different length and holding one kind of thing, because that's how a machine puts away
# what it can't throw out. Two of the bays have been knocked through at the back, by something that wouldn't stay in its
# own.
LP_NV, LP_ASH, LP_SK = "assets/tiles/caelora/props/", "assets/tiles/ashenvale/props/", "assets/tiles/sky/props/"
LP_FE, LP_AZ, LP_GO = "assets/tiles/feralas/props/", "assets/tiles/azshara/props/", "assets/tiles/goblin_shared/props/"
LP_BL = "assets/buildings/"
LP_EA = "assets/tiles/lost_property/props/"
SPECS["Lost Property"] = dict(
    slug="lost_property", scatter_clear=True, W=116, H=100, region="The Understory", seed=1141,
    desc="A stone aisle with bays running off it, swept clean, and every bay stacked to the roof with things that somebody "
         "must have wanted once. A good many of them never came from Azeroth. There's a number on each of them. It's very quiet.",
    mode="canyon", shore_w=1.0, lakes=[], rivers=[], flats=[],
    open=[(94, 14, 11, 7, 0), (100, 53, 10, 8, 0), (13, 90, 9, 7, 0)],
    outline=[],
    passes=[([(13, 99), (13, 10)], 9),                 # the aisle
            ([(13, 14), (94, 14)], 11),                # wheels and hulls
            ([(13, 34), (58, 34)], 10),                # small things
            ([(13, 53), (100, 53)], 11),               # the likenesses
            ([(13, 71), (74, 71)], 9),                 # lights
            ([(13, 88), (46, 88)], 10),                # the counter
            ([(58, 34), (66, 42), (68, 53)], 5)],      # knocked through at the back
    rocks=[],
    roads=[],
    portal=(13, 97),
    giver=("hz_lost_winnie", (36, 87)),
    subzones=[("Lost Property", 0, 0, 116, 100), ("The Counter", 18, 80, 34, 16), ("Lights", 18, 65, 60, 13),
              ("Small Things", 18, 28, 46, 13), ("Things That Went", 18, 6, 62, 16), ("The Last Bay", 80, 4, 30, 20),
              ("Likenesses", 18, 46, 66, 14), ("The Long Wait", 86, 42, 28, 22)],
    materials={"land": ("sky/ground/sk_ancient_slabs", "sky/ground/sk_ruin_rubble"),
               "sand": ("sky/ground/kh_temple_floor_clean", None),
               "inlay": ("sky/ground/sk_broken_inlay", None),
               "bronze": ("sky/ground/sk_ancient_bronze", None),
               "runes": ("sky/ground/vy_rune_platform", None),
               "water_s": ("stonetalon/materials/st_crater_shallow", None),
               "water_d": ("stonetalon/materials/st_crater_deep", None),
               "rock": ("underdark/materials/ud_rock_wall", None)},
    regions={"bronze": [(94, 14, 9, 5)], "runes": [(100, 53, 8, 6)], "inlay": [(36, 88, 9, 4), (40, 34, 14, 4)]},
    tint=(0.92, 0.96, 1.04), dark=0.12,
    scatter=[("lp_suitcase_wall", LP_EA, 3, "core", 7, "edge", 1142, 7), ("lp_umbrella_heap", LP_EA, 2, "core", 5, "edge", 1143, 9),
             ("lp_shoe_heap", LP_EA, 2, "core", 5, "edge", 1144, 9), ("ash_travel_trunks", LP_ASH, 3, "core", 7, "edge", 1145, 7),
             ("cs_trunk_stack", LP_NV, 3, "core", 6, "edge", 1146, 8), ("lp_bicycle_heap", LP_EA, 3, "core", 3, "edge", 1147, 12),
             ("cs_scroll_crate", LP_NV, 2, "core", 6, "edge", 1148, 7), ("lp_suitcase_open", LP_EA, 2, "core", 4, "edge", 1149, 9)],
    props=[
        # Earth's things, here and nowhere else in the world (Kyle, 21 Dec 2026; docs/archive/lost_property_props_prompt.md)
        ("lp_counter", LP_EA, 33, 86, 3, "core"),
        ("lp_umbrella_rack", LP_EA, 41, 85, 2, "core"),
        ("lp_grandfather_clock", LP_EA, 28, 85, 4, "core"),
        ("lp_coat_rail", LP_EA, 45, 90, 3, "core"),
        ("lp_suitcase_open", LP_EA, 26, 91, 2, "core"),
        ("lp_street_lamp", LP_EA, 24, 68, 5, "core"),
        ("lp_traffic_light", LP_EA, 34, 68, 4, "core"),
        ("lp_vending_machine", LP_EA, 44, 68, 4, "core"),
        ("lp_television", LP_EA, 54, 68, 3, "core"),
        ("lp_street_lamp", LP_EA, 64, 68, 5, "core"),
        ("lp_washing_machine", LP_EA, 30, 75, 3, "core"),
        ("lp_rotary_phone", LP_EA, 50, 75, 2, "core"),
        ("lp_phone_box", LP_EA, 72, 71, 5, "core"),
        ("lp_suitcase_wall", LP_EA, 26, 31, 4, "core"),
        ("lp_teddy_shelf", LP_EA, 34, 31, 3, "core"),
        ("lp_dolls_house", LP_EA, 42, 31, 4, "core"),
        ("lp_rocking_horse", LP_EA, 50, 31, 3, "core"),
        ("lp_gumball", LP_EA, 56, 31, 3, "core"),
        ("lp_shoe_heap", LP_EA, 30, 38, 3, "core"),
        ("lp_umbrella_heap", LP_EA, 44, 38, 3, "core"),
        ("lp_guitar_case", LP_EA, 36, 38, 2, "core"),
        ("lp_city_bus", LP_EA, 28, 12, 8, "core"),
        ("lp_bus_shelter", LP_EA, 38, 10, 4, "core"),
        ("lp_taxi", LP_EA, 47, 11, 4, "core"),
        ("lp_bicycle_heap", LP_EA, 55, 10, 3, "core"),
        ("lp_motor_scooter", LP_EA, 61, 11, 2, "core"),
        ("lp_bicycle", LP_EA, 34, 18, 2, "core"),
        ("lp_shopping_trolley", LP_EA, 42, 19, 2, "core"),
        ("lp_pram", LP_EA, 66, 18, 2, "core"),
        ("lp_exercise_bike", LP_EA, 72, 10, 2, "core"),
        ("stv_rowboat", STV, 70, 19, 3, "core"),
        ("vot_broken_cart", DP, 52, 19, 3, "core"),
        # likenesses: every statue nobody would claim, all of them facing the aisle
        ("kh_kneeling_statue", LP_BL, 30, 50, 5, "core"), ("fe_statue_head", LP_FE, 44, 58, 3, "core"),
        ("ash_elune_statue", LP_ASH, 52, 50, 5, "core"), ("az_noble_statue", LP_AZ, 66, 50, 4, "core"),
        ("ab_knight_statue", LP_SK, 74, 58, 4, "core"), ("ash_elf_statue_head", LP_ASH, 84, 58, 3, "core"),
        # the two far ends: the clerk's forwarding pile, and the bay nobody came back to
        ("cs_salvage_pile", LP_NV, 100, 9, 4, "core"), ("lp_suitcase_wall", LP_EA, 88, 9, 4, "core"),
        ("lp_piano", LP_EA, 94, 47, 4, "core"), ("lp_coat_rail", LP_EA, 104, 48, 3, "core"),
        ("lp_coat_rail", LP_EA, 107, 56, 3, "core"), ("lp_rocking_horse", LP_EA, 96, 59, 2, "core"),
    ],
)

# ============================================================================ SILITHUS (22 Dec 2026)
# THE OLD SKY. When the piece of the Sahara landed, a little of the night over it came down as well, and it's caught here in
# a hollow where nobody's thought to look up. A new topology, THE THREE CRESCENTS: three long curved dunes, one behind the
# other with their backs to the wind, so you walk along the inside of one, round its tip and back along the next. The lake
# in the last of them holds the stars. Wide lanes all the way: the crescents never close.
OS_SI, OS_SF, OS_SN = "assets/tiles/silithus/props/", "assets/tiles/shimmering_flats/props/", "assets/tiles/southern_needles/props/"
OS_SK = "assets/tiles/sky/props/"
SPECS["The Old Sky"] = dict(
    slug="old_sky", scatter_clear=True, W=124, H=104, region="The Drowned Dunes", seed=1161,
    desc="A hollow in the dunes where it's always the middle of the night. The sky over it isn't the one you walked in "
         "under, and somebody has laid out a blanket so that you can look at it properly.",
    mode="canyon", shore_w=2.2, lakes=[(62, 24, 19, 9, 6)], rivers=[], flats=[],
    open=[(62, 92, 13, 8, 0), (18, 74, 9, 8, 0), (106, 72, 10, 9, 0), (18, 34, 10, 10, 0), (106, 34, 10, 10, 0),
          (62, 25, 31, 17, 6)],
    outline=[],
    passes=[([(62, 102), (62, 90)], 8),
            ([(62, 90), (38, 86), (18, 74)], 11), ([(62, 90), (88, 86), (106, 72)], 11),       # the first crescent
            ([(18, 74), (40, 64), (62, 61), (84, 63), (106, 72)], 12),                         # the second
            ([(18, 74), (14, 54), (18, 34)], 9), ([(106, 72), (111, 54), (106, 34)], 9),
            ([(18, 34), (40, 44), (62, 46), (84, 44), (106, 34)], 11)],                        # the third, and the lake behind
    rocks=[],
    roads=[],
    portal=(62, 101),
    giver=("hz_oldsky_storyteller", (52, 91)),
    subzones=[("The Old Sky", 0, 0, 124, 104), ("The Blanket", 46, 82, 34, 18), ("The First Crescent", 6, 62, 112, 20),
              ("The Second Crescent", 28, 52, 70, 16), ("The Counting Place", 94, 22, 26, 26), ("The Quiet Tip", 6, 22, 26, 26),
              ("The Lake of Stars", 28, 6, 68, 34)],
    materials={"land": ("shimmering_flats/materials/tan_dune_ripple", "shimmering_flats/materials/tan_sand_gold"),
               "sand": ("shimmering_flats/materials/tan_sand_gold", None),
               "water_s": ("stonetalon/materials/st_crater_shallow", None),
               "water_d": ("stonetalon/materials/st_crater_deep", None),
               "rock": ("shimmering_flats/materials/tan_sandstone_floor", None)},
    regions={},
    night=True, tint=(0.84, 0.86, 0.93), dark=0.12,
    scatter=[("tan_dune_grass", OS_SF, 2, False, 14, "edge", 1162, 7), ("si_hive_crystal", OS_SI, 2, "core", 4, "edge", 1163, 14),
             ("sn_dead_shrub", OS_SN, 3, "core", 7, "edge", 1164, 9), ("sn_stone_pile", OS_SN, 2, "core", 7, "edge", 1165, 9)],
    props=[
        # the Blanket: a fire kept low, so as not to spoil it
        ("si_rug_cushions", OS_SI, 55, 90, 3, False), ("si_tea_fire", OS_SI, 48, 93, 2, "core"),
        ("si_tent_small", OS_SI, 72, 88, 5, "core"), ("si_camel_resting", OS_SI, 74, 95, 4, "core"),
        # palms along the lake, on their own reflections
        ("si_date_palm", OS_SI, 36, 24, 8, "core"), ("si_date_palm", OS_SI, 40, 16, 8, "core"), ("si_date_palm", OS_SI, 86, 18, 8, "core"),
        ("si_date_palm", OS_SI, 89, 27, 8, "core"), ("si_date_palm", OS_SI, 48, 38, 7, "core"), ("si_date_palm", OS_SI, 78, 37, 7, "core"),
        ("si_acacia", OS_SI, 14, 28, 7, "core"), ("si_acacia", OS_SI, 40, 65, 6, "core"), ("si_acacia", OS_SI, 86, 64, 6, "core"),
        # the Counting Place: where one of the hive has been keeping a tally
        ("si_word_wall", OS_SI, 101, 29, 7, "core"), ("si_word_wall", OS_SI, 110, 28, 7, "core"), ("sn_cairn", OS_SN, 100, 40, 3, "core"),
        ("tan_skeleton", OS_SF, 24, 78, 3, "core"), ("sn_rib_bones", OS_SN, 100, 76, 4, "core"),
    ],
)

# ============================================================================ THE LONG SHADOW AND THE WANDERING WOOD (25 Dec 2026)
# THE FAR BANK. What came of the calf. A new topology, THE FOOTPRINTS: a big man went across here with one boot on, in a
# hurry, and every step he took is a hollow as big as a yard. It goes sole, sock, sole, sock, down to a river, and there's
# only the one more on the other side.
FB_SN, FB_DS, FB_FE = "assets/tiles/southern_needles/props/", "assets/tiles/desolace/props/", "assets/tiles/feralas/props/"


def _boot(x, y):
    return [(x, y - 5, 9, 12, 0), (x, y + 12, 7.5, 6, 0)]


def _bare(x, y):
    return [(x, y, 8.5, 9.5, 0), (x, y + 13, 6.5, 6, 0)] + [(x - 11 + i * 5.2, y - 14 + abs(i - 1.2) * 1.7, 2.7, 3.2, 0) for i in range(5)]


SPECS["The Far Bank"] = dict(
    slug="far_bank", scatter_clear=True, W=112, H=150, region="The Old Herd", seed=1161,
    desc="There's a hollow in the ground, and there's a smaller one behind it, and you're standing in the heel. There's another one, a long way on, "
         "and it's got toes. Somebody very big came through here at a run, and he only had the one boot on. You can hear water.",
    mode="canyon", shore_w=1.6, lakes=[], rivers=[([(2, 34), (30, 31), (56, 34), (84, 31), (110, 34)], 13)], flats=[(56, 33, 7, 10)],
    open=[*_boot(74, 126), *_bare(38, 108), *_boot(76, 86), *_bare(38, 66), (56, 46, 46, 7, 0), (56, 32, 50, 9, 0), (56, 15, 30, 11, 0), (92, 16, 9, 7, 0)],
    outline=[],
    passes=[([(74, 148), (74, 134)], 9), ([(74, 120), (54, 116), (40, 112)], 6), ([(38, 98), (56, 94), (74, 92)], 6), ([(76, 80), (56, 74), (40, 70)], 6), ([(38, 58), (44, 48)], 8), ([(56, 48), (56, 18)], 9), ([(78, 18), (92, 16)], 6)],
    rocks=[], roads=[],
    portal=(74, 147),
    giver=("hz_farbank_vet", (66, 122)),
    subzones=[("The Far Bank", 0, 0, 112, 150), ("The First Step", 62, 108, 26, 40), ("The One With No Boot", 26, 90, 26, 34), ("The Longest Step", 64, 70, 26, 32), ("The Last Step on This Side", 26, 50, 26, 34), ("The River He Went Into", 8, 28, 96, 28), ("Where He Got It Out", 26, 4, 80, 24)],
    materials={"land": ("southern_needles/materials/sn_grass_dirt_mix", "southern_needles/materials/sn_dust_pebbles"), "mud": ("southern_needles/materials/sn_wet_sand", None), "green": ("southern_needles/materials/sn_spring_grass", None),
               "sand": ("southern_needles/materials/sn_wash_gravel", None), "water_s": ("southern_needles/materials/sn_pool_shallow", None), "water_d": ("southern_needles/materials/sn_pool_deep", None), "rock": ("southern_needles/materials/sn_layered_stone", None)},
    regions={"mud": [(74, 122, 6, 7), (38, 108, 5, 7), (76, 82, 6, 7), (38, 66, 5, 7)], "green": [(56, 18, 24, 10), (56, 46, 40, 4)]},
    tint=(1.04, 1.0, 0.94), dark=0.1,
    scatter=[("sn_grass_tuft", FB_SN, 2, "core", 14, "edge", 1162, 5), ("fe_reeds", FB_FE, 3, "core", 9, "edge", 1163, 7), ("sn_boulder_red", FB_SN, 3, "core", 7, "edge", 1164, 9), ("sn_desert_sage", FB_SN, 3, "core", 8, "edge", 1165, 7)],
    props=[("ds_unclaimed_tent", FB_DS, 81, 117, 5, "core"), ("sn_cook_fire", FB_SN, 70, 118, 3, "core"), ("sn_water_trough", FB_SN, 80, 128, 3, "core"), ("ds_kodo_ribcage", FB_DS, 16, 48, 5, "core"), ("sn_toppled_column", FB_SN, 94, 50, 4, "core"),
           ("ds_horn_ring", FB_DS, 56, 11, 5, "core"), ("sn_cairn", FB_SN, 40, 14, 4, "core"), ("sn_cairn", FB_SN, 72, 14, 4, "core"), ("ds_spirit_cairn", FB_DS, 92, 13, 4, "core")],
)
# APRIL. Where the daffodils went. A new topology, THE DAFFODIL: a stalk, two leaves, six petals and a trumpet in the middle.
AP_AS = "assets/tiles/aspen/props/"


def _petals(cx, cy):
    import math
    return [(round(cx + 24 * math.cos(math.radians(a)), 1), round(cy + 22 * math.sin(math.radians(a)), 1), 11.5, 9.5, 0) for a in range(30, 390, 60)]


SPECS["April"] = dict(
    slug="april", scatter_clear=True, W=120, H=140, region="The Winter Ground", seed=1171,
    desc="It's warm. There's grass, and it's wet, and there's a bee. It's the spring that nobody in the wood's ever been home for. There are daffodils up to your knees, "
         "as far as you can see, and they've all got their backs to you, and then one of them turns round.",
    mode="canyon", shore_w=1.0, lakes=[], rivers=[], flats=[],
    open=[(60, 44, 14, 13, 0), *_petals(60, 44), (30, 104, 12, 6, 0.5), (92, 112, 12, 6, -0.5)],
    outline=[],
    passes=[([(60, 138), (62, 112), (60, 84), (60, 60)], 9), ([(61, 116), (44, 112), (24, 98), (16, 88)], 7), ([(61, 124), (78, 118), (98, 106), (106, 96)], 7)],
    rocks=[], roads=[],
    portal=(60, 137),
    giver=("hz_april_wilf", (66, 128)),
    subzones=[("April", 0, 0, 120, 140), ("The Stalk of It", 50, 72, 22, 66), ("The Long Leaf", 10, 82, 36, 30), ("The Short Leaf", 80, 90, 34, 30), ("The Six Petals", 22, 8, 78, 74), ("The Trumpet", 46, 31, 28, 27)],
    materials={"land": ("moonglade/ground/mg_grass_long", "feralas/ground/fe_dream_grass"), "gold": ("desolace/ground/ds_bloom_gold", None), "petal": ("feralas/ground/fe_dream_flowers", None), "sand": ("moonglade/ground/mg_wildflowers", None),
               "water_s": ("feralas/ground/fe_river_shallow", None), "water_d": ("feralas/ground/fe_river_deep", None), "rock": ("moonglade/ground/mg_mountain_rock", None)},
    regions={"petal": [(x, y, 9, 7) for (x, y, _a, _b, _c) in _petals(60, 44)], "gold": [(60, 44, 13, 12)]},
    tint=(1.04, 1.03, 0.92), dark=0.04,
    scatter=[("ds_desert_gold", FB_DS, 2, "core", 26, "edge", 1172, 4), ("asp_wildflowers", AP_AS, 2, "core", 14, "edge", 1173, 6), ("fe_flower_shrub", FB_FE, 3, "core", 8, "edge", 1174, 8), ("asp_aspen_young", AP_AS, 5, "core", 7, "edge", 1175, 9)],
    props=[("ds_desert_gold", FB_DS, 52, 40, 3, "core"), ("ds_desert_gold", FB_DS, 68, 40, 3, "core"), ("ds_desert_gold", FB_DS, 60, 52, 3, "core"), ("fe_garden_bed", FB_FE, 55, 126, 3, "core"), ("fe_garden_bed", FB_FE, 56, 120, 3, "core"), ("fe_woodpile", FB_FE, 66, 122, 3, "core")],
)

#: each map's portal tile (its way out, and where its secret door leads)
# ============================================================================ DARKSHORE, DUSTWALLOW, THE HEADWATERS AND THE STANDING SEA (25 Dec 2026)
# Four skull zones, and two frontiers behind two of them. No two the same topology as anything already hidden.
H2_CP, H2_SEA, H2_SHIP, H2_BLD = "assets/tiles/echo_isles/props/", "assets/tiles/sea/props/", "assets/tiles/ship_props/", "assets/buildings/"
H2_PS, H2_HF, H2_TB, H2_DP = "assets/tiles/plaguelands_secrets/props/", "assets/tiles/haunted_forest/props/", "assets/tiles/burning_steppes/props/", "assets/tiles/dungeon_props/"
H2_FE, H2_MG, H2_SN, H2_EK, H2_AS = "assets/tiles/feralas/props/", "assets/tiles/moonglade/props/", "assets/tiles/southern_needles/props/", "assets/tiles/eastern_kingdoms/props/", "assets/tiles/aspen/props/"
H2_ASX, H2_CV, H2_CS, H2_CL = "assets/tiles/ashenvale/props/", "assets/tiles/caverns/props/", "assets/tiles/caelora/props/", "assets/tiles/cold_lands/ground/"


def _bars(cx, cy, r, n=6, turn=38, start=100):
    import math
    return [(round(cx + r * math.cos(math.radians(a)), 1), round(cy + r * .86 * math.sin(math.radians(a)), 1), 15.5, 5.6, a + turn) for a in (start + i * 360 / n for i in range(n))]


# NOON. Where the noons went. THE PINWHEEL: six long bars of white sand, swept round one shoal in the middle, and warm shallows between them that you can wade.
SPECS["Noon"] = dict(
    slug="noon", W=124, H=118, region="Darkshore South", seed=1181,
    desc="It's hot. You come out of the fog with your collar up, and it's the middle of the day, and the sea's the color that you'd paint it. There are long white bars of sand going off all round. The sun's straight overhead, and you can't find your shadow.",
    mode="islands", shore_w=2.6,
    land=[(62, 58, 11, 9, 0), *_bars(62, 58, 34), (60, 108, 9, 6, 0)],
    flats=[(62, 58, 27, 23), (56, 98, 8, 9), (26, 70, 8, 10), (28, 34, 9, 8), (62, 22, 10, 8), (98, 40, 8, 10), (96, 78, 9, 8), (42, 88, 8, 7), (20, 60, 15, 13), (104, 60, 14, 12)],
    rocks=[(17, 57, 11, 9), (108, 58, 10, 8)], roads=[],
    portal=(60, 111),
    giver=("hz_noon_stennis", (56, 103)),
    subzones=[("Noon", 0, 0, 124, 118), ("The Way Out of the Fog", 46, 94, 30, 24), ("The Warm Shallows", 42, 40, 42, 36), ("The Driftwood", 6, 58, 34, 34), ("The Hammock", 8, 14, 40, 34), ("The Last Bar", 70, 12, 46, 40)],
    materials={"land": ("stranglethorn/materials/stv_beach", None), "palm": ("sea/ground/pw_beach_grass", None), "water_s": ("stranglethorn/materials/stv_sea_s", None), "water_d": ("stranglethorn/materials/stv_sea_d", None), "rock": ("feralas/ground/fe_granite", "feralas/ground/fe_tide_rock")},
    regions={"palm": [(62, 58, 6, 5), (34, 36, 5, 3), (96, 34, 5, 3), (30, 78, 5, 3)]},
    tint=(1.08, 1.05, 0.96), dark=0.0,
    scatter=[("pw_palm", H2_SEA, 5, "core", 16, "land", 1182, 9), ("stv_shells", STV, 2, False, 14, "land", 1183, 7), ("sea_sea_stars", H2_SEA, 2, False, 10, "land", 1184, 8), ("stv_bleached_log", STV, 3, "core", 8, "land", 1185, 10)],
    props=[("wt_hammock", "assets/tiles/worldtree/props/", 32, 32, 5, "core"), ("pw_palm_cluster", H2_SEA, 26, 30, 7, "core"), ("dh_rowboat", "assets/tiles/dawnhaven/props/", 40, 36, 4, "core"), ("stv_driftwood", STV, 28, 74, 4, "core"), ("stv_bleached_log", STV, 34, 80, 4, "core"), ("shipwreck_fragment", H2_CP, 22, 70, 5, "core"),
           ("tide_pool", H2_CP, 62, 56, 4, "core"), ("pw_drying_net", H2_SEA, 50, 107, 3, "core"), ("stv_cookfire_orc", STV, 64, 104, 2, "core"), ("pw_palm_cluster", H2_SEA, 98, 32, 7, "core")],
)
# THE TICKLE. Clarabel's cove. THE STRAIT: two long ragged shores with a mile of cold water between them, and the ice jammed in it, so that you go across from pan to pan.
SPECS["The Tickle"] = dict(
    slug="tickle", W=112, H=136, region="Darkshore North", seed=1191,
    desc="There's a cove, and there's a wharf on sticks, and there's a row of houses painted red and yellow and green with nobody in them. It smells of salt and woodsmoke. Out in the narrows the ice goes by with a noise like furniture being moved.",
    mode="islands", shore_w=1.2,
    land=[(54, 104, 9, 5, 8), (58, 88, 8, 5, -12), (50, 72, 10, 6, 5), (60, 56, 9, 6, -8), (52, 40, 9, 5, 12), (60, 24, 11, 7, 0), (44, 56, 4, 3, 0), (66, 74, 4, 3, 0), (44, 90, 4, 3, 0)],
    land_poly=[[(2, 134), (2, 70), (6, 40), (2, 8), (18, 4), (30, 12), (26, 30), (36, 44), (28, 58), (36, 74), (30, 92), (38, 106), (32, 120), (40, 134)],
               [(110, 4), (110, 134), (76, 134), (80, 118), (72, 104), (82, 90), (76, 74), (84, 60), (74, 46), (82, 30), (76, 14), (86, 4)]],
    flats=[(42, 104, 7, 3), (56, 96, 4, 5), (54, 80, 4, 5), (55, 64, 4, 5), (56, 48, 4, 5), (56, 32, 4, 5), (70, 106, 9, 3), (40, 74, 7, 3), (70, 58, 7, 3), (40, 42, 6, 3), (72, 26, 7, 4)],
    rocks=[(10, 22, 5, 4), (100, 20, 6, 5), (102, 70, 5, 7), (8, 60, 4, 6)], roads=[([(20, 134), (20, 112), (30, 104)], 2.6)],
    portal=(20, 131),
    giver=("hz_tickle_clarabel", (26, 116)),
    subzones=[("The Tickle", 0, 0, 112, 136), ("Resettled", 2, 96, 40, 40), ("The Pack", 42, 16, 32, 94), ("The Bird Cliffs", 2, 4, 36, 50), ("The Landwash", 2, 56, 36, 38), ("The High Barrens", 76, 4, 34, 128)],
    materials={"land": ("hillsbrad/materials/hb_rocky", "aspen/materials/asp_turf_grazed"), "moss": ("feralas/ground/fe_sorrel_moss", "feralas/ground/fe_highland_meadow"), "ice": ("cold_lands/ground/cl_snow_wind", "cold_lands/ground/cl_snow_trampled"),
               "water_s": ("cold_lands/ground/cl_river_ice", None), "water_d": ("hillsbrad/materials/hb_sea_deep", None), "rock": ("cold_lands/ground/cl_stone_frost", None)},
    regions={"ice": [(54, 104, 12, 8), (58, 88, 11, 8), (52, 72, 13, 9), (58, 56, 16, 9), (52, 40, 12, 8), (60, 24, 14, 10), (44, 90, 7, 6), (66, 74, 6, 6)], "moss": [(96, 40, 16, 30), (98, 100, 14, 30), (16, 118, 18, 16), (14, 80, 14, 16)]},
    tint=(0.95, 0.99, 1.05), dark=0.05,
    scatter=[("ps_snow_boulder", H2_PS, 3, "core", 9, (42, 16, 74, 110), 1192, 8), ("asp_boulder_lichen", H2_AS, 3, "core", 12, (76, 4, 110, 132), 1193, 9), ("asp_pine_young", H2_AS, 4, "core", 10, (2, 60, 36, 132), 1194, 9), ("stv_driftwood", STV, 3, False, 6, "edge", 1195, 10)],
    props=[("cs_patched_cottage", H2_BLD, 14, 104, 7, "core"), ("cs_cottage_flowerbox", H2_BLD, 28, 127, 7, "core"), ("ek_cottage_small", H2_BLD, 10, 122, 6, "core"), ("ek_fishery_shed", H2_BLD, 33, 109, 6, "core"), ("stv_fish_rack", STV, 24, 108, 3, "core"), ("stv_lobster_pots", STV, 34, 116, 3, "core"),
           ("ps_glacier_seracs", H2_PS, 60, 20, 8, "core"), ("ps_ice_hole", H2_PS, 52, 72, 4, "core"), ("sn_cairn", H2_SN, 92, 60, 4, "core"), ("sn_cairn", H2_SN, 94, 104, 4, "core"), ("stv_sea_stack", STV, 20, 26, 5, "core"), ("stv_sea_stack", STV, 28, 38, 4, "core"), ("stv_rowboat", STV, 30, 98, 4, "core")],
)
# THE SHADY REST. An inn on a marsh road, on the one night. THE FORK: three causeways through black water, and they all come to the same yard.
SPECS["The Shady Rest"] = dict(
    slug="shady_rest", W=126, H=112, region="The Drowned Road", seed=1201,
    desc="It's dark, and there's an orange light through the trees. There's a sign on a post, and it says that there are rooms. You can hear people talking in the yard, quite quietly, the way that they do when there's nothing left to carry out.",
    mode="islands", shore_w=1.6,
    land=[(62, 52, 24, 17, 0), (20, 20, 11, 8, 10), (106, 22, 11, 8, -10), (62, 100, 12, 8, 0)],
    land_poly=[[(57, 98), (54, 84), (58, 66), (67, 66), (64, 84), (68, 98)], [(20, 26), (26, 16), (42, 30), (54, 40), (46, 48), (34, 38)], [(104, 28), (98, 18), (84, 30), (70, 40), (78, 48), (92, 40)]],
    flats=[(34, 66, 9, 6), (92, 66, 9, 6), (62, 26, 10, 6)],
    rocks=[], roads=[([(62, 104), (59, 84), (62, 60)], 3.4), ([(22, 20), (38, 34), (54, 46)], 2.8), ([(104, 22), (88, 35), (70, 46)], 2.8)],
    portal=(62, 105),
    giver=("hz_shady_agnetha", (56, 98)),
    subzones=[("The Shady Rest", 0, 0, 126, 112), ("The Road In", 50, 72, 24, 38), ("The Yard", 44, 44, 38, 28), ("The Stable Side", 36, 34, 52, 12), ("The Back Path", 82, 10, 40, 38), ("The Boathouse", 6, 8, 36, 30)],
    materials={"land": ("tirisfal/materials/tf_marsh_moss", "feralas/ground/fe_marsh_grass"), "yard": ("hillsbrad/materials/hb_cobble", "tirisfal/materials/tf_burned_village"), "ash": ("tirisfal/materials/tf_ash_ground", None), "water_s": ("stranglethorn/materials/stv_swamp", None), "water_d": ("tirisfal/materials/tf_pond_deep", None),
               "rock": ("silverpine/materials/sp_cliff_a", None), "road": ("tirisfal/materials/tf_old_cobble", None)},
    regions={"yard": [(62, 58, 17, 9)], "ash": [(62, 42, 13, 7)]},
    tint=(0.96, 0.86, 0.8), dark=0.2,
    scatter=[("ek_willow", H2_EK, 8, "core", 14, "land", 1202, 10), ("ps_reed_clump", H2_PS, 3, False, 16, "land", 1203, 7), ("fe_dead_snag", H2_FE, 6, "core", 8, "land", 1204, 12)],
    props=[("bd_burnt_house", H2_BLD, 62, 40, 13, "core"), ("dw_ember_ash", "assets/tiles/deadwind/props/", 54, 46, 4, False), ("dw_ember_ash", "assets/tiles/deadwind/props/", 71, 47, 4, False), ("tb_cart_charred", H2_TB, 48, 52, 5, "core"), ("bd_cart_shed", H2_BLD, 80, 48, 6, "core"), ("ps_bog_lantern_post", H2_PS, 55, 80, 4, "core"), ("ps_bog_lantern_post", H2_PS, 68, 90, 4, "core"),
           ("fm_boathouse", H2_BLD, 16, 15, 8, "core"), ("fm_small_boat", H2_BLD, 28, 24, 4, "core"), ("ps_bog_lantern_post", H2_PS, 100, 24, 4, "core"), ("fe_sinking_tree", H2_FE, 110, 16, 7, "core"), ("stv_barrel_stack", STV, 74, 62, 3, "core"), ("sn_water_trough", H2_SN, 50, 62, 3, "core")],
)
# THE OLD BED. Where the river was. THE MEANDER: one long dry channel swinging from side to side down the map, with cut banks standing over it, and what's left of the water in the bends.
_OB_LINE = [(20, 138), (22, 124), (44, 114), (70, 116), (84, 104), (72, 90), (44, 86), (24, 74), (32, 58), (60, 54), (84, 46), (86, 30), (64, 20), (40, 18), (28, 10)]
SPECS["The Old Bed"] = dict(
    slug="old_bed", W=108, H=140, region="The Headwaters", seed=1211,
    desc="It's a river with no river in it. The banks are higher than your head, with the roots hanging out of them, and there are smooth round stones all the way down the middle. There's a bridge. There's a man on it, and he's looking over the side.",
    mode="canyon", shore_w=1.2,
    lakes=[(84, 108, 5, 4, 0), (22, 70, 5, 4, 0), (88, 38, 7, 6, 20), (36, 114, 3, 2, 0)], rivers=[], flats=[(78, 42, 3, 3)],
    open=[(84, 40, 15, 13, 0), (84, 104, 11, 10, 0), (24, 70, 11, 11, 0), (30, 14, 14, 9, 0), (54, 100, 8, 6, 0)], outline=[],
    passes=[(_OB_LINE, 15), ([(54, 114), (54, 100), (56, 88)], 7)],
    rocks=[], roads=[],
    portal=(20, 137),
    giver=("hz_oldbed_barnaby", (29, 121)),
    subzones=[("The Old Bed", 0, 0, 108, 140), ("The Stepping Stones", 10, 112, 40, 28), ("Under the Bridge", 52, 106, 24, 20), ("The Oxbow Pools", 70, 92, 30, 24), ("The Mill Race", 10, 54, 40, 36), ("The Deep Bend", 68, 24, 36, 30)],
    materials={"land": ("feralas/ground/fe_river_gravel", "aspen/materials/asp_creek_gravel"), "silt": ("feralas/ground/fe_river_mud", None), "bank": ("backwater/wet_even" if False else "feralas/ground/fe_moss_stones", None), "water_s": ("feralas/ground/fe_river_shallow", None), "water_d": ("feralas/ground/fe_river_deep", None),
               "rock": ("hillsbrad/materials/hb_forest", "hillsbrad/materials/hb_forest2")},
    regions={"silt": [(84, 104, 9, 8), (24, 70, 8, 8), (84, 40, 12, 10), (56, 54, 10, 4)], "bank": [(30, 14, 11, 7), (54, 100, 7, 5)]},
    tint=(1.0, 0.99, 0.94), dark=0.05,
    scatter=[("asp_boulder_lichen", H2_AS, 3, "core", 16, "edge", 1212, 7), ("ek_willow", H2_EK, 8, "core", 8, "edge", 1213, 14), ("fe_reeds", H2_FE, 3, "core", 8, "edge", 1214, 9), ("stv_bleached_log", STV, 3, "core", 6, "land", 1215, 14)],
    props=[("ash_footbridge", H2_ASX, 62, 117, 9, False), ("ek_millstone_shelter", H2_BLD, 34, 60, 6, "core"), ("ek_watermill", H2_BLD, 26, 60, 9, "core"), ("stv_rowboat", STV, 74, 98, 4, "core"), ("stv_fish_bones", STV, 48, 88, 3, False), ("stv_fish_bones", STV, 66, 54, 3, False), ("sn_cairn", H2_SN, 32, 12, 4, "core"), ("stv_wreck_bow", STV, 60, 22, 5, "core")],
)
# LOW WATER. The bottom of the sea, where the wave got its water from. THE SPILLWAY: a broad bare shelf that narrows, ledge under ledge, to one deep trench, with a street of houses across it.
SPECS["Low Water"] = dict(
    slug="low_water", W=132, H=128, region="The Standing Sea", seed=1221,
    desc="Your feet ought to be wet. There are ripples in the sand, and there's weed lying down all one way, as though somebody's combed it. You can see for a mile. There's a church down there, and there's a row of houses, and there isn't a drop of water in any of it.",
    mode="canyon", shore_w=1.0,
    lakes=[(30, 88, 4, 3, 0), (104, 82, 5, 3, 0), (52, 104, 3, 2, 0), (86, 60, 3, 2, 0)], rivers=[], flats=[], open=[],
    outline=[[(8, 122), (6, 98), (14, 80), (24, 70), (28, 52), (42, 42), (48, 24), (56, 8), (76, 8), (84, 24), (92, 40), (106, 52), (110, 70), (122, 82), (126, 100), (124, 122), (96, 125), (64, 122), (34, 125)]],
    passes=[([(66, 126), (66, 116)], 9)],
    rocks=[], rock_lines=[([(8, 92), (28, 88), (48, 92)], 2.6), ([(62, 94), (86, 90), (104, 95)], 2.6), ([(30, 66), (46, 62), (56, 64)], 2.4), ([(72, 63), (88, 61), (98, 64)], 2.4), ([(46, 38), (58, 35)], 2.2), ([(72, 36), (86, 38)], 2.2)],
    roads=[([(66, 122), (56, 100), (55, 82), (64, 66), (65, 42), (66, 16)], 3.0), ([(28, 78), (55, 76), (100, 78)], 3.2)],
    portal=(66, 123),
    giver=("hz_lowwater_mairead", (58, 113)),
    subzones=[("Low Water", 0, 0, 132, 128), ("The Shelf", 6, 94, 120, 32), ("Church Street", 22, 70, 84, 20), ("The Weed Beds", 104, 70, 24, 24), ("The Salt Pans", 26, 40, 80, 24), ("The Trench", 46, 6, 40, 32)],
    materials={"land": ("echo_isles/materials/echo_wetsand", None), "weed": ("feralas/ground/fe_tide_rock", "feralas/ground/fe_mist_moss"), "salt": ("shimmering_flats/materials/sf_salt_polygon", None), "coral": ("feralas/ground/fe_shingle", None), "deep": ("feralas/ground/fe_shingle", None),
               "water_s": ("feralas/ground/fe_sea_shallow", None), "water_d": ("feralas/ground/fe_sea_mid", None), "rock": ("feralas/ground/fe_tide_rock", None), "road": ("tirisfal/materials/tf_old_cobble", None)},
    regions={"weed": [(114, 84, 11, 9), (18, 98, 9, 9)], "salt": [(66, 52, 26, 8)], "coral": [(90, 108, 14, 6), (40, 112, 10, 5)], "deep": [(66, 20, 16, 12)]},
    tint=(0.96, 1.0, 1.04), dark=0.05,
    scatter=[("sea_barnacle_rock", H2_SEA, 3, "core", 12, "edge", 1222, 9), ("sea_kelp_clump", H2_SEA, 3, "core", 12, (6, 70, 128, 124), 1223, 9), ("stv_shells", STV, 2, False, 14, "land", 1224, 9), ("sea_table_coral", H2_SEA, 4, "core", 7, "edge", 1225, 12)],
    props=[("ek_village_chapel", H2_BLD, 75, 90, 10, "core"), ("bd_seized_chapel" if False else "ek_cottage_medium", H2_BLD, 40, 73, 7, "core"), ("ek_cottage_small", H2_BLD, 30, 74, 6, "core"), ("ek_cottage_medium", H2_BLD, 88, 74, 7, "core"), ("ek_cottage_small", H2_BLD, 98, 75, 6, "core"), ("ek_cottage_small", H2_BLD, 78, 74, 6, "core"), ("stv_wreck_hull", STV, 104, 106, 8, "core"), ("stv_anchor", STV, 82, 104, 3, "core"), ("sea_glow_clam", H2_SEA, 56, 18, 4, "core"), ("sea_glow_clam", H2_SEA, 78, 18, 4, "core"), ("whale" if False else "stv_brain_coral", STV, 30, 106, 4, "core")],
)
# THE BATAD TERRACES. The rice terraces of the Cordillera, the whole mountainside. THE AMPHITHEATER: step above step round the inside of a great bowl, with a stair through every wall and never in the same place twice, and the village at the bottom.
def _terrace(cx, cy, r, gates, w=1.9, lo=190, hi=350, k=1.18):
    import math
    out, cur = [], []
    for a in range(lo, hi + 1, 4):
        if any(abs(a - g) * r * math.pi / 180 < 5.4 for g in gates):
            if len(cur) > 1:
                out.append((cur, w))
            cur = []
            continue
        cur.append((round(cx + r * k * math.cos(math.radians(a)), 1), round(cy + r * math.sin(math.radians(a)), 1)))
    if len(cur) > 1:
        out.append((cur, w))
    return out


SPECS["The Batad Terraces"] = dict(
    slug="batad_terraces", W=136, H=112, region="Under the Wave", seed=1231,
    desc="It's green, all the way up. There's a wall as high as your chest, and a field on top of it with the sky in it, and then there's another wall. It goes on up into the cloud. Somebody built it, by hand, and somebody's up there now with a hat on, putting back a stone.",
    mode="canyon", shore_w=1.2,
    lakes=[], rivers=[], flats=[], open=[],
    outline=[[(56, 110), (54, 100), (22, 102), (8, 90), (6, 64), (12, 40), (28, 20), (50, 8), (70, 5), (92, 9), (112, 22), (126, 42), (130, 66), (126, 92), (112, 102), (82, 100), (80, 110)]],
    passes=[([(68, 111), (68, 102)], 9)],
    rocks=[], rock_lines=[*_terrace(68, 94, 26, (225, 305)), *_terrace(68, 94, 40, (205, 262, 330)), *_terrace(68, 94, 54, (232, 292, 345)), *_terrace(68, 94, 68, (212, 268, 318)), *_terrace(68, 94, 80, (240, 300), lo=222, hi=318)],
    roads=[],
    portal=(68, 109),
    giver=("hz_batad_lola", (60, 95)),
    subzones=[("The Batad Terraces", 0, 0, 136, 112), ("The Village", 42, 74, 52, 36), ("The Low Paddies", 6, 60, 36, 42), ("The Broken Wall", 96, 58, 36, 42), ("The Middle Steps", 24, 36, 88, 24), ("The Cloud Forest", 28, 4, 82, 24)],
    materials={"land": ("feralas/ground/fe_lush_grass", "feralas/ground/fe_marsh_grass"), "paddy": ("southern_needles/materials/sn_spring_grass", None), "young": ("feralas/ground/fe_marsh_grass", None), "mud": ("feralas/ground/fe_river_mud", None), "village": ("feralas/ground/fe_camp_earth", None), "cloud": ("feralas/ground/fe_mist_moss", None),
               "water_s": ("feralas/ground/fe_river_shallow", None), "water_d": ("feralas/ground/fe_river_deep", None), "rock": ("feralas/ground/fe_moss_stones", "hillsbrad/materials/hb_moss_rock")},
    regions={"village": [(68, 90, 20, 9)], "mud": [(118, 74, 10, 16)], "paddy": [(20, 80, 13, 11), (30, 62, 11, 8), (44, 48, 13, 7), (68, 47, 15, 5), (92, 48, 13, 7), (106, 62, 10, 8), (36, 36, 13, 5), (62, 32, 14, 5), (92, 32, 14, 5), (14, 58, 7, 9), (100, 88, 8, 8), (50, 66, 10, 5), (84, 66, 10, 5), (120, 50, 7, 9), (52, 20, 13, 4), (86, 20, 13, 4)], "young": [(60, 61, 14, 4), (30, 40, 8, 5), (106, 40, 8, 5), (36, 88, 7, 5), (68, 22, 16, 4)], "cloud": [(68, 11, 34, 5)]},
    tint=(1.0, 1.04, 0.95), dark=0.03,
    scatter=[("stv_tree_fern", STV, 4, "core", 12, (24, 4, 112, 26), 1232, 7), ("stv_bamboo", STV, 5, "core", 10, "edge", 1233, 11), ("fe_reeds", H2_FE, 3, False, 12, "land", 1234, 9)],
    props=[("ev_home_stilts", H2_BLD, 50, 86, 7, "core"), ("ev_home_stilts", H2_BLD, 86, 86, 7, "core"), ("gs_hut_round", H2_BLD, 44, 97, 6, "core"), ("gs_hut_round", H2_BLD, 92, 97, 6, "core"), ("stv_troll_hut", STV, 68, 82, 6, "core"), ("stv_cookfire_orc", STV, 70, 92, 2, "core"), ("sn_stone_pile", H2_SN, 112, 70, 3, "core"), ("sn_stone_pile", H2_SN, 120, 80, 3, "core"), ("stv_troll_baskets", STV, 76, 94, 3, "core")],
)


# ================================================================================ THE UNDELIVERED, THE LOW SKY AND THE SLACK TIDE (26 Dec 2026)
def _bent(pts, step=6):
    """A line drawn through its points as a curve, so that a dune's back or a river's bend has no elbows in it."""
    p = [pts[0], *pts, pts[-1]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for k in range(step):
            u = k / step
            out.append(tuple(round(0.5 * (2 * b[m] + (c[m] - a[m]) * u + (2 * a[m] - 5 * b[m] + 4 * c[m] - d[m]) * u * u + (3 * b[m] - a[m] - 3 * c[m] + d[m]) * u ** 3), 2) for m in (0, 1)))
    return out + [pts[-1]]


# THE TURLOUGH. The Burren, in County Clare: miles of bare grey limestone with flowers in the cracks, and a lake that goes away. THE EYE: the dry lake's a long green eye in the middle, with the hole it goes down for
# a pupil, and the pavement goes round it in shelves, each with its own gaps.
SPECS["The Turlough"] = dict(
    slug="turlough", W=138, H=122, region="The Undelivered", seed=1241,
    desc="It's all stone, as far as you can see, and it's grey, and it's been scrubbed. Then you look down, and there's a gentian in the crack. There's a green place in the middle of it, and there's a tidemark round the edge, and a boat tied to a post, and no water at all.",
    mode="canyon", shore_w=1.4,
    lakes=[(71, 59, 6, 3.6, 8), (47, 66, 3, 2, 0)], rivers=[], flats=[], open=[],
    outline=[[(10, 104), (7, 78), (14, 50), (30, 26), (54, 12), (82, 8), (108, 16), (126, 36), (131, 62), (126, 90), (110, 108), (84, 114), (56, 116), (30, 114)]],
    passes=[([(58, 120), (58, 108)], 10)],
    rocks=[(24, 92, 5, 3), (112, 30, 6, 4), (98, 98, 5, 3)],
    rock_lines=[(_bent([(26, 74), (33, 58), (46, 46)]), 2.2), (_bent([(58, 39), (72, 36), (88, 38)]), 2.2), (_bent([(101, 46), (110, 57), (109, 69)]), 2.2), (_bent([(98, 80), (84, 86), (68, 88)]), 2.2), (_bent([(53, 86), (40, 82)]), 2.2),
                (_bent([(16, 64), (22, 46), (34, 32)]), 2.0), (_bent([(50, 24), (70, 19), (86, 21)]), 2.0), (_bent([(118, 50), (122, 66), (118, 82)]), 2.0), (_bent([(30, 100), (42, 101)]), 1.7), (_bent([(74, 101), (90, 100)]), 1.7)],
    roads=[(_bent([(58, 119), (59, 100), (60, 84), (56, 70), (58, 58), (50, 40), (42, 24)]), 2.6)],
    portal=(58, 119),
    giver=("hz_turlough_nora", (66, 107)),
    subzones=[("The Turlough", 0, 0, 138, 122), ("The Dry Lake", 36, 42, 70, 42), ("The Hazel Wood", 14, 20, 34, 34), ("The Winter Road", 48, 9, 46, 24), ("The Portal Tomb", 98, 22, 30, 40), ("The Green Road", 24, 86, 70, 30)],
    materials={"land": ("aspen/materials/asp_granite", "feralas/ground/fe_granite"), "clints": ("stonetalon/materials/st_granite_lichen", None), "lake": ("feralas/ground/fe_moss", "aspen/materials/asp_grass_summer"), "wood": ("aspen/materials/asp_mossy_roots", None), "meadow": ("aspen/materials/asp_wildflower", None), "wetstone": ("shimmering_flats/materials/cen_limestone_wet", None),
               "water_s": ("feralas/ground/fe_river_shallow", None), "water_d": ("feralas/ground/fe_river_deep", None), "rock": ("aspen/materials/asp_talus", None), "road": ("aspen/materials/asp_turf_grazed", None)},
    regions={"lake": [(71, 62, 34, 17)], "wetstone": [(71, 59, 10, 6)], "clints": [(24, 60, 6, 9), (96, 92, 9, 5), (62, 102, 9, 5), (104, 26, 8, 5), (124, 70, 5, 8)], "wood": [(29, 38, 11, 11)], "meadow": [(112, 44, 8, 9), (76, 28, 16, 4), (32, 106, 14, 5), (92, 106, 12, 4), (18, 80, 6, 9)]},
    tint=(1.1, 1.12, 1.14), dark=0.02,
    scatter=[("mg_lupins", H2_MG, 2, False, 16, "land", 1242, 9), ("mg_star_flowers", H2_MG, 2, False, 18, "land", 1243, 8), ("asp_boulder_lichen", H2_AS, 3, "core", 9, "edge", 1244, 13), ("mg_fern", H2_MG, 2, False, 14, "edge", 1245, 8)],
    props=[("mg_twisted_tree", H2_MG, 24, 34, 6, "core"), ("mg_twisted_tree", H2_MG, 36, 42, 6, "core"), ("mg_silver_birch", H2_MG, 30, 28, 7, "core"), ("mg_twisted_tree", H2_MG, 22, 46, 5, "core"), ("mg_silver_birch", H2_MG, 40, 34, 7, "core"), ("sn_cairn", H2_SN, 88, 14, 4, "core"),
           ("mg_sunken_stone", H2_MG, 114, 40, 5, "core"), ("mg_sunken_stone", H2_MG, 120, 44, 4, "core"), ("sn_cairn", H2_SN, 108, 36, 3, "core"), ("stv_rowboat", STV, 88, 74, 4, "core"), ("ek_cottage_small", H2_BLD, 74, 107, 6, "core"), ("sn_stone_pile", H2_SN, 46, 100, 3, "core"), ("mg_reed_bed", H2_MG, 80, 54, 3, False), ("mg_reed_bed", H2_MG, 60, 64, 3, False)],
)
# THE GARDEN UNDER THE ROOF. Son Doong, in Quang Binh: a cave so big that the roof's fallen in twice, and there's a jungle growing on each heap, and it's got clouds of its own. THE RIVER BEND: a single huge passage bending
# twice, dark, then green, then dark, then green again, with the river along one wall and a white wall at the end of it.
SPECS["The Garden Under the Roof"] = dict(
    slug="garden_under_the_roof", W=152, H=126, region="The Low Sky", seed=1251,
    desc="It's a cave, and there's a cloud in it. You can hear a river somewhere under your left foot. A long way off there's a hole in the roof with the sun coming down through it in a solid bar, and where it lands there are trees, and they're full-grown, and there are birds going round the tops of them.",
    mode="canyon", shore_w=1.3,
    lakes=[(124, 30, 7, 5, 0)], rivers=[(_bent([(12, 96), (26, 104), (44, 104), (58, 92), (62, 76), (76, 64), (96, 66), (112, 58), (118, 42), (124, 30)]), 5.5)], flats=[(40, 104, 3, 4), (62, 79, 4, 3), (96, 66, 4, 4), (115, 50, 4, 3)], open=[],
    outline=[[(6, 112), (6, 88), (16, 76), (34, 74), (44, 62), (46, 42), (58, 28), (78, 22), (94, 28), (106, 24), (112, 12), (132, 8), (146, 20), (146, 44), (134, 62), (128, 80), (110, 90), (90, 90), (76, 98), (70, 112), (52, 120), (26, 122)]],
    passes=[([(28, 124), (28, 112)], 10)],
    rocks=[(20, 90, 4, 3), (54, 108, 4, 3), (88, 78, 4, 3), (134, 50, 4, 3)],
    rock_lines=[(_bent([(30, 86), (42, 84)]), 2.4), (_bent([(78, 44), (90, 40)]), 2.2), (_bent([(112, 78), (120, 70)]), 2.2)],
    roads=[],
    portal=(28, 123),
    giver=("hz_garden_khanh", (36, 113)),
    subzones=[("The Garden Under the Roof", 0, 0, 152, 126), ("The Way Down", 6, 74, 42, 48), ("The River Bend", 48, 72, 46, 46), ("The First Garden", 46, 24, 48, 42), ("The Long Dark", 86, 54, 48, 36), ("The White Wall", 108, 8, 40, 42)],
    materials={"land": ("underdark/materials/ud_dim_ground", "aspen/materials/asp_grey_gravel"), "garden": ("feralas/ground/fe_fern_floor", "feralas/ground/fe_moss"), "thick": ("stranglethorn/materials/stv_fern", None), "sand": ("feralas/ground/fe_beach_sand", None), "daylight": ("feralas/ground/fe_moss", None), "calcite": ("shimmering_flats/materials/cen_limestone_wet", None),
               "water_s": ("feralas/ground/fe_river_shallow", None), "water_d": ("feralas/ground/fe_river_deep", None), "rock": ("underdark/materials/ud_rock_wall", None)},
    regions={"garden": [(68, 46, 21, 17), (118, 74, 9, 8)], "thick": [(60, 38, 9, 7), (80, 52, 9, 6), (66, 54, 6, 4), (118, 76, 5, 4)], "daylight": [(70, 44, 8, 6)], "sand": [(34, 98, 12, 5), (74, 84, 12, 5), (104, 74, 10, 5)], "calcite": [(128, 22, 16, 11)]},
    tint=(1.04, 1.06, 1.02), dark=0.07,
    scatter=[("stv_tree_fern", STV, 4, "core", 14, (48, 30, 90, 62), 1252, 6), ("stv_fern_clump", STV, 2, False, 16, (48, 30, 90, 62), 1253, 4), ("ud_stalagmites", UDP, 4, "core", 12, "edge", 1254, 13), ("stv_elephant_ear", STV, 3, False, 8, (110, 66, 128, 84), 1255, 4)],
    props=[("stv_fig_hollow", STV, 68, 40, 9, "core"), ("stv_liana_arch", STV, 56, 52, 6, "core"), ("fe_giant_tree", H2_FE, 82, 36, 9, "core"), ("fe_giant_tree", H2_FE, 60, 34, 8, "core"), ("ud_stalagmites", UDP, 50, 96, 7, "core"), ("ud_stalagmites", UDP, 98, 82, 6, "core"),
           ("ud_moss_curtain", UDP, 72, 58, 4, False), ("ud_field_desk", UDP, 42, 111, 3, "core"), ("ud_survey_tripod", UDP, 32, 104, 3, False), ("ud_stalagmites", UDP, 136, 16, 7, "core"), ("ud_stalagmites", UDP, 118, 16, 6, "core"), ("stv_elephant_ear", STV, 86, 56, 3, False)],
)
# THE WET SEASON. The Lencois Maranhenses, in the northeast of Brazil: white dunes to the horizon, and a blue lagoon in the hollow of every one, for the half of the year when it's rained. THE SHEETS: long bent dunes,
# all leaning the one way, none the same length, and the lagoons lying in the crooks of them.
SPECS["The Wet Season"] = dict(
    slug="wet_season", W=146, H=124, region="The Slack Tide", seed=1261,
    desc="It's sand, and it's so white that you think it's snow until you've got your boots off. It goes up and down like a bed that somebody's just got out of. Down in the hollow there's water, and it's bluer than the sky, and there are fish in it, and nobody can tell you how they got there.",
    mode="canyon", shore_w=1.6,
    lakes=[(38, 93, 8, 4.5, 14), (100, 94, 15, 6, 172), (26, 57, 6, 5, 20), (66, 62, 17, 8, 12), (112, 58, 7, 5, 60), (50, 28, 7, 3.6, 16), (92, 30, 15, 5.5, 172), (124, 40, 4, 3, 0)], rivers=[], flats=[], open=[],
    outline=[[(10, 108), (7, 80), (10, 48), (20, 24), (42, 12), (76, 8), (110, 11), (132, 26), (139, 54), (137, 86), (124, 108), (96, 116), (62, 114), (34, 116)]],
    passes=[([(66, 122), (66, 108)], 10)],
    rocks=[],
    rock_lines=[(_bent([(20, 102), (28, 86), (46, 82), (56, 86)]), 3.0), (_bent([(78, 104), (76, 90), (90, 82), (112, 80), (126, 86)]), 3.4), (_bent([(17, 74), (15, 56), (24, 45), (38, 47)]), 2.8), (_bent([(44, 72), (42, 56), (56, 46), (78, 46), (92, 53)]), 3.6), (_bent([(100, 70), (100, 54), (112, 47), (126, 51)]), 3.0), (_bent([(68, 36), (74, 21), (94, 19), (112, 24)]), 3.2), (_bent([(36, 36), (42, 21), (56, 19)]), 2.6)],
    roads=[],
    portal=(66, 121),
    giver=("hz_wetseason_raimundo", (76, 109)),
    subzones=[("The Wet Season", 0, 0, 146, 124), ("The First Sheets", 26, 80, 72, 36), ("The Blue Lagoon", 46, 50, 36, 28), ("The Leaning Dunes", 86, 42, 50, 38), ("The Buried Cashews", 8, 40, 34, 40), ("The Windward End", 34, 9, 92, 32)],
    materials={"land": ("shimmering_flats/materials/sf_salt_ripple", None), "ripple": ("feralas/ground/fe_beach_sand", None), "grove": ("aspen/materials/asp_grass_summer", None), "wet": ("shimmering_flats/materials/sf_salt_glazed", None),
               "water_s": ("stranglethorn/materials/stv_sea_s", None), "water_d": ("stranglethorn/materials/stv_sea_d", None), "rock": ("feralas/ground/fe_beach_sand", None)},
    regions={"ripple": [(118, 98, 12, 7), (70, 14, 24, 4), (132, 66, 5, 14), (58, 104, 16, 5), (24, 84, 10, 8), (56, 44, 8, 6), (100, 34, 8, 6), (86, 76, 9, 5)], "grove": [(16, 70, 7, 9), (30, 70, 6, 5)], "wet": [(38, 93, 11, 7), (100, 94, 18, 9), (26, 57, 9, 8), (66, 62, 20, 11), (112, 58, 10, 8), (50, 28, 10, 6), (92, 30, 18, 8)]},
    tint=(1.02, 1.02, 1.02), dark=0.0,
    scatter=[("fe_reeds", H2_FE, 3, False, 14, "shore", 1262, 9), ("stv_bleached_log", STV, 3, "core", 7, "land", 1263, 16), ("palm_lean_a", H2_CP, 6, "core", 5, (9, 58, 26, 82), 1264, 5)],
    props=[("palm_cluster", H2_CP, 88, 110, 7, "core"), ("palm_lean_b", H2_CP, 56, 110, 6, "core"), ("palm_cluster", H2_CP, 14, 62, 7, "core"), ("gs_hut_round", H2_BLD, 86, 105, 6, "core"), ("stv_rowboat", STV, 80, 103, 4, "core"), ("stv_fish_rack", STV, 72, 107, 3, "core"), ("stv_fish_net", STV, 62, 104, 3, False), ("stv_boat_wreck", STV, 126, 48, 6, "core"), ("palm_lean_a", H2_CP, 78, 68, 6, "core")],
)


H2_CO, H2_BR = "assets/tiles/coastal_props/", "assets/tiles/barrens/props/"
# THE SIXTEEN LAKES. Plitvice, in Croatia: a chain of lakes that build their own dams out of lime and moss, each one spilling into the next. THE STAIR: a long bent valley with the lakes coming down the middle of it, and
# boards over the sills where one lake lets go into another, so that you're always crossing under a fall.
SPECS["The Sixteen Lakes"] = dict(
    slug="sixteen_lakes", W=124, H=140, region="The Quiet Kingdom", seed=1271,
    desc="You can hear it before you're out of the trees. It's water, and it's coming down everywhere, over moss, and under the boards that you're standing on. The lakes go away up the valley one above another. They're all a different blue, and the leaves have just turned.",
    mode="canyon", shore_w=1.4,
    lakes=[(80, 20, 15, 7, 8), (64, 37, 8, 4.5, -10), (76, 50, 7, 4, 10), (57, 61, 12, 5.5, -12), (74, 75, 8, 4.5, 10), (54, 86, 7, 4, 0), (66, 100, 14, 6.5, 8), (48, 115, 8, 4, -8)],
    rivers=[(_bent([(80, 20), (72, 30), (64, 37), (71, 44), (76, 50), (66, 56), (57, 61), (68, 69), (74, 75), (63, 81), (54, 86), (60, 94), (66, 100), (56, 109), (48, 115)]), 3.6)],
    flats=[(72, 30, 4, 3), (70, 44, 4, 3), (67, 56, 4, 3), (67, 69, 4, 3), (64, 81, 4, 3), (60, 94, 4, 3), (57, 108, 4, 3)], open=[],
    outline=[[(24, 128), (17, 110), (25, 92), (20, 74), (29, 54), (40, 38), (48, 18), (68, 6), (98, 7), (109, 22), (102, 42), (93, 56), (97, 76), (104, 94), (97, 114), (82, 130), (54, 135), (34, 134)]],
    passes=[([(66, 138), (66, 126)], 9)],
    rocks=[(36, 80, 4, 3), (90, 96, 4, 3), (92, 32, 4, 3)], rock_lines=[(_bent([(36, 104), (32, 98), (38, 92)]), 2.0), (_bent([(82, 62), (88, 66), (90, 72)]), 2.0)],
    roads=[(_bent([(66, 137), (72, 118), (84, 106), (86, 90), (76, 84), (64, 81), (46, 76), (42, 64), (48, 50), (58, 46), (70, 44), (84, 40), (76, 31), (62, 26)]), 2.0)],
    portal=(66, 137),
    giver=("hz_lakes_dragica", (76, 124)),
    subzones=[("The Sixteen Lakes", 0, 0, 124, 140), ("The Lower Boards", 38, 90, 48, 34), ("The Beeches", 18, 66, 28, 42), ("The Middle Lakes", 44, 44, 46, 42), ("The Upper Lake", 50, 6, 58, 32)],
    materials={"land": ("aspen/materials/asp_turf_grazed", "aspen/materials/asp_duff_gold"), "beech": ("aspen/materials/asp_duff_gold", "aspen/materials/asp_duff_brown"), "moss": ("feralas/ground/fe_moss", None), "sill": ("stranglethorn/materials/stv_stream", None), "road": ("hillsbrad/materials/hb_planks", None),
               "water_s": ("stranglethorn/materials/stv_sea_s", None), "water_d": ("stranglethorn/materials/stv_sea_d", None), "rock": ("aspen/materials/asp_granite", "aspen/materials/asp_granite_lichen")},
    regions={"beech": [(30, 84, 11, 20), (92, 98, 10, 16), (98, 22, 9, 12)], "moss": [(80, 20, 19, 10), (64, 37, 11, 7), (76, 50, 10, 6), (57, 61, 15, 8), (74, 75, 11, 7), (54, 86, 10, 6), (66, 100, 17, 9), (48, 115, 11, 6)],
             "sill": [(72, 30, 4, 3), (70, 44, 4, 3), (67, 56, 4, 3), (67, 69, 4, 3), (64, 81, 4, 3), (60, 94, 4, 3), (57, 108, 4, 3)]},
    tint=(1.0, 1.0, 0.98), dark=0.03,
    scatter=[("asp_aspen_tall", H2_AS, 7, "core", 14, "edge", 1272, 8), ("asp_aspen_clump", H2_AS, 6, "core", 9, "edge", 1273, 11), ("mg_fern", H2_MG, 2, False, 14, "shore", 1274, 7), ("asp_pine_tall", H2_AS, 8, "core", 7, "edge", 1275, 15)],
    props=[("fe_small_falls", H2_FE, 77, 32, 4, False), ("fe_small_falls", H2_FE, 73, 57, 4, False), ("fe_small_falls", H2_FE, 60, 72, 4, False), ("fe_small_falls", H2_FE, 53, 97, 4, False), ("ek_cottage_small", H2_BLD, 84, 121, 6, "core"), ("stv_rowboat", STV, 88, 108, 4, "core"), ("mg_mossy_log", H2_MG, 40, 106, 3, "core"), ("asp_aspen_fallen", H2_AS, 30, 70, 4, "core")],
)
# THE CRATER FLOOR. Ngorongoro, in Tanzania: a volcano that fell in, with a wall two thousand feet high the whole way round it, and more animals on the floor than anywhere. THE HOOF: a wide flat floor bitten in at one side by a
# spur of the wall, with the soda lake in the crook and the fever trees in the heel.
SPECS["The Crater Floor"] = dict(
    slug="crater_floor", W=148, H=124, region="The Open Cage", seed=1281,
    desc="There's a wall round it, and it goes the whole way round, and it's blue because it's so far off. There's a cloud lying along the top and coming down over the edge like milk. The rest of it's grass, and it's flat, and everything that lives here is out in the open and looking at you.",
    mode="canyon", shore_w=2.4,
    lakes=[(52, 58, 16, 8, -14), (112, 86, 6, 4, 0), (98, 30, 5, 3, 10)], rivers=[(_bent([(98, 30), (88, 38), (76, 44), (66, 54)]), 2.6)], flats=[(84, 40, 4, 3)], open=[],
    outline=[[(22, 106), (9, 84), (9, 54), (22, 28), (46, 12), (80, 7), (112, 12), (134, 30), (141, 56), (137, 86), (120, 108), (96, 116), (74, 113), (68, 98), (58, 93), (48, 100), (42, 112)]],
    passes=[([(96, 122), (96, 108)], 10)],
    rocks=[(30, 82, 3, 2.4), (120, 50, 3.4, 2.6), (74, 24, 3, 2.4), (90, 66, 2.6, 2), (124, 70, 2.4, 2)], rock_lines=[],
    roads=[(_bent([(96, 121), (94, 98), (82, 80), (84, 58), (84, 40), (70, 28), (44, 28), (26, 46)]), 2.0)],
    portal=(96, 121),
    giver=("hz_crater_naserian", (106, 104)),
    subzones=[("The Crater Floor", 0, 0, 148, 124), ("The Soda Lake", 30, 44, 46, 30), ("The Fever Trees", 100, 72, 38, 32), ("The Long Grass", 84, 14, 54, 44), ("The Kopjes", 12, 64, 34, 44), ("Under the Wall", 18, 10, 54, 30)],
    materials={"land": ("aspen/materials/asp_grass_dry", "aspen/materials/asp_grass_seed"), "grazed": ("aspen/materials/asp_turf_grazed", None), "salt": ("shimmering_flats/materials/sf_dust_hardpan", None), "shade": ("feralas/ground/fe_moss", "aspen/materials/asp_turf_grazed"), "marsh": ("feralas/ground/fe_marsh_grass", None), "road": ("aspen/materials/asp_dry_dirt", None),
               "water_s": ("shimmering_flats/materials/sf_salt_glazed", None), "water_d": ("hillsbrad/materials/hb_pool_shallow", None), "rock": ("stonetalon/materials/st_granite_lichen", "stonetalon/materials/st_granite_cliff")},
    regions={"salt": [(52, 58, 22, 13)], "grazed": [(90, 90, 14, 9), (30, 34, 12, 8), (70, 80, 9, 7), (20, 66, 7, 9)], "shade": [(116, 88, 13, 12)], "marsh": [(98, 30, 10, 7), (84, 40, 7, 5)]},
    tint=(1.02, 1.0, 0.98), dark=0.02,
    scatter=[("br_umbrella_acacia", H2_BR, 7, "core", 9, (100, 70, 136, 102), 1282, 7), ("acacia_tree", H2_BR, 6, "core", 7, "edge", 1283, 17), ("br_termite_mound", H2_BR, 3, "core", 7, "land", 1284, 20), ("asp_grass_tussock", H2_AS, 2, False, 16, "land", 1285, 8)],
    props=[("sn_cairn", H2_SN, 34, 78, 3, "core"), ("asp_boulder_split", H2_AS, 24, 88, 4, "core"), ("asp_boulder", H2_AS, 36, 92, 4, "core"), ("br_baobab", H2_BR, 70, 34, 9, "core"), ("dw_canvas_tent", H2_BLD, 112, 108, 5, "core"), ("tau_cook_fire", H2_AS, 104, 110, 2, "core"), ("stv_lily_pads", STV, 110, 84, 2, False)],
)
# THE SKELETON COAST. Namibia: the desert goes straight down into the sea, and there's a fog on it, and the beach is all ships. THE COMB: long orange dunes running down to the water like the teeth of a comb, each one a
# different length, with gravel between them, and what the sea's thrown up lying at the open end.
SPECS["The Skeleton Coast"] = dict(
    slug="skeleton_coast", W=160, H=108, region="The Falling Star", seed=1291,
    desc="It's desert, and it's orange, and it doesn't stop until it's in the sea. There's a fog lying on the beach. There's a ship in it, the right way up, and she's four hundred yards from the water with sand in her as high as the rail.",
    mode="canyon", shore_w=2.2,
    lakes=[(30, 4, 46, 13, 6), (90, 2, 40, 15, -4), (142, 4, 34, 12, 8)], rivers=[], flats=[], open=[],
    outline=[[(-6, -8), (166, -8), (166, 40), (153, 62), (150, 84), (132, 98), (104, 102), (74, 99), (46, 102), (20, 96), (8, 78), (6, 50), (-6, 36)]],
    passes=[([(86, 106), (86, 94)], 10)],
    rocks=[(138, 78, 5, 4), (20, 40, 3, 2.4)],
    rock_lines=[(_bent([(26, 90), (30, 72), (28, 52), (33, 38)]), 3.0), (_bent([(52, 100), (54, 80), (60, 64)]), 3.4), (_bent([(76, 66), (74, 50), (79, 36)]), 2.8), (_bent([(106, 100), (104, 82), (100, 66), (104, 50)]), 3.4), (_bent([(124, 72), (126, 54), (122, 40)]), 3.0)],
    roads=[], portal=(86, 105),
    giver=("hz_skeleton_petrus", (94, 92)),
    subzones=[("The Skeleton Coast", 0, 0, 160, 108), ("The Gravel Plain", 56, 70, 48, 34), ("The Fog Line", 34, 18, 72, 28), ("The Colony", 106, 16, 50, 30), ("The Iron That Fell", 108, 56, 44, 42), ("The Roaring Dunes", 6, 40, 48, 58)],
    materials={"land": ("shimmering_flats/materials/sf_dust_hardpan", "stonetalon/materials/st_pumice_gravel"), "dune": ("shimmering_flats/materials/tan_dune_ripple", None), "beach": ("feralas/ground/fe_beach_sand", None), "shingle": ("feralas/ground/fe_shingle", None), "iron": ("stonetalon/materials/st_scoria", None),
               "water_s": ("hillsbrad/materials/hb_sea_shallow", None), "water_d": ("hillsbrad/materials/hb_sea_deep", None), "rock": ("shimmering_flats/materials/tan_dust_drift", None)},
    regions={"dune": [(28, 66, 9, 28), (56, 82, 9, 18), (76, 52, 7, 16), (104, 76, 9, 24), (124, 56, 8, 18)], "beach": [(30, 22, 46, 9), (90, 22, 44, 8), (144, 20, 30, 9)], "shingle": [(132, 28, 12, 5)], "iron": [(136, 74, 11, 9)]},
    tint=(0.99, 1.0, 1.03), dark=0.03,
    scatter=[("stv_driftwood", STV, 3, False, 9, (8, 20, 152, 34), 1292, 11), ("sn_dead_shrub", H2_SN, 2, False, 12, (8, 40, 148, 96), 1293, 9), ("sn_rib_bones", H2_SN, 4, "core", 4, (10, 22, 150, 40), 1294, 22)],
    props=[("shipwreck_full", H2_CP, 62, 34, 10, "core"), ("shipwreck_hull", "assets/tiles/cursed_isle/props/", 114, 26, 7, "core"), ("stv_wreck_bow", STV, 18, 26, 6, "core"), ("stv_wreck_hull", STV, 92, 28, 6, "core"), ("ev_home_log_cabin", H2_BLD, 80, 82, 6, "core"), ("sn_cairn", H2_SN, 128, 82, 3, "core"), ("sn_cairn", H2_SN, 146, 80, 3, "core")],
)
# THE BLACK BEACH. Iceland, under the glaciers: black sand, basalt in columns, and three stacks out in the surf that used to be trolls. THE CLAW: a river comes down off the ice in the east and frays into five on the sand, and
# the grass comes down between them in fingers.
SPECS["The Black Beach"] = dict(
    slug="black_beach", W=136, H=108, region="The Giant's Hall", seed=1301,
    desc="The sand's black. It's really black, like the inside of a stove, and the sea comes in on it dead white. There's a green hill behind you with sheep on it, and the cliff's all in columns, as though somebody had stood it up out of pencils. There are three big rocks out in the waves, and they're leaning.",
    mode="canyon", shore_w=2.0,
    lakes=[(6, 30, 17, 40, 6), (10, 88, 20, 26, -10)], rivers=[(_bent([(130, 40), (108, 44), (88, 42), (62, 34), (38, 28), (20, 26)]), 3.4), (_bent([(88, 42), (70, 48), (48, 50), (22, 52)]), 3.0), (_bent([(70, 48), (58, 60), (42, 68), (24, 72)]), 2.6)],
    flats=[(100, 44, 4, 3), (60, 34, 4, 3), (56, 50, 4, 3), (50, 64, 3, 3), (34, 51, 3, 3), (36, 29, 3, 3)], open=[],
    outline=[[(-6, -6), (30, 5), (58, 9), (84, 7), (110, 14), (130, 30), (129, 52), (122, 74), (108, 90), (82, 98), (52, 99), (30, 114), (-6, 114)]],
    passes=[([(82, 106), (82, 92)], 10)],
    rocks=[(13, 34, 2.6, 2.6), (10, 44, 2.2, 2.4), (15, 60, 2.0, 2.2), (96, 26, 4, 3)], rock_lines=[(_bent([(66, 20), (78, 24), (90, 25)]), 2.2), (_bent([(92, 60), (102, 64), (110, 62)]), 2.2)],
    roads=[(_bent([(82, 105), (80, 86), (74, 72), (62, 62)]), 2.0)], portal=(82, 105),
    giver=("hz_blackbeach_gudrun", (92, 87)),
    subzones=[("The Black Beach", 0, 0, 136, 108), ("The Home Field", 64, 68, 54, 32), ("The Sands", 24, 40, 42, 50), ("The Columns", 34, 6, 60, 26), ("The Meltwater", 84, 28, 46, 32)],
    materials={"land": ("feralas/ground/fe_deep_sand", None), "grass": ("feralas/ground/fe_highland_meadow", "feralas/ground/fe_lush_grass"), "moss": ("feralas/ground/fe_moss", None), "stones": ("feralas/ground/fe_shingle", None), "road": ("aspen/materials/asp_turf_grazed", None),
               "water_s": ("hillsbrad/materials/hb_sea_shallow", None), "water_d": ("hillsbrad/materials/hb_sea_deep", None), "rock": ("stonetalon/materials/st_basalt_cliff", None)},
    regions={"grass": [(92, 80, 26, 15), (116, 60, 9, 13), (60, 14, 22, 6), (106, 28, 12, 9)], "moss": [(80, 58, 11, 6), (72, 40, 8, 4), (44, 40, 9, 4)], "stones": [(100, 44, 6, 4), (58, 42, 5, 3), (36, 60, 6, 4)]},
    tint=(1.0, 1.02, 1.05), dark=0.03,
    scatter=[("mg_lupins", H2_MG, 2, False, 14, (66, 66, 118, 98), 1302, 6), ("stv_driftwood", STV, 3, False, 7, (24, 18, 54, 96), 1303, 11), ("asp_boulder_lichen", H2_AS, 3, "core", 8, "edge", 1304, 14)],
    props=[("sg_turf_house", "assets/tiles/searing_gorge/props/", 102, 82, 7, "core"), ("sg_turf_house", "assets/tiles/searing_gorge/props/", 72, 88, 6, "core"), ("sn_cairn", H2_SN, 66, 58, 3, "core"), ("sn_rib_bones", H2_SN, 40, 80, 5, "core"), ("stv_fish_rack", STV, 86, 78, 3, "core"), ("stv_rowboat", STV, 40, 92, 4, "core")],
)
# THE TSINGY. Bemaraha, in Madagascar: a forest made of stone, a thousand blades of it, with real forest standing in the cracks. THE GRAIN: the rock's all split the one way, on the slant, and you go along the grain until there's
# a gap to go across it. No two blades are the same length.
SPECS["The Tsingy"] = dict(
    slug="tsingy", W=142, H=136, region="The Falling Star", seed=1311,
    desc="It's rock, and it's been sharpened. It stands up in blades as tall as a church, hundreds of them, all leaning the one way, and there's sky on the top and there's forest at the bottom. Something white goes over your head from one point to the next one. It doesn't look down.",
    mode="canyon", shore_w=1.3,
    lakes=[(104, 34, 7, 5, 0)], rivers=[(_bent([(104, 34), (92, 44), (80, 44), (68, 52), (60, 66), (46, 74), (22, 78)]), 3.4)], flats=[(86, 45, 4, 3), (63, 60, 4, 3), (36, 77, 4, 3)], open=[],
    outline=[[(20, 122), (8, 100), (10, 72), (20, 44), (36, 22), (62, 9), (96, 8), (122, 20), (134, 44), (133, 76), (124, 104), (104, 122), (72, 128), (42, 128)]],
    passes=[([(72, 134), (72, 122)], 9)],
    rocks=[(62, 100, 4, 3), (108, 60, 4, 3)],
    rock_lines=[([(30, 112), (46, 92)], 4.0), ([(52, 118), (56, 113)], 3.4), ([(22, 96), (32, 86)], 3.2), ([(84, 118), (104, 94)], 4.2), ([(108, 108), (118, 95)], 3.2), ([(72, 98), (92, 74)], 4.4), ([(98, 82), (118, 60)], 3.8), ([(50, 90), (66, 70)], 3.4),
                ([(76, 66), (90, 56)], 3.2), ([(24, 62), (42, 40)], 4.2), ([(44, 62), (56, 46)], 3.4), ([(54, 32), (66, 20)], 3.4), ([(72, 34), (88, 18)], 4.0), ([(110, 48), (122, 36)], 3.2), ([(94, 24), (104, 16)], 2.8)],
    roads=[], portal=(72, 133),
    giver=("hz_tsingy_hery", (80, 124)),
    subzones=[("The Tsingy", 0, 0, 142, 136), ("The Foot of the Blades", 40, 104, 60, 30), ("The Lower Cracks", 10, 78, 46, 38), ("The Hanging Forest", 60, 54, 62, 50), ("The Blue Hole", 88, 18, 40, 32), ("The High Points", 18, 12, 66, 48)],
    materials={"land": ("aspen/materials/asp_grey_gravel", "stranglethorn/materials/stv_jungle_b"), "forest": ("feralas/ground/fe_fern_floor", "stranglethorn/materials/stv_jungle_b"), "roots": ("stranglethorn/materials/stv_root", None), "red": ("aspen/materials/asp_red_dust", None),
               "water_s": ("feralas/ground/fe_river_shallow", None), "water_d": ("stranglethorn/materials/stv_sea_d", None), "rock": ("feralas/ground/fe_sea_cliff", None)},
    regions={"forest": [(90, 88, 15, 8), (62, 82, 9, 8), (38, 100, 8, 9), (34, 52, 8, 8), (100, 70, 8, 6)], "roots": [(80, 88, 6, 5), (44, 70, 7, 5)], "red": [(72, 118, 16, 7), (62, 40, 9, 6), (122, 82, 6, 10)]},
    tint=(1.0, 1.01, 1.02), dark=0.05,
    scatter=[("stv_tree_buttress", STV, 7, "core", 10, "edge", 1312, 13), ("stv_fern_clump", STV, 2, False, 16, "edge", 1313, 7), ("stv_screw_pine", STV, 5, "core", 9, "edge", 1314, 13), ("stv_root_tangle", STV, 3, False, 8, "edge", 1315, 14)],
    props=[("br_baobab", H2_BR, 64, 116, 10, "core"), ("br_baobab", H2_BR, 124, 84, 10, "core"), ("br_baobab", H2_BR, 62, 40, 9, "core"), ("moj_tent_small", H2_BLD, 90, 124, 5, "core"), ("stv_cookfire_orc", STV, 84, 119, 2, "core"), ("sn_rope_railing", H2_SN, 86, 42, 3, False)],
)
# THE FLOODED FOREST. The igapo, on the Rio Negro: for half of the year the river's thirty feet up the trees, and the fish eat the fruit off the branches. THE EDDY: a black river going round a big island in the middle, with
# the drowned forest standing in the slack water on the outside of the bend.
SPECS["The Flooded Forest"] = dict(
    slug="flooded_forest", W=156, H=128, region="The Slack Tide", seed=1321,
    desc="The forest's standing in the river. The water's black, and it's perfectly still, so there's a second forest hanging upside down underneath the first one. You can't find the line where they join. Something breathes out, quite close, and it's pink.",
    mode="canyon", shore_w=4.6,
    lakes=[(26, 60, 20, 26, 12), (74, 22, 38, 13, -6), (126, 46, 19, 25, -14), (118, 92, 22, 14, 18), (56, 100, 30, 12, 8)],
    rivers=[(_bent([(4, 62), (20, 62), (32, 40), (60, 24), (90, 22), (118, 38), (124, 60), (118, 88), (92, 98), (60, 100), (36, 86), (24, 66)]), 6.0)],
    flats=[(74, 20, 6, 14), (124, 68, 22, 5), (90, 98, 6, 12), (40, 88, 12, 5), (30, 44, 12, 5), (14, 76, 6, 6), (140, 30, 6, 5)], open=[],
    outline=[[(-4, 74), (10, 92), (24, 110), (54, 118), (92, 120), (126, 114), (146, 94), (149, 62), (142, 30), (122, 10), (86, 6), (48, 8), (20, 20), (6, 40), (-4, 52)]],
    passes=[([(92, 126), (92, 114)], 10)],
    rocks=[], rock_lines=[(_bent([(66, 54), (78, 48), (90, 50)]), 2.4), (_bent([(70, 76), (82, 78), (92, 72)]), 2.4)],
    roads=[], portal=(92, 125),
    giver=("hz_flooded_iracema", (102, 114)),
    subzones=[("The Flooded Forest", 0, 0, 156, 128), ("The Landing", 72, 96, 48, 30), ("The Island", 50, 40, 56, 46), ("The Drowned Trees", 104, 70, 44, 42), ("The Black Water", 10, 16, 54, 44), ("The Fruiting Branches", 92, 8, 54, 38)],
    materials={"land": ("feralas/ground/fe_loam_roots", "feralas/ground/fe_fern_floor"), "green": ("stranglethorn/materials/stv_fern", "feralas/ground/fe_fern_floor"), "roots": ("stranglethorn/materials/stv_root", None), "bar": ("feralas/ground/fe_beach_sand", None),
               "water_s": ("feralas/ground/fe_reed_water", None), "water_d": ("hillsbrad/materials/hb_sea_deep", None), "rock": ("stranglethorn/materials/stv_root", None)},
    regions={"green": [(78, 64, 15, 12), (28, 98, 10, 7), (140, 62, 6, 14), (60, 14, 14, 5)], "roots": [(108, 104, 10, 6), (20, 34, 8, 8), (136, 36, 7, 8)], "bar": [(76, 38, 9, 3), (98, 84, 7, 3), (92, 110, 9, 4)]},
    tint=(1.0, 1.02, 0.99), dark=0.05,
    scatter=[("stv_mangrove", STV, 6, "core", 16, "shore", 1322, 9), ("stv_tree_buttress", STV, 8, "core", 9, "edge", 1323, 15), ("stv_lily_pads", STV, 2, False, 14, "shore", 1324, 8), ("stv_tree_vined", STV, 8, "core", 7, (54, 42, 104, 84), 1325, 10)],
    props=[("ev_home_stilts", H2_BLD, 80, 113, 7, "core"), ("gs_hut_round", H2_BLD, 110, 111, 6, "core"), ("outrigger_canoe", H2_CO, 86, 106, 4, "core"), ("stv_fish_rack", STV, 98, 108, 3, "core"), ("stv_tree_dead_giant", STV, 130, 78, 9, "core"), ("stv_fig_hollow", STV, 78, 60, 9, "core"), ("stv_bleached_log", STV, 58, 74, 3, "core")],
)


# ================================================================================ THE OLD LIGHT'S (26 Dec 2026)
# THE VALLEY OF DOVES. Cappadocia, in the middle of Turkey: soft pale rock that the rain's cut into chimneys, and people have cut into houses, and cut into the houses' roofs for the birds. THE TWIG: one dry stream bed that
# bends, with side valleys off it to the left and to the right, no two level with each other, and a round bowl at the end of the longest.
SPECS["The Valley of Doves"] = dict(
    slug="valley_of_doves", W=146, H=132, region="The Red Lagoon", seed=1411,
    desc="They're chimneys. There are hundreds of them, as tall as a church, and they're all made of the same pale rock, and they've got doors in. Somebody's cut windows up near the top, much too small for a person. Something lands in one of them, and it folds up its wings, and it looks at you sideways.",
    mode="canyon", shore_w=1.2,
    lakes=[(112, 34, 5, 3, 0)], rivers=[], flats=[],
    open=[(72, 112, 17, 10, 0), (28, 88, 16, 11, 14), (112, 82, 19, 12, -12), (36, 40, 18, 13, -20), (108, 34, 22, 15, 16), (70, 62, 12, 9, 0)],
    outline=[],
    passes=[([(72, 131), (72, 112)], 9), (_bent([(72, 112), (64, 96), (72, 80), (70, 62), (58, 48), (36, 40)]), 13), (_bent([(66, 98), (48, 94), (28, 88)]), 10), (_bent([(72, 80), (92, 78), (112, 82)]), 10), (_bent([(70, 62), (88, 50), (108, 34)]), 11), (_bent([(28, 88), (18, 66), (30, 46)]), 7)],
    rocks=[(30, 38, 3, 3), (44, 46, 2.6, 2.6), (106, 86, 3, 2.6), (120, 78, 2.6, 2.6), (24, 90, 2.6, 2.4), (100, 30, 3, 2.6), (118, 42, 2.6, 2.4)],
    rock_lines=[], roads=[(_bent([(72, 131), (71, 112), (64, 96), (72, 80), (70, 62), (58, 48), (40, 42)]), 2.0)],
    portal=(72, 130),
    giver=("hz_doves_zeynep", (80, 114)),
    subzones=[("The Valley of Doves", 0, 0, 146, 132), ("The Orchard", 52, 98, 42, 26), ("The Pigeon Houses", 8, 74, 40, 28), ("The Leaning Chimneys", 90, 68, 44, 28), ("The Painted Room", 14, 24, 44, 32), ("The High Bowl", 84, 16, 48, 36)],
    materials={"land": ("southern_needles/materials/sn_sandstone_pale", "stonetalon/materials/st_pumice_gravel"), "orchard": ("aspen/materials/asp_grass_summer", "aspen/materials/asp_turf_grazed"), "white": ("shimmering_flats/materials/sf_dust_hardpan", None), "road": ("stonetalon/materials/st_pumice_gravel", None),
               "water_s": ("feralas/ground/fe_river_shallow", None), "water_d": ("feralas/ground/fe_river_deep", None), "rock": ("southern_needles/materials/sn_layered_stone", "southern_needles/materials/sn_sandstone_pale")},
    regions={"orchard": [(74, 112, 13, 7), (112, 34, 10, 6), (24, 82, 6, 4)], "white": [(36, 40, 12, 8), (112, 82, 13, 7), (72, 62, 7, 5)]},
    tint=(1.0, 1.0, 1.0), dark=0.0,
    scatter=[("ds_badland_hoodoo", "assets/tiles/desolace/props/", 7, "core", 13, "edge", 1412, 9), ("ds_badland_hoodoo", "assets/tiles/desolace/props/", 5, "core", 8, "land", 1413, 13), ("sk_blossom_tree", "assets/tiles/sky/props/", 6, "core", 8, (58, 102, 92, 122), 1414, 6), ("sn_grass_tuft", H2_SN, 2, False, 12, "land", 1415, 7)],
    props=[("ds_badland_hoodoo", "assets/tiles/desolace/props/", 36, 34, 11, "core"), ("ds_badland_hoodoo", "assets/tiles/desolace/props/", 110, 76, 12, "core"), ("ds_badland_hoodoo", "assets/tiles/desolace/props/", 22, 84, 10, "core"), ("ds_badland_hoodoo", "assets/tiles/desolace/props/", 98, 40, 10, "core"),
           ("tb_home_adobe_1", H2_BLD, 86, 109, 7, "core"), ("tb_home_adobe_3", H2_BLD, 34, 82, 8, "core"), ("sk_blossom_tree", "assets/tiles/sky/props/", 118, 30, 6, "core"), ("sn_clay_vessel", H2_SN, 88, 116, 2, "core"), ("sn_drying_rack", H2_SN, 66, 106, 3, "core")],
)
# EIGHTEEN FLOORS DOWN. Derinkuyu, under the same rock: a town for twenty thousand people, with wells, and stables, and a wine press, and round stone doors that only shut from the inside. THE ROOT: it goes down and it
# forks, and every fork's got a room on the end of it, and no two go the same way.
SPECS["Eighteen Floors Down"] = dict(
    slug="eighteen_floors", W=152, H=140, region="The Red Lagoon", seed=1421,
    desc="It's a kitchen. There's soot on the ceiling, and a hole for the smoke. Past that there's a stable, with a trough cut out of the wall, and past that there's a stair, and it goes down to another kitchen. There's a round stone as tall as you are in a slot by the door. It rolls shut from this side.",
    mode="canyon", shore_w=1.0,
    lakes=[(128, 58, 5, 4, 0), (24, 62, 4, 3, 0)], rivers=[], flats=[],
    open=[(76, 124, 14, 9, 0), (40, 108, 15, 9, 8), (116, 106, 16, 10, -10), (26, 66, 15, 10, 0), (76, 78, 17, 11, 0), (124, 62, 15, 11, 12), (44, 26, 17, 11, -8), (106, 24, 20, 13, 6)],
    outline=[],
    passes=[([(76, 139), (76, 124)], 9), (_bent([(76, 124), (58, 116), (40, 108)]), 8), (_bent([(76, 124), (96, 118), (116, 106)]), 8), (_bent([(40, 108), (30, 90), (26, 66)]), 8), (_bent([(40, 106), (60, 94), (76, 78)]), 8), (_bent([(116, 106), (128, 84), (124, 62)]), 8), (_bent([(114, 104), (98, 90), (80, 78)]), 7), (_bent([(26, 66), (30, 46), (44, 26)]), 8), (_bent([(76, 78), (84, 54), (104, 28)]), 9), (_bent([(124, 62), (122, 44), (108, 26)]), 8), ([(44, 26), (74, 16), (104, 22)], 7)],
    rocks=[(76, 74, 2.4, 2.4), (106, 22, 2.6, 2.6), (44, 28, 2.2, 2.2), (116, 106, 2.2, 2.2)],
    rock_lines=[], roads=[], portal=(76, 138),
    giver=("hz_eighteen_eleni", (84, 126)),
    subzones=[("Eighteen Floors Down", 0, 0, 152, 140), ("The First Kitchen", 58, 112, 38, 24), ("The Stables", 22, 96, 36, 24), ("The Wine Press", 98, 94, 38, 26), ("The Schoolroom", 8, 52, 38, 30), ("The Crossways", 56, 64, 40, 28), ("The Well", 106, 48, 38, 30), ("The Chapel", 24, 12, 42, 28), ("The Eighteenth Floor", 82, 8, 46, 32)],
    materials={"land": ("southern_needles/materials/sn_stone_terrace", "southern_needles/materials/sn_sandstone_pale"), "straw": ("southern_needles/materials/sn_straw", None), "paved": ("shimmering_flats/materials/tan_flagstone_buried", None), "carved": ("shimmering_flats/materials/tan_paving_carved", None),
               "water_s": ("feralas/ground/fe_river_shallow", None), "water_d": ("feralas/ground/fe_river_deep", None), "rock": ("southern_needles/materials/sn_layered_stone", "southern_needles/materials/sn_sandstone_pale")},
    regions={"straw": [(40, 108, 12, 7)], "paved": [(76, 78, 13, 8), (76, 124, 10, 6)], "carved": [(106, 24, 14, 9), (44, 26, 11, 7)]},
    tint=(0.98, 0.94, 0.88), dark=0.17,
    scatter=[("sn_clay_vessel", H2_SN, 2, "core", 12, "edge", 1422, 9), ("gs_lantern_post", "assets/buildings/", 4, "core", 9, "edge", 1423, 14), ("ip_barrel_stack", "assets/props/interiors/", 3, "core", 6, "edge", 1424, 16)],
    props=[("sn_water_trough", H2_SN, 34, 104, 3, "core"), ("sn_water_trough", H2_SN, 46, 112, 3, "core"), ("ip_bench", "assets/props/interiors/", 22, 62, 3, "core"), ("ip_bench", "assets/props/interiors/", 30, 62, 3, "core"), ("ip_bench", "assets/props/interiors/", 22, 70, 3, "core"), ("ip_bench", "assets/props/interiors/", 30, 70, 3, "core"),
           ("campfire_ring", "assets/tiles/burning_blade_coven/props/", 70, 122, 2, "core"), ("ek_millstone_shelter", H2_BLD, 114, 98, 6, "core")],
)


PORTALS = {n: s["portal"] for n, s in SPECS.items()}

#: hidden zones whose door is not a room in a wall but stands on a secret island
#: (tools/build_secrets.BAKED_ISLANDS): the island's map and its centre as BAKED_ISLANDS gives it
ISLAND_DOORS = {"The Saltgrave": ("Arathi East", (151, 10)),
                "The Tanglewood Shoals": ("Echo Isles", (23, 9))}

#: hidden zones whose door is placed by hand on an open map, behind a picture the map stands there for: zone ->
#: (parent, door tile). The Lowfold's is behind the toppled watchtower at the Chainwalk's far end.
EXTRA_DOORS = {"The Lowfold": ("The Shattered Reaches", (22, 167)),
               # the 1-24 sky's (29 Nov 2026): each behind a cover at the end of something (the parent's HIDDEN_DOOR)
               "The Amber Run": ("The Gilded Canopy", (54, 165)), "The Splitlight": ("The South Shardcut", (9, 17)),
               "The Coil": ("The Lenswold", (57, 174)), "The Hedgewild": ("The Crownlands", (67, 238)),
               # Winterspring's (4 Dec 2026): each behind a lone stone at the end of a track that goes nowhere else
               "The Hollow Fangs": ("Winterspring West", (84, 156)), "The Singing Ice": ("Winterspring North", (104, 55)),
               # the Wetlands' (8 Dec 2026): behind the sinking tree at the end of the deeps
               "The Rougarou's Run": ("Wetlands South", (14, 160)),
               # the Badlands' (8 Dec 2026)
               "The Grand Stair": ("Badlands North", (190, 152)),
               # the Searing Gorge's (8 Dec 2026)
               "The Hidden Folk's Field": ("The Gorge Rim", (8, 104)),
               # the Burning Steppes' (8 Dec 2026)
               "The Flaming Cliffs": ("The West Steppes", (8, 8))}


#: hidden zones whose door is placed by hand in a skull zone's layout: zone -> (parent, door tile)
def placed_doors():
    out = dict(EXTRA_DOORS)
    for name, spec in SPECS.items():
        if spec.get("great_tree") and spec.get("tree_leads_to"):
            pname, pdir, cx, by, h = spec["great_tree"]
            out[spec["tree_leads_to"]] = (name, (cx, by - 6))
    return out

#: quest givers: npc id -> (zone, x, y)
GIVERS = {s["giver"][0]: (n, *s["giver"][1]) for n, s in SPECS.items()}


def generate_all():
    out = {}
    for name, spec in SPECS.items():
        z = build_zone(name)
        register_baked(z, BAKED.format(spec["slug"]))
        out[name] = z
    return out


# THE SEA'S HIDDEN MAPS (10 Dec 2026): built as sea maps (tools/handbuilt_sea_<key>.py, the underwater look), generated by
# world/zone_generator like the sea's other maps, and registered here so the door, the giver and the way out are found the
# same way as every other skull zone's. Their doors are cut by tools/build_sea_secrets.py.
SEA_HIDDEN = {"The White Reef": "white_reef", "The Bakunawa's Cradle": "bakunawa_cradle", "Ryugu's Ruin": "ryugu_ruin",
              "The Taniwha's Deep": "taniwha_deep", "The Challenger Deep": "challenger_deep"}


def _sea_hidden():
    import importlib
    for name, key in SEA_HIDDEN.items():
        m = importlib.import_module(f"tools.handbuilt_sea_{key}")
        PORTALS[name] = m.EXIT
        for gid, xy in m.NPC_POSITIONS.items():
            GIVERS[gid] = (name, *xy)


_sea_hidden()
