"""
Hand-built West Azshara (200x200), levels 52-55: the autumn forest where Azshara meets Ashenvale and Orgrimmar
(docs/azshara_brief.md).

Kyle, 17 Nov 2026: Azshara is three maps (West 52-55, Central 54-57, the East coast 56-59) with "a frontier twist":
Zin-Azshari is rising out of the sea. West is where you arrive, and it's still Classic's Azshara here, red and gold
autumn forest full of Highborne ruins, with the sea a long way east. It holds the zone's two hubs, each its own map:
Talrendis Landing (the orc and blood elf salvage camp) on the point in the south-west, and Timbermaw Hold (the
furbolgs' caldera city) up the Ursolan pass in the northern mountains.

THE QUEEN'S GARDEN (redrawn 23 Dec 2026). All of it was a garden. Azshara had the forest laid out from one spot, the
monument in the middle: seven dead straight avenues of gold trees going out from it as far as you can see, clipped red
hedges between them, and an eight-pointed star of water round the lot, a quarter of a mile from point to point. It's had
ten thousand years to go wild and it had. Then the Integration came through and it all went back into its beds. The hedges
are cut every morning. Nobody's seen who does it.

    Ashenvale road ...... west edge (4,104): from Ashenvale East
    Talrendis Point ..... the south-west: the lake, and the Landing's gate (40,150)
    Ravencrest Monument . the crossroads (100,104): a broken Highborne monument where the roads meet
    Ursolan ............. the northern mountains: the pass up to Timbermaw Hold's gate (62,4)
    Shadowsong Shrine ... the north-east: a night elf moon shrine, its priestesses long dead and not all gone
    Haldarr Encampment .. the south-east: the satyrs' camp, and their den's mouth (166,154)
    The Sundering Mere .. the lake in the south-east the river runs into
    Valormok ............ on the Orgrimmar road: a Horde waystation the satyrs burned
    Orgrimmar road ...... south edge (120,196): down to Orgrimmar's north gate
    East road ........... east edge (196,96): on into Central Azshara

THE ART is Kyle's Azshara sheets (docs/archive/azshara_art_prompts.md, 17 Nov 2026): tools/bake_ashenvale.py azshara_west
paints the ground from sheet 1 (AZSHARA_SHEET), and the trees, ruins and salvage are sheet 2's.

HARD CONTRACTS (world/portal_manager.py)
  portals  Ashenvale East (4,104) <-> its east road (215,102); Orgrimmar (120,196) <-> its north gate (134,1);
           Talrendis Landing (40,150) <-> its gate (30,1); Timbermaw Hold (62,4) <-> its south gate (120,198);
           Central Azshara (196,96) <-> its west road (4,96); Haldarr Den (166,154) <-> its way out (48,97)
"""
import math
import numpy as np

from tools import ashenvale_engine as E
from tools.zone_shapes import Shapes, ZoneSpec, dress_module, thin
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

BAKED_DIR = "assets/tiles/azshara/baked_west"
AZP = "assets/tiles/azshara/props/"      # Kyle's Azshara props sheet (docs/archive/azshara_art_prompts.md sheet 2)
W, H = 200, 200

PORTALS = {(4, 104): "Ashenvale East", (120, 196): "Orgrimmar", (40, 150): "Talrendis Landing",
           (62, 4): "Timbermaw Hold", (196, 96): "Central Azshara", (166, 154): "Haldarr Den"}
ARRIVALS = [(6, 104), (120, 194), (40, 148), (62, 7), (194, 96), (166, 152)]
#: the doors whose maps come next; their clearings, roads and gaps are already cut
LATER_PORTALS = {}
START = (100, 106)     # the crossroads: everything must be reachable from here

ROADS = {   # the avenues: every one of them ruled from the monument
    "ashenvale": ([(4, 104), (100, 104)], 3.6),
    "orgrimmar": ([(100, 104), (120, 197)], 3.6),
    "east":      ([(100, 104), (196, 96)], 3.6),
    "ursolan":   ([(100, 104), (62, 14), (62, 4)], 3.4),
    "talrendis": ([(100, 104), (40, 150)], 3.2),
    "shrine":    ([(100, 104), (156, 64)], 3.0),
    "haldarr":   ([(100, 104), (166, 154)], 3.0),
}

RIVERS = [   # (pts, half-width shallow, half-width deep): out of the Ursolan snows into the star, and out of it into the Sundering Mere
    ([(140, 0), (137, 20), (134, 40), (136, 58)], 3.2, 1.4), ([(142, 148), (147, 156), (150, 166)], 3.2, 1.4),
]
FORDS = []

LAKES = {
    "talrendis": [(22, 164, 12, 9, 0, 0.7)],
    "mere": [(152, 176, 14, 9, 0, 1.3)],
    "tarns": [(176, 60, 4, 3, 0, 0.4)],
}
DEEP_SHRINK = {"talrendis": 3.0, "mere": 3.0, "tarns": 1.8}
MOON_POOLS = [(156, 60, 5)]        # the Shadowsong moonwell paints silver

S = Shapes(W, H, 83)
HUB = (100, 104)


def _star(outer, inner, turn=0.0):
    """An eight-pointed star round the monument."""
    return S.poly([(HUB[0] + r * math.cos(math.radians(turn + k * 22.5)), HUB[1] + r * math.sin(math.radians(turn + k * 22.5))) for k in range(16) for r in ((outer, inner)[k % 2],)], 0.12, seed=1)


AVENUES = S.many([S.stroke(ROADS[k][0], 11.0, smooth=False) for k in ROADS])
STAR = _star(63, 45)
CANAL = STAR - _star(55.5, 38.5) - S.many([S.stroke(ROADS[k][0], 6.6, smooth=False) for k in ROADS]) - S.ell(157, 62, 13, 10)
#: the clipped hedges: two more stars inside the first, broken for the avenues and once or twice between them
_DOORS = S.many([S.stroke([HUB, (HUB[0] + 60 * math.cos(math.radians(a)), HUB[1] + 60 * math.sin(math.radians(a)))], 5.5, smooth=False) for a in (22, 112, 205, 272, 318)])
HEDGES = S.many([_star(47, 31) - _star(42.5, 26.8), _star(29.5, 19.5) - _star(25.5, 15.8)]) - AVENUES - _DOORS
BED_IN = _star(41.5, 26) - _star(30.5, 20.5) - AVENUES
BED_OUT = _star(54, 37.5) - _star(48, 32) - AVENUES
#: the gold trees, planted in two rows down every avenue
ROWS = []
for _k, (_pts, _w) in ROADS.items():
    (_ax, _ay), (_bx, _by) = HUB, (_pts[1] if _k != "ashenvale" else _pts[0])
    _n = math.hypot(_bx - _ax, _by - _ay)
    _ux, _uy = (_bx - _ax) / _n, (_by - _ay) / _n
    ROWS += [(_ax + _ux * d - _uy * 7.2 * sd, _ay + _uy * d + _ux * 7.2 * sd) for d in range(26, int(_n) - 7, 9) for sd in (-1, 1)]

# ---- rock: the Ursolan mountains across the north, crags along the east
MESAS = [(182, 126, 7, 9, 0), (186, 180, 8, 8, 0)]
RIDGES = [([(150, 40), (162, 48), (168, 40)], 2.4)]
PEAKS = S.many([S.poly([(-20, -20), (55, -20), (54, 16), (50, 30), (40, 44), (28, 48), (18, 60), (-20, 62)], 2.6, seed=2), S.poly([(69, -20), (128, -20), (126, 14), (116, 30), (104, 34), (92, 26), (80, 28), (74, 16)], 2.6, seed=3),
                S.poly([(146, -20), (220, -20), (220, 78), (194, 74), (188, 56), (176, 44), (162, 40), (152, 24)], 2.6, seed=4)])
# ---- woods (impassable autumn forest), all of it outside the star
WOODS = [(24, 78, 14, 11, 0, 1.0), (176, 136, 7, 6, 0, 2.0), (72, 166, 12, 8, 0, 0.6), (176, 184, 10, 8, 0, 1.4), (20, 192, 14, 6, 0, 0.4), (90, 186, 10, 7, 0, 2.2), (178, 76, 9, 6, 0, 0.9), (18, 126, 9, 7, 0, 2.6),
         (142, 190, 9, 6, 0, 1.7)]
BELTS = []
CLEARINGS = [   # carved back out of the woods
    (100, 104, 14, 10),         # the crossroads, Ravencrest Monument
    (40, 148, 10, 8),           # Talrendis Landing's gate
    (156, 64, 12, 9),           # Shadowsong Shrine
    (160, 152, 14, 10),         # Haldarr Encampment
    (62, 12, 8, 10),            # the Ursolan pass
    (20, 104, 12, 8),           # the Ashenvale road in
    (118, 170, 12, 9),          # Valormok
    (120, 190, 10, 8),          # the Orgrimmar road out
    (186, 96, 10, 8),           # the east road out
]
BLUEBELL_PATCHES = [(40, 148, 8, 6), (156, 64, 10, 7), (118, 170, 9, 6)]
CORRUPT_PATCHES = [(160, 152, 12, 8)]       # Haldarr: the satyrs' cursed ground
BURNED_PATCHES = [(118, 170, 7, 5)]         # Valormok, burned
LUSH = 1.0
GRADE = (1.30, 1.14)
PAVED_PATCHES = [(100, 104, 11, 9), (156, 64, 5, 4)]

GAPS = [
    ("ell", 4, 104, 8, 7), ("ell", 120, 196, 8, 7), ("ell", 196, 96, 8, 7), ("ell", 62, 6, 7, 8),
    ("ell", 40, 150, 7, 6), ("ell", 166, 154, 6, 5), ("ell", 100, 104, 9, 7), ("ell", 156, 64, 8, 6),
    ("ell", 160, 152, 9, 7),
]


SPEC = ZoneSpec("West Azshara", W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
                rim={"west": 5, "south": 6}, rock_rim={"north": 4, "east": 5}, gaps=GAPS, fords=FORDS, thicket=(0.70, 10.0, 2.3), rock=PEAKS, water=CANAL, water_deep=2.6, wood=HEDGES, clear=STAR.grow(2.0) - HEDGES)
dress_module(globals(), SPEC, sunk=[(CANAL, 1.2), (HEDGES, -1.6)], rock_h=2.6,
             ground=[("avenue", ("azshara/ground/az_paving_leaves.png", 0.82, 0.9), S.many([S.stroke(ROADS[k][0], 5.2, smooth=False) for k in ROADS]) + (STAR.grow(1.6) - STAR) + (_star(55.5, 38.5) - _star(54, 37)), 2.6, 0.5),
                     ("lawn", ("azshara/ground/az_grass_gold.png", 1.12), STAR - AVENUES, 1.1, 0.8), ("goldbed", ("azshara/ground/az_leaf_gold.png", 1.1), BED_IN, 1.7, 0.5), ("redbed", ("azshara/ground/az_leaf_floor.png", 1.05), BED_OUT, 1.7, 0.5)],
             floor=[("hedge", ("azshara/ground/az_crimson_brush.png", 1.15, 1.1), HEDGES)])

#: Most of Azshara's quests are given in its two hubs (Kyle's ~70%); the open-world people come with the quest pass.
#: Valormok's last grunt (tools/build_sunreach_conclave.py writes him; docs/azshara_quest_plan.md)

NPC_POSITIONS = {"az_valormok_grunt": (116, 172)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("Ursolan", 30, 4, 70, 40, None),
    ("Shadowsong Shrine", 136, 44, 40, 36, None),
    ("Ravencrest Monument", 82, 88, 38, 32, None),
    ("Talrendis Point", 4, 126, 52, 56, None),
    ("Haldarr Encampment", 140, 136, 44, 30, None),
    ("The Sundering Mere", 132, 164, 44, 30, None),
    ("Valormok", 100, 158, 36, 26, None),
]

TREES = {
    "big":   [(AZP + "az_autumn_tree.png", 10), (AZP + "az_gold_tree.png", 9), (AZP + "az_autumn_tree.png", 11)],
    "mid":   [(AZP + "az_gold_tree.png", 8), (AZP + "az_autumn_tree.png", 9), (AZP + "az_birch_trio.png", 8)],
    "small": [(AZP + "az_birch_trio.png", 7), (AZP + "az_gold_tree.png", 7)],
    "woods": [(AZP + "az_autumn_tree.png", 10), (AZP + "az_gold_tree.png", 9), (AZP + "az_autumn_tree.png", 11)],
}


def build_layout():
    AL = E.make_layout_class(SPEC, "West Azshara",
                             "Azshara's autumn forest, red and gold to the mountains, where the Highborne built and the "
                             "satyrs stayed. The Horde's salvage camp is on the point; the Timbermaw are up the pass.",
                             "Kalimdor - Azshara", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    E.build_free_mask(L, NPC_POSITIONS.values())
    for lm in L.z.landmarks:
        ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        L.free_mask[max(0, ay):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    for (x, y) in ROWS:                          # the avenues, planted
        if L.free_mask[int(y), int(x)]:
            L.prop("az_gold_tree", int(x), int(y), 9, path_dir=AZP, solid="core", nudge=0)
    thin(L, STAR.grow(2.0))                      # nothing's allowed to seed itself in the Queen's garden
    E.scatter_trees(L, TREES, seed=5201, spacing=5.6, grove_keep=0.86)
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


def sprinkle(L):
    """Ground clutter, a little: ferns and logs in the forest, rocks everywhere."""
    import random
    rnd = random.Random(5203)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    ferns = logs = rocks = 0
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        if ferns < 20 and r < 0.012:
            if L.prop("az_crimson_bush", x, y, 3, path_dir=AZP, solid=False, nudge=0):
                ferns += 1
        elif logs < 20 and r < 0.042:
            if L.prop("az_autumn_log", x, y, 3, path_dir=AZP, solid=False, nudge=0):
                logs += 1
        elif rocks < 26 and r < 0.052:
            if L.prop("az_lichen_boulder", x, y, 4, path_dir=AZP, solid=False, nudge=0):
                rocks += 1
    L.clutter = (ferns, logs, rocks)


CHEST_SPOTS = [
    (30, 120), (64, 96), (88, 140), (132, 118), (176, 104), (170, 62), (124, 64), (84, 58), (40, 92),
    (24, 184), (100, 186), (176, 168), (152, 34),
]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


def dress(L):
    P = L.prop
    A = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=E.AP, **kw)        # noqa: E731
    X = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=E.XP, **kw)        # noqa: E731
    F = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir="assets/tiles/felwood/props/", **kw)  # noqa: E731
    B = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir="assets/buildings/", **kw)           # noqa: E731
    D = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir="assets/tiles/dungeon_props/", **kw)  # noqa: E731
    Z = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=AZP, **kw)                          # noqa: E731

    # ---- the roads in: signposts
    P("br_signpost", 14, 100, 5)
    P("br_signpost", 124, 188, 5)
    P("br_signpost", 106, 98, 5)
    # ---- Ravencrest Monument: the broken Highborne monument at the crossroads
    Z("az_noble_statue", 96, 100, 8, solid="core")
    Z("az_broken_spire", 108, 96, 11, solid="core")
    Z("az_toppled_column", 92, 112, 5, solid="core")
    Z("az_moon_arch", 100, 94, 8, solid="core")
    # ...and the salvage crews' first dig beside it
    Z("az_dig_scaffold", 112, 112, 6, solid="core")
    Z("az_relic_crate", 116, 108, 3, solid="core")
    Z("az_survey_stakes", 88, 104, 4, solid="core")
    # ---- Talrendis Point: the Landing's gate, on the point by the lake
    B("tl_gatehouse", 40, 152, 8, solid=False, road_ok=True)
    P("br_signpost", 44, 140, 4)
    # ---- Ursolan: the pass up to the Hold, between two Timbermaw totems
    F("fw_timbermaw_totem", 56, 12, 7, solid="core")
    F("fw_timbermaw_totem", 68, 12, 7, solid="core")
    A("furbolg_totem", 66, 36, 5, solid="core")
    B("tm_totem_gate", 62, 9, 8, solid=False, road_ok=True)     # the Hold's gate at the top of the pass
    # ---- Shadowsong Shrine: a night elf moon shrine on the hill
    B("fw_moonwell_shrine", 156, 58, 10, solid="core")
    A("ash_moon_rune_stone", 148, 66, 6, solid="core")
    A("ash_moon_sigil_stone", 164, 68, 5, solid="core")
    F("fw_fallen_statue", 162, 74, 6, solid="core")
    Z("az_leyline_node", 168, 78, 5, solid="core")
    Z("az_mana_tower", 172, 54, 10, solid="core")
    # ---- Haldarr Encampment: the satyrs' camp, and the den's mouth
    Z("az_satyr_totem", 152, 148, 6, solid="core")
    Z("az_fel_bonfire", 158, 150, 4, solid="core")
    Z("az_cursed_tree", 172, 144, 9, solid="core")
    A("furbolg_den_entrance", 166, 152, 7, solid=False, road_ok=True)
    X("ashx_skull_fence", 156, 158, 4, solid="core")
    X("ashx_satyr_weapon_rack", 150, 156, 4, solid="core")
    X("ashx_demon_skull_altar", 162, 144, 5, solid="core")
    # ---- Valormok: the Horde waystation the satyrs burned
    B("ek_burnt_cottage", 112, 166, 6, solid="core")
    P("br_signpost", 124, 164, 4)
    D("broken_column", 126, 174, 4, solid="core")
    # ---- the Sundering Mere and the river: a few Highborne stones in the shallows
    Z("az_toppled_column", 140, 170, 5, solid="core")
    Z("az_moon_arch", 30, 150, 7, solid="core")
    Z("az_ruin_wall", 28, 144, 5, solid="core")


def register_baked(zone):
    import os
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_azshara_west():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
