"""
Hand-built Anchorhold (120x100): the Shattered Reaches' refugee camp, 6-11 (Kyle's town rule: one town per open map, on
its own map, as the hub; docs/shattered_reaches_brief.md). Kyle, 28 Nov 2026: "Refugee camp", "Rescue crews".

Anchorhold grew round Fort Tamsin, the white fort the Ascendancy's garrison left when it was called back to the capital.
Half the keep's tower is gone and the outer wall is breached in the south, and inside it the rescue crews have built a
camp for everyone the Breaking has put out of a home: longhouses of salvaged marble and plank, washing lines, cook
fires, a rescue post with a stretcher rack outside, and the salvage yard where what's brought back from the fallen
islands is sorted and sold. Warden Odile Vance runs it from the keep, with crews half Aetherian and half Earthborn
volunteers. It's the route's first flight point: a skiff perch on the north edge.

ORIENTATION FOLLOWS THE OVERWORLD. On the Shattered Reaches the camp's gate is on the Holdfast's north side, so you come
in at the camp's SOUTH edge, through the breach in Fort Tamsin's outer wall.

    the gate (60,97), south <- the Holdfast on the Shattered Reaches (62,52)
    the Breach ........... where you come in, through the gap in the outer wall
    the Muster Green ..... the middle: the names of the lost, the camp's notice board, the cook fire
    Fort Tamsin .......... north: the damaged keep, the warden's rooms
    the Muster Yard ...... north-east: the trainers, the dummies, what's left of the garrison
    the Skiff Perch ...... north-west: the flight point over the drop
    the Longhouses ....... west: where the people of the fallen islands sleep
    the Rescue Post ...... south-west: the medics, the stretchers, Hugo's lean-to against the wall
    the Lamplit Hall ..... centre-west: the emergency hall, the camp's inn and mail
    the Salvage Yard ..... east: the forge, the stores, the stalls and the strongroom

HARD CONTRACTS (world/portal_manager.py)
  portal   (60,97) <-> The Shattered Reaches (62,52): arrive (60,94) coming in, (62,55) going out
  NPC ids  ah_*: written by tools/build_shattered_reaches_people.py from NPC_POSITIONS
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob as _wob_lens

BAKED_DIR = "assets/tiles/sky/baked_anchorhold"
NAME = "Anchorhold"
W, H = 120, 100
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"

PORTALS = {(60, 97): "The Shattered Reaches"}
ARRIVALS = [(60, 94)]
LATER_PORTALS = {}
START = (60, 94)

#: the fort's island, ragged in the north-east where a piece of it went in the Breaking
ISLAND = [(10, 30), (18, 16), (34, 9), (52, 6), (68, 8), (82, 6), (96, 14), (104, 22), (100, 34), (110, 44),
          (112, 60), (104, 74), (90, 84), (72, 88), (60, 86), (46, 89), (30, 84), (18, 76), (10, 64), (14, 52),
          (7, 42)]
BRIDGES = [([(60, 100), (60, 86)], 3.0)]       # the ramp up through the breach

SKY = {"far": "sky_far_day", "parallax": 0.4, "drift": 7.0, "wisps": 0.75, "sun": 0.22, "far_tiles": 10,
       "underside": 6.0}


def _wob(gx, gy):
    return 0.7 * _wob_lens(gx, gy)


def bridge_mask(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = np.full(np.shape(gx), 99.0)
    for pts, hw in BRIDGES:
        out = np.minimum(out, _seg_dist(gx, gy, pts) - hw)
    return out


def sea(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = np.minimum(_poly(gx, gy, ISLAND) + _wob(gx, gy), bridge_mask(gx, gy))
    edge = np.maximum.reduce([2.0 - gx, gx - (W - 3.0), 2.0 - gy, gy - (H + 1.0)])
    return np.maximum(land, edge * 3.0)


def plaza_field(P, wp):
    from tools.bake_ashenvale import smoothstep
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy)))


ISLETS = []
#: the fort's old cistern, cracked and half full of rain
LAKES = {"pools": [(84, 44, 3, 2, 0.2, 0.6)]}
DEEP_SHRINK = {"pools": 9.0}
RIVERS = []
FORDS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(60, 52, 10, 7)]
CORRUPT_PATCHES = []
#: the camp's trodden ground: mud round the longhouses and the cook fire, rubble where the keep's tower came down
BURNED_PATCHES = [(70, 18, 6, 3)]
BLUEBELL_PATCHES = [(24, 56, 5, 3), (90, 66, 4, 3)]
#: the fort's old stone: the breach, the green, the keep's court, the yard, the salvage yard's floor
PAVED_PATCHES = [(60, 82, 7, 4), (60, 52, 10, 7), (60, 24, 10, 5), (86, 26, 9, 5), (86, 64, 12, 7), (34, 40, 6, 4)]
LUSH = 0.0
GRADE = None
DROP = None
GAPS = [("ell", 60, 94, 4, 3), ("ell", 60, 52, 8, 5)]

#: the camp's lanes: up through the breach to the green, round it, and out to every quarter
ROADS = {
    "gate":     ([(60, 94), (60, 82), (60, 62)], 3.2),
    "ring_w":   ([(60, 62), (48, 58), (44, 48), (50, 38), (60, 36)], 2.8),
    "ring_e":   ([(60, 62), (72, 58), (76, 48), (70, 38), (60, 36)], 2.8),
    "keep":     ([(60, 36), (60, 28)], 3.0),
    "west":     ([(44, 48), (30, 50), (18, 52)], 2.6),
    "east":     ([(76, 48), (90, 50), (102, 52)], 2.8),
    "rescue":   ([(48, 58), (36, 66), (28, 74)], 2.4),
    "salvage":  ([(72, 58), (82, 66), (90, 72)], 2.8),
    "yard":     ([(70, 38), (80, 30), (88, 26)], 2.4),
    "perch":    ([(50, 38), (38, 26), (26, 20)], 2.4),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: Anchorhold's people (tools/build_shattered_reaches_people.py writes their records)
NPC_POSITIONS = {
    # the Breach
    "ah_gate_crew":      (56, 84),     # townsfolk: a rescue crewman on the breach
    # Fort Tamsin
    "ah_odile":          (64, 32),     # Warden Odile Vance, who runs the camp
    "ah_lysander":       (52, 30),     # Surveyor Lysander Crane, of the Quiet Lens, who reads the anchors
    # the Muster Green
    "ah_mabryn":         (54, 56),     # Elder Mabryn Hollis, who speaks for Lowmere's survivors
    # the Muster Yard
    "ah_fenwick":        (84, 32),     # Sergeant Ivo Fenwick, the one soldier who stayed
    "ct_anchorhold":     (94, 28),     # the class trainer
    # the Rescue Post
    "ah_corra":          (34, 70),     # Medic Corra Moss, an Earthborn volunteer
    # the Salvage Yard
    "ah_dex":            (80, 64),     # Salvage-Master Dex Rourke, an Earthborn who runs the yard
    "ah_provisioner":    (70, 74),     # food and drink
    "ah_trader":         (90, 74),     # goods
    "ah_banker":         (100, 62),    # the strongroom
    "pt_anchor_forge":   (76, 70),     # mining and blacksmithing
    "pt_anchor_cloth":   (96, 70),     # tailoring, leatherworking and skinning
    # the Longhouses
    "pt_anchor_herbs":   (22, 46),     # herbalism and alchemy
    # the Lamplit Hall
    "ah_innkeeper":      (36, 42),     # the inn
    "mailbox_ah_innkeeper": (42, 44),
    "pt_anchor_hearth":  (30, 38),     # cooking and fishing
    # the Skiff Perch
    "ah_skiffmaster":    (24, 24),     # the flight point
}
#: Hugo Lindqvist's lean-to against the wall by the rescue post (Sheet 8's tank, 8)
RECRUIT_SPOTS = {"hugo_lindqvist": (24, 66)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
#: the districts (later registrations win on overlap). The townsfolk live in these (tools/townsfolk/anchorhold.py).
SUBZONES = [
    ("Anchorhold", 0, 0, W, H, None),
    ("The Longhouses", 6, 36, 30, 26, None),
    ("The Skiff Perch", 10, 8, 30, 22, None),
    ("Fort Tamsin", 40, 8, 36, 28, None),
    ("The Muster Yard", 74, 12, 32, 26, None),
    ("The Lamplit Hall", 26, 34, 18, 16, None),
    ("The Muster Green", 42, 38, 36, 28, None),
    ("The Rescue Post", 10, 60, 36, 28, None),
    ("The Salvage Yard", 68, 50, 44, 34, None),
    ("The Breach", 46, 76, 28, 24, None),
]


def drop_mask(L=None):
    ys, xs = np.mgrid[0:H, 0:W]
    return sea(xs + 0.5, ys + 0.5) > 0


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The refugee camp round Fort Tamsin, the white fort the garrison left: longhouses of "
                             "salvage, a rescue post, a salvage yard, and everyone the Breaking put out of a home.",
                             "Caelora - The Shattered Reaches", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    E.seal_unreachable(L, START)
    E.register_subzones(L, SUBZONES)
    L.z.is_town = True          # a town: safe, no gathering
    return L


def dress(L):
    def B(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=BLD, **kw)

    def C(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=CSP, **kw)

    def S(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 2)
        return L.prop(n, x, y, h, path_dir=SKP, **kw)

    # ---- the Breach: the broken outer wall either side of the ramp, the lamp the crews keep lit, the notice post
    B("ae_wall_tower", 48, 86, 7)
    B("ae_wall_tower", 72, 86, 7)
    C("cs_salvaged_blocks", 52, 82, 3)
    C("cs_salvaged_blocks", 68, 82, 3)
    C("cs_lamp_sign", 64, 84, 4)
    C("cs_signpost", 66, 78, 3)
    # ---- the Muster Green: the names of the lost, the camp board, the big cook fire, benches
    C("cs_name_memorial", 60, 50, 5)
    C("cs_note_board", 50, 52, 3)
    C("cs_camp_kettle", 68, 54, 2)
    C("cs_mismatched_chairs", 70, 48, 3, solid=False)
    C("cs_keepsake_memorial", 52, 44, 3)
    C("cs_crystal_lantern", 46, 60, 4)
    C("cs_crystal_lantern", 74, 60, 4)
    # ---- Fort Tamsin: the damaged keep, the garrison's torn standards, the warden's map table
    B("cs_damaged_keep", 60, 22, 12)
    C("cs_torn_standard", 48, 26, 4)
    C("cs_torn_standard", 72, 26, 4)
    C("cs_notetaking_desk", 56, 32, 3)
    C("cs_measuring_post", 46, 32, 4)
    C("cs_heaved_slab", 72, 16, 3)
    # ---- the Muster Yard: the trainers' hall, the dummies, the armour pile, the last of the garrison's racks
    B("cs_trainers_hall", 92, 20, 9)
    C("cs_cadet_dummy", 80, 26, 3)
    C("cs_cadet_dummy", 84, 34, 3)
    C("cs_armour_pile", 100, 30, 3)
    C("cs_cadet_armour", 76, 34, 3)
    # ---- the Skiff Perch: the lookout over the drop, the skiff's mooring, a lamp
    B("cs_edge_lookout", 18, 18, 9)
    C("cs_chain_anchor", 30, 18, 4)
    C("cs_crystal_lantern", 30, 26, 4)
    # ---- the Lamplit Hall: the emergency hall as the camp's inn, its sign, the barrel and the tables
    B("cs_emergency_hall", 34, 36, 9)
    C("cs_inn_signpost", 44, 40, 4)
    C("cs_cider_barrel", 26, 40, 2)
    # ---- the Longhouses: salvage longhouses, the washing lines, the trunks the survivors carried out
    B("cs_refugee_longhouse", 18, 44, 8)
    B("cs_refugee_longhouse", 22, 56, 8)
    B("cs_patched_cottage", 12, 34, 7)
    C("cs_washing_line", 30, 50, 3)
    C("cs_washing_line", 14, 62, 3)
    C("cs_trunk_stack", 30, 58, 3)
    C("cs_camp_kettle", 10, 52, 2)
    # ---- the Rescue Post: the post, the stretcher racks, the medics' tent, Hugo's lean-to against the wall
    B("cs_rescue_post", 34, 74, 7)
    C("cs_patched_shelter", 44, 78, 4)
    C("cs_collapsed_leanto", 20, 70, 3)
    C("cs_herb_stall", 42, 68, 3)
    C("cs_fallen_railing", 16, 76, 3)
    # ---- the Salvage Yard: the workshop and forge, the store, the strongroom, the salvage heaps and the stalls
    B("cs_salvage_workshop", 78, 62, 8)
    B("cs_patched_cottage", 92, 64, 7)
    B("cs_town_vault", 102, 56, 7)
    C("cs_salvage_pile", 86, 76, 3)
    C("cs_salvage_pile", 98, 78, 3)
    C("cs_overturned_cart", 70, 80, 3)
    C("cs_crystal_stall", 84, 70, 3)
    C("cs_fruit_stall", 66, 70, 3)
    C("cs_tea_kiosk", 104, 70, 3)
    C("cs_storm_rod", 106, 46, 4)
    # ---- the camp spills everywhere the fort has room: more longhouses and shelters, tents pitched on the green's
    #      edges, salvage heaped against the walls
    B("cs_refugee_longhouse", 98, 40, 8)
    B("cs_refugee_longhouse", 78, 8, 8)
    B("cs_patched_cottage", 40, 14, 7)
    for (x, y) in [(28, 64), (48, 70), (14, 46), (88, 54), (98, 86), (80, 86), (36, 84), (44, 22), (102, 74)]:
        C("cs_patched_shelter", x, y, 4)
    for (x, y) in [(66, 44), (54, 66), (24, 82), (90, 44)]:
        C("cs_collapsed_leanto", x, y, 3)
    for (x, y) in [(36, 56), (74, 66), (94, 36), (16, 28)]:
        C("cs_trunk_stack", x, y, 3)
    C("cs_washing_line", 78, 46, 3)
    C("cs_washing_line", 46, 74, 3)
    C("cs_camp_kettle", 92, 82, 2)
    C("cs_camp_kettle", 26, 74, 2)
    C("cs_chain_pile", 104, 64, 3)
    S("sk_silver_tree", 44, 64, 6)
    S("sk_silver_tree", 86, 42, 6)
    C("cs_wind_pine", 24, 30, 5)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


SCREEN_LIGHT = {"layer": "light_overcast", "strength": 0.18, "breathe": 0.12}
SCREEN_PARTICLES = {"sprites": ["p_leaf_grey", "p_dust_mote"], "count": 6, "size": 0.45, "fall": 12, "wind": 30,
                    "sway": 18, "spin": 50}


def generate_anchorhold():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
