"""
Hand-built Lumen Reach (124x106): the White Expanse's town, 1-6 (Kyle's town rule: one town per open map, on its own
map, as the hub; claude/white_expanse_brief.md). Kyle, 28 Nov 2026: "We can call it Lumen Reach".

Lumen Reach is the first settlement on Caelora's quiet north, older than anyone in it, and it sits on the wellstone that
pulls its water out of the cloud. Two scholar houses share it: the House of Open Hands, who teach the Earthborn and want
them free, and the House of the Quiet Lens, who study them, politely. The Earthborn the houses find on the terraces are
brought here, and the town is about half and half: the houses' scholars and the young Aetherian cadets who train beside
the Earthborn, and the Earthborn themselves. It's built the Aetherian way, white marble and pale gold with blue crystal
in the lamps, modest rather than grand: cottages, a green round the wellhouse, the two halls facing each other across
it.

ORIENTATION FOLLOWS THE OVERWORLD. On the White Expanse the town's gate stands on the main island's north side, so you
come in at the town's SOUTH edge, off a short stone gangway.

    the gate (62,103), south <- the Reach Gate on the White Expanse (94,49)
    the Reach Gate ........ where you come in, off the gangway
    the Wellhouse Green ... the middle: the wellhouse over the wellstone, the green round it
    the House of Open Hands the west hall, warm and open, its garden and its desks
    the House of the Quiet Lens the east hall, cool and shut, its instruments
    the Earthborn Lodge ... south-west: the bunkhouse, the washing lines, the fire, Pedro's dispensary
    the Market Row ........ south-east: the store, the forge, the tailor, the stalls and the vault
    the Cadet Yard ........ north-east: the trainers' hall and the yard
    the Lantern Inn ....... north-west: the inn and the mail
    the Terraces .......... the cottages along the north

A SKY MAP (SKY): the baker cuts the drop out (tools/bake_ashenvale.sky_cut) and hangs the island's rock under it.

HARD CONTRACTS (world/portal_manager.py)
  portal   (62,103) <-> The White Expanse (94,49): arrive (62,100) coming in, (94,52) going out
  NPC ids  lr_*: written by tools/build_white_expanse_people.py from NPC_POSITIONS
"""
import numpy as np

from tools import ashenvale_engine as E
from tools.handbuilt_worldtree_lenswatch import _poly, _seg_dist, _wob as _wob_lens

BAKED_DIR = "assets/tiles/sky/baked_lumen_reach"
NAME = "Lumen Reach"
W, H = 124, 106
SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"

PORTALS = {(62, 103): "The White Expanse"}
ARRIVALS = [(62, 100)]
LATER_PORTALS = {}
START = (62, 100)

#: the town's island
ISLAND = [(12, 30), (20, 18), (34, 12), (48, 6), (64, 9), (80, 5), (98, 12), (110, 24), (114, 40), (110, 52),
          (115, 66), (106, 80), (92, 90), (74, 94), (62, 92), (48, 95), (32, 90), (20, 82), (12, 70), (16, 58),
          (9, 46)]
BRIDGES = [([(62, 106), (62, 92)], 3.0)]       # the gangway up from the Reach Gate

SKY = {"far": "sky_far_day", "parallax": 0.35, "drift": 4.0, "wisps": 0.45, "sun": 0.42, "far_tiles": 10,
       "underside": 5.0}


def _wob(gx, gy):
    """A softer rim than Lenswatch's: the town's island shouldn't read as a scalloped cookie."""
    return 0.55 * _wob_lens(gx, gy)


def bridge_mask(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    out = np.full(np.shape(gx), 99.0)
    for pts, hw in BRIDGES:
        out = np.minimum(out, _seg_dist(gx, gy, pts) - hw)
    return out


def sea(gx, gy):
    """The drop all round the island. Extent > 0 is a fall into the sky."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    land = np.minimum(_poly(gx, gy, ISLAND) + _wob(gx, gy), bridge_mask(gx, gy))
    edge = np.maximum.reduce([2.0 - gx, gx - (W - 3.0), 2.0 - gy, gy - (H + 1.0)])
    return np.maximum(land, edge * 3.0)


def plaza_field(P, wp):
    """The gangway (the "plaza" layer)."""
    from tools.bake_ashenvale import smoothstep
    return 1.9 * (1.0 - smoothstep(-0.4, 1.2, bridge_mask(P.gx, P.gy)))


ISLETS = []
#: the green's little pool by the wellhouse, the Open Hands' garden pond
LAKES = {"pools": [(52, 54, 3, 2, 0.0, 0.4), (22, 52, 3, 2, 0.3, 1.0)]}
DEEP_SHRINK = {"pools": 9.0}
RIVERS = []
FORDS = []
MESAS = []
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(62, 52, 10, 7)]
CORRUPT_PATCHES = []
BURNED_PATCHES = []
#: flowers on the green and in the Open Hands' garden
BLUEBELL_PATCHES = [(52, 46, 5, 3), (74, 58, 5, 3), (24, 46, 5, 3), (60, 18, 6, 2)]
#: the town's white stone: the gate court, the green's ring, the halls' steps, the market row, the yard
PAVED_PATCHES = [(62, 86, 8, 5), (62, 52, 11, 8), (32, 48, 7, 5), (92, 48, 7, 5), (88, 78, 13, 7), (90, 28, 9, 5),
                 (34, 26, 7, 4), (32, 76, 8, 5)]
LUSH = 0.0
GRADE = None
DROP = None
GAPS = [("ell", 62, 100, 4, 3), ("ell", 62, 52, 8, 5)]

#: the streets: up from the gate to the green, round it, and out to every quarter
ROADS = {
    "gate":     ([(62, 100), (62, 86), (62, 66)], 3.4),
    "ring_w":   ([(62, 66), (48, 62), (44, 50), (52, 38), (62, 36)], 3.0),
    "ring_e":   ([(62, 66), (76, 62), (80, 50), (72, 38), (62, 36)], 3.0),
    "west":     ([(44, 50), (30, 50), (20, 50)], 3.0),
    "east":     ([(80, 50), (94, 50), (104, 50)], 3.0),
    "lodge":    ([(48, 62), (36, 70), (28, 78)], 2.6),
    "market":   ([(76, 62), (86, 72), (94, 78)], 3.0),
    "yard":     ([(72, 38), (82, 30), (90, 24)], 2.6),
    "inn":      ([(52, 38), (42, 30), (34, 26)], 2.6),
    "terraces": ([(62, 36), (62, 22), (48, 16), (78, 16)], 2.4),
}

SPEC = E.Spec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=sea, islets=ISLETS,
              mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
              rim={}, rock_rim={}, gaps=GAPS, fords=FORDS, thicket=(0.99, 10.0, 2.0))

#: Lumen Reach's people (tools/build_white_expanse_people.py writes their records)
NPC_POSITIONS = {
    "lr_envoy": (66, 38),  # the Horde envoy (29 Nov 2026)
    # the Reach Gate
    "lr_gate_cadet":     (58, 88),     # townsfolk: the cadet on the gate
    # the Wellhouse Green
    "lr_ilsabet":        (68, 56),     # Measurer Ilsabet Coe, of the Quiet Lens, at the wellhouse
    # the House of Open Hands
    "lr_teodora":        (34, 52),     # Elder Teodora Fallowe, who heads the house here
    "lr_calla":          (38, 66),     # Tutor Calla Wren, who teaches the Earthborn
    # the House of the Quiet Lens
    "lr_severin":        (90, 53),     # Lens-Keeper Severin Hale, who heads the house here
    "lr_pell":           (98, 56),     # Observer Pell Varo
    # the Cadet Yard
    "lr_hesper":         (84, 30),     # Drillmaster Hesper Kade
    "ct_lumen_reach":    (94, 28),     # the class trainer
    # the Market Row
    "lr_wenna":          (80, 70),     # Artificer Wenna Quill, by the forge
    "lr_provisioner":    (70, 80),     # food and drink
    "lr_trader":         (88, 80),     # goods, and the Earthborn's first kit
    "lr_banker":         (102, 72),    # the vault
    "pt_lumen_forge":    (78, 76),     # mining and blacksmithing
    "pt_lumen_cloth":    (96, 82),     # tailoring, leatherworking and skinning
    # the Earthborn Lodge
    "pt_lumen_herbs":    (22, 72),     # herbalism and alchemy, beside Pedro's dispensary
    # the Lantern Inn
    "lr_innkeeper":      (36, 28),     # the inn
    "mailbox_lr_innkeeper": (42, 30),
    "pt_lumen_hearth":   (28, 30),     # cooking and fishing
}
#: Pedro Alves keeps his dispensary here (Sheet 8's recruit; placed when his art lands)
RECRUIT_SPOTS = {"pedro_alves": (26, 68)}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}
#: the districts (later registrations win on overlap). The townsfolk live in these (tools/townsfolk/lumen_reach.py).
SUBZONES = [
    ("Lumen Reach", 0, 0, W, H, None),
    ("The Terraces", 30, 4, 64, 18, None),
    ("The Lantern Inn", 14, 16, 34, 20, None),
    ("The Cadet Yard", 74, 14, 36, 24, None),
    ("The House of Open Hands", 10, 38, 34, 22, None),
    ("The House of the Quiet Lens", 82, 38, 32, 22, None),
    ("The Wellhouse Green", 44, 36, 36, 32, None),
    ("The Earthborn Lodge", 12, 60, 36, 34, None),
    ("The Market Row", 70, 62, 42, 30, None),
    ("The Reach Gate", 48, 80, 28, 26, None),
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
                             "The first settlement on Caelora's quiet north, on the wellstone that pulls its water out "
                             "of the cloud: two scholar houses facing each other across the green, the cadets' yard, "
                             "and the lodge where the Earthborn they find are brought.",
                             "Caelora - The White Expanse", PORTALS, ARRIVALS, NPC_POSITIONS)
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

    # ---- the Reach Gate: lamps either side of the gangway's head, the town's notice board
    C("cs_crystal_lantern", 56, 92, 4)
    C("cs_crystal_lantern", 68, 92, 4)
    C("cs_signpost", 70, 86, 3)
    C("cs_star_bench", 54, 84, 2)
    # ---- the Wellhouse Green: the wellhouse over the wellstone, the green round it, benches and planters
    B("cs_wellhouse", 64, 50, 9)
    C("cs_marble_planter", 54, 60, 2)
    C("cs_marble_planter", 74, 44, 2)
    C("cs_star_bench", 72, 60, 2)
    C("cs_star_fountain", 50, 44, 3)
    C("cs_crystal_lantern", 56, 40, 4)
    C("cs_crystal_lantern", 72, 64, 4)
    # ---- the House of Open Hands: the hall, its banners, the desks where the Earthborn are taught, the garden
    B("cs_open_hands_hall", 30, 46, 10)
    C("cs_open_hands_banner", 20, 47, 4)
    C("cs_open_hands_banner", 40, 52, 4)
    C("cs_notetaking_desk", 38, 58, 3)
    C("cs_earthborn_garden", 18, 58, 3)
    C("cs_flower_box", 26, 56, 2)
    # ---- the House of the Quiet Lens: the hall, its banners, the instruments set out in front of it
    B("cs_quiet_lens_hall", 94, 46, 10)
    C("cs_quiet_lens_banner", 86, 52, 4)
    C("cs_quiet_lens_banner", 102, 52, 4)
    C("cs_specimen_case", 100, 58, 3)
    C("cs_measuring_post", 106, 56, 4)
    C("cs_chalkboard", 92, 58, 3)
    # ---- the Earthborn Lodge: the bunkhouse, the washing line, the fire, the memorial, Pedro's dispensary
    B("cs_earthborn_lodge", 34, 80, 8)
    B("cs_herbalist_house", 20, 66, 8)
    C("cs_washing_line", 44, 74, 3)
    C("cs_mismatched_chairs", 28, 74, 3, solid=False)
    C("cs_trunk_stack", 44, 84, 3)
    C("cs_keepsake_memorial", 20, 80, 3)
    C("cs_note_board", 40, 68, 3)
    C("cs_herb_stall", 16, 74, 3)
    # ---- the Market Row: the store, the forge, the tailor, the vault, the stalls between them
    B("cs_general_store", 92, 72, 8)
    B("cs_crystal_forge", 76, 72, 8)
    B("cs_tailor_shop", 100, 80, 8)
    B("cs_town_vault", 104, 68, 7)
    C("cs_fruit_stall", 70, 84, 3)
    C("cs_silk_stall", 92, 86, 3)
    C("cs_crystal_stall", 82, 84, 3)
    C("cs_bakery_cart", 76, 88, 3)
    C("cs_tea_kiosk", 66, 76, 3)
    # ---- the Cadet Yard: the trainers' hall, the dummies, the practice pedestal, the armour stand
    B("cs_trainers_hall", 92, 22, 9)
    C("cs_cadet_dummy", 80, 26, 3)
    C("cs_cadet_dummy", 84, 34, 3)
    C("cs_spell_pedestal", 100, 32, 3)
    C("cs_cadet_armour", 104, 26, 3)
    # ---- the Lantern Inn: the inn, its sign, the tables out front, the birdcage
    B("cs_halcyon_inn", 34, 22, 9)
    C("cs_inn_signpost", 44, 26, 4)
    C("cs_cider_barrel", 26, 28, 2)
    C("cs_crystal_birdcage", 20, 26, 3)
    C("cs_pergola_bench", 46, 20, 3)
    # ---- the Terraces: cottages along the north edge
    B("cs_cottage_flowerbox", 52, 14, 7)
    B("cs_cottage_round_window", 64, 12, 7)
    B("cs_cottage_vines", 76, 14, 7)
    B("cs_balcony_townhouse", 106, 40, 8)
    B("cs_terrace_townhouse", 14, 42, 8)
    B("cs_cottage_flowerbox", 22, 34, 7)
    B("cs_balcony_townhouse", 104, 61, 8)
    B("cs_terrace_townhouse", 86, 9, 8)
    B("cs_cottage_vines", 44, 90, 7)
    B("cs_cottage_round_window", 80, 92, 7)
    C("cs_marble_planter", 70, 40, 2)
    C("cs_marble_planter", 54, 64, 2)
    C("cs_star_bench", 46, 56, 2)
    C("cs_flower_box", 98, 66, 2)
    C("cs_tub_tree", 58, 70, 3)
    C("cs_tub_tree", 66, 34, 3)
    C("cs_cube_hedge", 24, 62, 3)
    C("cs_spiral_topiary", 104, 50, 3)
    S("sk_silver_tree", 46, 64, 6)
    S("sk_gold_tree", 80, 40, 6)
    S("sk_blossom_tree", 56, 26, 6)


def register_baked(zone):
    import os
    zone.sky = dict(SKY)
    if os.path.isdir(BAKED_DIR) and os.path.exists(f"{BAKED_DIR}/ground_0_0.webp"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


SCREEN_LIGHT = {"layer": "light_sun_bloom", "strength": 0.26, "breathe": 0.12}
SCREEN_PARTICLES = {"sprites": ["p_petal_gold", "p_petal_white"], "count": 6, "size": 0.45, "fall": 10, "wind": 18,
                    "sway": 16, "spin": 40}


def generate_lumen_reach():
    L = build_layout()
    register_baked(L.zone)
    L.zone.light = dict(SCREEN_LIGHT)
    L.zone.particles = dict(SCREEN_PARTICLES)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
