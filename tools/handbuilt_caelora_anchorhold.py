"""
Hand-built Anchorhold (132x92): the Shattered Reaches' refugee camp, 6-11 (Kyle's town rule: one town per open map, on
its own map, as the hub; docs/shattered_reaches_brief.md). Kyle, 28 Nov 2026: "Refugee camp", "Rescue crews", and "Try
to have variety. With town layout": Lumen Reach is a round island round a green with its streets running out like
spokes, so Anchorhold is built the opposite way, square and straight.

Anchorhold grew round Fort Tamsin, the white fort the Ascendancy's garrison left when it was called back to the capital:
a square curtain wall with a tower on every corner, until the Breaking. Now a few runs of the wall still stand,
one corner tower and the damaged keep, and the rest lies where it fell; the courtyard is the warden's. The camp
didn't fit inside, so it spilled out along the ledge in straight rows of longhouses and tents, and onto two broken
fragments of the island that the crews chained back on and bridged with planks: the Salvage Shelf in the east, where
what's brought back from the fallen islands is sorted and sold, and the Skiff Perch in the north-west, the route's
first flight point.

ORIENTATION FOLLOWS THE OVERWORLD. On the Shattered Reaches the camp's gate is on the Holdfast's north side, so you come
in at the camp's SOUTH edge, up the ramp through the Breach, and the main street runs straight north to the fort's gate.

    the gate (60,89), south <- the Holdfast on the Shattered Reaches (62,52)
    the Breach ........... the ramp up, and the street north to the fort's gate
    Fort Tamsin .......... the middle: what's left of the square fort, the damaged keep, the warden
    the Rows ............. west: the camp's straight rows of longhouses and tents, the survivors of the fallen islands
    the Rescue Post ...... south-west of the street: the medics and the stretchers
    the Lamplit Hall ..... south-east of the street: the emergency hall, the camp's inn and mail
    the Muster Yard ...... east of the fort: the trainers, the dummies, what's left of the garrison
    the Salvage Shelf .... a fragment off the east end, over a plank bridge: the forge, the stores, the strongroom
    the Skiff Perch ...... a fragment off the north-west, over a plank bridge: the flight point

HARD CONTRACTS (world/portal_manager.py)
  portal   (60,89) <-> The Shattered Reaches (62,52): arrive (60,86) coming in, (62,55) going out
  NPC ids  ah_*: written by tools/build_shattered_reaches_people.py from NPC_POSITIONS
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob as _wob_lens

BAKED_DIR = "assets/tiles/sky/baked_anchorhold"
NAME = "Anchorhold"
W, H = 132, 92
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"

PORTALS = {(60, 89): "The Shattered Reaches"}
ARRIVALS = [(60, 86)]
LATER_PORTALS = {}
START = (60, 86)

#: the ledge, long east to west, and the two fragments chained back onto it
LEDGE = [(20, 24), (38, 15), (64, 12), (90, 14), (104, 22), (107, 40), (104, 60), (96, 74), (80, 81), (60, 82),
         (42, 80), (26, 74), (16, 60), (13, 40)]
SALVAGE = [(112, 38), (124, 34), (130, 46), (129, 64), (117, 70), (110, 58)]
PERCH = [(3, 4), (15, 2), (21, 10), (15, 18), (4, 16)]
BRIDGES = [([(60, 92), (60, 80)], 3.0),            # the ramp up through the Breach
           ([(102, 54), (114, 52)], 2.2),          # the plank bridge to the Salvage Shelf
           ([(22, 26), (13, 13)], 1.8)]            # the plank bridge to the Skiff Perch

#: Fort Tamsin's footprint: x0, y0, x1, y1. Kyle, 28 Nov 2026: "Have them as remnants. Not a full Bastion...it still is
#: a refuge camp in a broken zone". Only these runs of its curtain are still standing; the rest came down in the
#: Breaking and lies where it fell. (axis, fixed, from, to)
FORT = (40, 18, 80, 46)
REMNANTS = [("x", 18, 42, 57),       # the north wall's west half
            ("y", 40, 18, 30),       # the west wall's top
            ("y", 80, 31, 44),       # the east wall's lower stretch
            ("x", 46, 67, 77)]       # a stub of the south wall

SKY = {"far": "sky_far_day", "parallax": 0.4, "drift": 7.0, "wisps": 0.75, "sun": 0.22, "far_tiles": 10,
       "underside": 6.0}


def _wob(gx, gy):
    return 0.6 * _wob_lens(gx, gy)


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
    rock = np.minimum.reduce([_poly(gx, gy, P) for P in (LEDGE, SALVAGE, PERCH)]) + _wob(gx, gy)
    land = np.minimum(rock, bridge_mask(gx, gy))
    edge = np.maximum.reduce([1.0 - gx, gx - (W - 2.0), 1.0 - gy, gy - (H + 1.0)])
    return np.maximum(land, edge * 3.0)


def plaza_field(P, wp):
    from tools.bake_ashenvale import smoothstep
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy)))


ISLETS = []
LAKES = {}
DEEP_SHRINK = {}
RIVERS = []
FORDS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(60, 32, 16, 10)]
CORRUPT_PATCHES = []
BURNED_PATCHES = [(70, 22, 5, 3), (70, 18, 10, 2), (40, 40, 2, 6), (52, 46, 6, 2), (80, 24, 2, 5)]   # where the keep's tower and the curtain came down
BLUEBELL_PATCHES = [(96, 44, 5, 3), (20, 46, 3, 2)]
#: the fort's courtyard, the street, the yard, the shelf's floor
PAVED_PATCHES = [(60, 32, 19, 13), (60, 64, 4, 16), (92, 30, 9, 7), (120, 52, 8, 12), (10, 10, 5, 5)]
LUSH = 0.0
GRADE = None
DROP = None
GAPS = [("ell", 60, 86, 4, 3)]

#: the camp's lanes, straight and square: the street north to the fort, the crossway east to west, and the Rows'
#: lanes up and down between the longhouses
ROADS = {
    "street":    ([(60, 86), (60, 47)], 3.0),
    "keep":      ([(60, 45), (60, 38)], 2.6),
    "crossway":  ([(16, 58), (104, 58)], 2.8),
    "shelf":     ([(104, 58), (108, 54), (118, 54), (122, 50)], 2.4),
    "rows_n":    ([(18, 40), (38, 40)], 2.2),
    "rows_s":    ([(18, 72), (40, 72)], 2.2),
    "lane_w":    ([(24, 30), (24, 74)], 2.2),
    "lane_e":    ([(34, 30), (34, 74)], 2.2),
    "yard":      ([(86, 58), (86, 28), (98, 28)], 2.4),
    "perch":     ([(24, 30), (20, 24), (12, 12)], 2.0),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: Anchorhold's people (tools/build_shattered_reaches_people.py writes their records)
NPC_POSITIONS = {
    "ah_envoy": (97, 51),  # the Horde envoy (29 Nov 2026)
    # the Breach
    "ah_gate_crew":      (57, 76),     # townsfolk: a rescue crewman on the ramp
    # Fort Tamsin
    "ah_odile":          (64, 40),     # Warden Odile Vance, who runs the camp, in the fort's courtyard
    "ah_lysander":       (50, 38),     # Surveyor Lysander Crane, of the Quiet Lens, who reads the anchors
    # the Rows
    "ah_mabryn":         (29, 46),     # Elder Mabryn Hollis, who speaks for Lowmere's survivors
    "pt_anchor_herbs":   (24, 62),     # herbalism and alchemy
    # the Rescue Post
    "ah_corra":          (46, 66),     # Medic Corra Moss, an Earthborn volunteer
    # the Lamplit Hall
    "ah_innkeeper":      (72, 66),     # the inn
    "mailbox_ah_innkeeper": (78, 66),
    "pt_anchor_hearth":  (68, 70),     # cooking and fishing
    # the Muster Yard
    "ah_fenwick":        (90, 34),     # Sergeant Ivo Fenwick, the one soldier who stayed
    "ct_anchorhold":     (96, 32),     # the class trainer
    # the Salvage Shelf
    "ah_dex":            (116, 46),    # Salvage-Master Dex Rourke, an Earthborn who runs the shelf
    "ah_provisioner":    (114, 60),    # food and drink
    "ah_trader":         (122, 60),    # goods
    "ah_banker":         (126, 50),    # the strongroom
    "pt_anchor_forge":   (118, 52),    # mining and blacksmithing
    "pt_anchor_cloth":   (124, 56),    # tailoring, leatherworking and skinning
    # the Skiff Perch
    "ah_skiffmaster":    (10, 10),     # the flight point
}
#: Hugo Lindqvist's lean-to against the fort's west wall (Sheet 8's tank, 8)
RECRUIT_SPOTS = {"hugo_lindqvist": (37, 50)}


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
    ("The Rows", 12, 26, 28, 52, None),
    ("The Rescue Post", 38, 60, 20, 22, None),
    ("The Lamplit Hall", 62, 60, 24, 22, None),
    ("The Breach", 54, 74, 12, 18, None),
    ("The Muster Yard", 82, 16, 24, 38, None),
    ("Fort Tamsin", 38, 14, 44, 34, None),
    ("The Salvage Shelf", 108, 32, 24, 40, None),
    ("The Skiff Perch", 0, 0, 22, 20, None),
]


def drop_mask(L=None):
    ys, xs = np.mgrid[0:H, 0:W]
    return sea(xs + 0.5, ys + 0.5) > 0


def open_the_drop(L):
    z = L.z
    for y, x in zip(*np.nonzero(drop_mask(L))):
        z.set_tile(int(x), int(y), "grass", "base")
        z.set_tile(int(x), int(y), "cliff", "collision")


def _remnant_tiles():
    out = []
    for axis, fixed, a, b in REMNANTS:
        out += [(v, fixed) if axis == "x" else (fixed, v) for v in range(a, b + 1)]
    return out


def raise_the_curtain(L):
    """What's left of Fort Tamsin's wall is solid along its line; everywhere it fell you walk straight in."""
    for (x, y) in _remnant_tiles():
        L.z.set_tile(x, y, "cliff", "collision")


def curtain_art(L):
    """What's left of the curtain, drawn in the Ascendancy's own wall pieces (Kyle's AB5, the Bastions' curtain), white
    stone and blue banners: it was their garrison's fort. Only the standing runs and one corner tower; the fallen
    stretches are rubble (dress). Pieces are scaled to the Bastions' wall."""
    from PIL import Image
    S = 11 / 136
    FACE = 138
    pieces = []
    x0, y0, x1, y1 = FORT

    def size(name):
        return Image.open(f"{BLD}{name}.png").size

    def centred(name, cx, cy, h):
        iw, ih = size(name)
        w = max(1, round(h * iw / ih))
        h = max(1, round(h))
        pieces.append((cy + h / 2, name, int(round(cx - w / 2)), int(round(cy - h / 2)), w, h))

    def based(name, x, y, h, late=0.0):
        iw, ih = size(name)
        w = max(1, round(h * iw / ih))
        pieces.append((y + late, name, int(round(x - w / 2)), int(y - h + 1), w, h))

    def run(a, b, names, along_y):
        iw, ih = size(names[0])
        span = abs(b[1] - a[1]) if along_y else abs(b[0] - a[0])
        per = ((ih - FACE) if along_y else iw * 0.92) * S
        n = max(1, round(span / per))
        k = span / n / per
        for i in range(n):
            t = (i + 0.5) / n
            mx, my = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            name = names[i % len(names)]
            _jw, jh = size(name)
            centred(name, mx, my - FACE * S * k / 2, jh * S * k)

    for axis, fixed, lo, hi in REMNANTS:
        if axis == "x":
            run((lo, fixed), (hi, fixed), ["ab_wall_flat_1", "ab_wall_flat_2"], False)
        else:
            run((fixed, lo), (fixed, hi), ["ab_wall_deep_2", "ab_wall_deep_1"], True)
    based("ab_corner_tower", x0, y0 + 3, 14, late=0.5)       # the one corner tower still standing, the north-west
    for (_k, name, ax, ay, w, h) in sorted(pieces, key=lambda p: p[0]):
        L.z.add_landmark(f"{BLD}{name}.png", ax, ay, w, h, solid=False)


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The refugee camp round Fort Tamsin, the square white fort the garrison left: rows of "
                             "salvage longhouses along the ledge, a rescue post, and a salvage shelf chained back on.",
                             "Caelora - The Shattered Reaches", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    open_the_drop(L)
    raise_the_curtain(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    curtain_art(L)
    E.seal_unreachable(L, START)
    E.register_subzones(L, SUBZONES)
    L.z.is_town = True          # a town: safe, no gathering
    return L


def dress(L):
    def B(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 1)
        return L.prop(n, x, y, h, path_dir=BLD, **kw)

    def C(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 1)
        return L.prop(n, x, y, h, path_dir=CSP, **kw)

    def S(n, x, y, h, **kw):
        kw.setdefault("solid", "core")
        kw.setdefault("nudge", 1)
        return L.prop(n, x, y, h, path_dir=SKP, **kw)

    # ---- Fort Tamsin: the damaged keep, the warden's map table, the garrison's torn standards in the courtyard
    B("cs_damaged_keep", 60, 32, 12)
    C("cs_notetaking_desk", 56, 40, 3)
    C("cs_measuring_post", 46, 36, 4)
    C("cs_torn_standard", 48, 26, 4)
    C("cs_torn_standard", 72, 26, 4)
    C("cs_heaved_slab", 72, 40, 3)
    C("cs_armour_pile", 76, 30, 3)
    C("cs_name_memorial", 46, 42, 4)
    # ---- where the curtain fell: the broken towers at the other three corners, and the rubble lying along the gaps
    C("cs_toppled_tower", 80, 20, 6)
    B("cs_open_watchtower", 41, 46, 8)
    C("cs_toppled_tower", 82, 48, 5)
    for (x, y) in ((64, 17), (72, 19), (78, 25), (40, 36), (42, 42), (50, 47), (60, 48), (80, 50)):
        C("cs_salvaged_blocks", x, y, 3)
    for (x, y) in ((68, 16), (38, 40), (76, 48)):
        S("sk_broken_column", x, y, 3)
    # ---- the Breach: the ramp's head, the lamp the crews keep lit, salvage blocks propping the broken wall's ends
    C("cs_salvaged_blocks", 54, 80, 3)
    C("cs_salvaged_blocks", 66, 80, 3)
    C("cs_lamp_sign", 64, 76, 4)
    C("cs_signpost", 64, 60, 3)
    # ---- the Rows: longhouses and tents in straight rows between the lanes, washing lines across the ends
    for (x, y) in ((29, 36), (29, 52), (29, 67)):
        B("cs_refugee_longhouse", x, y, 7)
    for (x, y) in ((19, 34), (19, 46), (19, 54), (39, 34)):
        C("cs_patched_shelter", x, y, 4)
    for (x, y) in ((19, 42), (39, 66)):
        C("cs_collapsed_leanto", x, y, 3)
    C("cs_washing_line", 29, 42, 3)
    C("cs_washing_line", 29, 62, 3)
    C("cs_camp_kettle", 38, 44, 2)
    C("cs_camp_kettle", 30, 76, 2)
    C("cs_trunk_stack", 38, 74, 3)
    C("cs_keepsake_memorial", 16, 50, 3)
    # ---- the Rescue Post: the post, the stretchers, the medics' tent, Hugo's lean-to against the fort's west wall
    B("cs_rescue_post", 46, 74, 7)
    C("cs_patched_shelter", 52, 64, 4)
    C("cs_herb_stall", 42, 62, 3)
    C("cs_collapsed_leanto", 38, 53, 3)
    # ---- the Lamplit Hall: the emergency hall as the camp's inn, its sign, tables out front
    B("cs_emergency_hall", 74, 76, 9)
    C("cs_inn_signpost", 82, 70, 4)
    C("cs_cider_barrel", 66, 66, 2)
    C("cs_mismatched_chairs", 80, 64, 3, solid=False)
    # ---- the Muster Yard: the trainers' hall, the dummies, the armour stand
    B("cs_trainers_hall", 94, 24, 9)
    C("cs_cadet_dummy", 92, 40, 3)
    C("cs_cadet_dummy", 98, 44, 3)
    C("cs_cadet_armour", 100, 36, 3)
    S("sk_silver_tree", 98, 66, 6)
    # ---- the Salvage Shelf: the workshop and forge, the store, the strongroom, the heaps and the stalls
    B("cs_salvage_workshop", 118, 44, 7)
    B("cs_patched_cottage", 120, 66, 6)
    C("cs_salvage_pile", 126, 42, 3)
    C("cs_salvage_pile", 113, 40, 3)
    C("cs_crystal_stall", 116, 58, 3)
    C("cs_chain_anchor", 110, 50, 3)
    C("cs_chain_pile", 128, 58, 3)
    # ---- the Skiff Perch: the lookout over the drop, the skiff's mooring chain, a lamp
    B("cs_edge_lookout", 8, 14, 8)
    C("cs_chain_anchor", 16, 8, 3)
    C("cs_crystal_lantern", 18, 14, 3)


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
