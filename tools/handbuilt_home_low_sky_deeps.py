"""
Hand-built: the Low Sky's dungeon and its two caves (docs/low_sky_brief.md, 24 Dec 2026).

THE CABINET OF STARS (172x164), level 47-50. The Astronomer Royal keeps the ones that he's saved in here, in cases, with a pin through each. It's a moth from above, with its wings out flat.
    The Cloakroom (south)     The Long Case (the body)     The Drawers (the hind wing, west)  1 The Night Porter     The Labels (the hind wing, east)  2 Miss Pinn, Who Does the Labels
    The Killing Jars (the fore wing, east)  3 The Jar That Was Left Open     The Pinning Room (the fore wing, west)  4 The One That Wouldn't Keep Still
    The Dome (the head)  5 The Astronomer Royal, Still Counting      The First Drawer (heroic only, the top of the body)  The First Star
THE FLUE (92x150), level 44-46 ........ a chimney, all the way up to the Badlands, and somebody's put a cork in it
THE SPINNING ROOM (124x112), level 46-48 ... the inside of a cocoon, wound round and round

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_low_sky_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each, ring

CABINET, FLUE, SPIN = "The Cabinet of Stars", "The Flue", "The Spinning Room"
FLOORS = (CABINET, FLUE, SPIN)
SKY, QUARTER = "The Low Sky", "The Dark Quarter"
REGION = {CABINET: QUARTER, FLUE: SKY, SPIN: QUARTER}
SIZE = {CABINET: (172, 164), FLUE: (92, 150), SPIN: (124, 112)}
DOOR = {CABINET: (86, 163), FLUE: (30, 149), SPIN: (62, 111)}
START = {CABINET: (86, 155), FLUE: (30, 141), SPIN: (62, 103)}
OUTSIDE = {CABINET: (24, 146), FLUE: (28, 30), SPIN: (180, 40)}
FAST = (86, 7)                                              # up through the dome
DESC = {
    CABINET: "It's very clean, and it's very quiet, and there are cases all the way along. In every case there's a small blue light, and through every light there's a pin. A card says, 'Kindly Do Not Tap the Glass.'",
    FLUE: "There's a wind in here, and it's going up. You can smell dust, and hot stone, and a little bit of a thunderstorm. You'd forgotten that the outside had a smell.",
    SPIN: "The walls are soft, and they're humming. Something's gone round and round in here for a very long time, and it's been very careful, and it's nearly finished.",
}
CS, PL, DW, DM, SK = "caelora/ground/cs_", "plaguelands/ground/pl_", "deadwind/ground/dw_", "dire_maul/ground/dm_", "sky/ground/"
_bare = dict(edge=[], bits=[])
_CASE = [("ip_bookcase", 4), ("cs_crystal_lantern", 4), ("ip_bookcase", 4)]
PLANS = {}
PLANS[CABINET] = dict(
    seed=3201,
    rooms={
        "The Cloakroom": room(rect(68, 134, 104, 158, 4), "tile", edge=[("ip_coat_rack", 4), ("ip_bench", 2), ("cs_quiet_lens_banner", 4)]), "The Long Case": room(rect(72, 44, 100, 140, 6), "star", edge=_CASE),
        "The Drawers": room(poly((74, 100), (74, 122), (56, 146), (34, 152), (16, 142), (14, 124), (30, 108)), "wood", edge=[("ip_drawers", 3), ("ip_desk", 3), ("ip_drawers", 3)]),
        "The Labels": room(poly((98, 100), (98, 122), (116, 146), (138, 152), (156, 142), (158, 124), (142, 108)), "wood", edge=[("ip_desk", 3), ("ip_ledger", 3), ("ip_bookcase", 4)]),
        "The Pinning Room": room(poly((74, 60), (74, 94), (46, 100), (20, 92), (6, 66), (4, 34), (20, 22), (48, 34)), "velvet", edge=[("cs_lens_telescope", 5), ("cs_broken_lens", 4), ("cs_crystal_lantern", 4)]),
        "The Killing Jars": room(poly((98, 60), (98, 94), (126, 100), (152, 92), (166, 66), (168, 34), (152, 22), (124, 34)), "velvet", edge=[("ip_jar_shelf", 4), ("ip_jar_shelf", 4), ("cs_crystal_lantern", 4)]),
        "The Dome": room(lobes((86, 24, 24, 18)), "star", edge=[("cs_star_ring", 5), ("cs_crystal_lantern", 4), ("cs_magister_lens_statue", 6)]),
        "_e1": room(lobes((34, 62, 15, 13)), "eye", **_bare), "_e2": room(lobes((138, 62, 15, 13)), "eye", **_bare), "_e3": room(lobes((40, 128, 10, 8)), "eye", **_bare), "_e4": room(lobes((132, 128, 10, 8)), "eye", **_bare),
        "_i1": room(lobes((34, 62, 8, 7)), "glow", **_bare), "_i2": room(lobes((138, 62, 8, 7)), "glow", **_bare), "_mid": room(lobes((86, 24, 12, 9)), "eye", **_bare),
        "_a1": room(lobes((52, 8, 6, 5)), "star", **_bare), "_a2": room(lobes((120, 8, 6, 5)), "star", **_bare),
    },
    links=[([(86, 50), (86, 34)], 13, "star"), ([(72, 14), (54, 8)], 5, "star"), ([(100, 14), (118, 8)], 5, "star")], pools=[], more_doors=[FAST],
    floors={"tile": (CS + "marble_grid", .6), "star": (CS + "star_tiles", .56), "wood": (CS + "library_wood", .7), "velvet": (DM + "carpet_w", .85), "eye": (CS + "blue_silver_paving", .8), "glow": ("lowsky/glow_ground", .95)}, walls={"wall": (CS + "wall_study_blue", .3)},
    glows=[("glow", (170, 214, 255), 6.0, .4), ("eye", (140, 190, 255), 2.4, .14)],
    bosses=[(40, 128, "The Night Porter"), (132, 128, "Miss Pinn, Who Does the Labels"), (138, 62, "The Jar That Was Left Open"), (34, 62, "The Moth That Wouldn't Keep Still"), (86, 22, "The Astronomer Royal, Still Counting")],
    heroic_bosses=[(86, 62, "The First Star")], final="The Astronomer Royal, Still Counting",
    dressing=[*ring("cs_crystal_lantern", 4, 34, 62, 19, 17, (30, 90, 150, 210, 270, 330)), *ring("cs_crystal_lantern", 4, 138, 62, 19, 17, (30, 90, 150, 210, 270, 330)), *each(4, ("ip_shop_counter", 86, 146), ("cs_glowing_book", 78, 30), ("cs_glowing_book", 94, 30), ("na_drafting_table", 24, 134), ("na_drafting_table", 148, 134))],
    bits=[], chests=[(52, 8), (120, 8), (148, 84), (24, 84)],
)
PLANS[FLUE] = dict(
    seed=3202,
    rooms={
        "The Grate": room(lobes((30, 134, 20, 13)), "grit", edge=[("cs_lantern_fungus", 4), ("dw_bone_heap", 3)]), "The First Bend": room(lobes((62, 104, 22, 14)), "scree", edge=[("ud_crystal_cyan", 4), ("dw_web_cocoon", 4)]),
        "The Second Bend": room(lobes((28, 72, 21, 14)), "scree", edge=[("ud_crystal_cyan", 4), ("ip_crates", 3)]), "The Cork": room(lobes((56, 30, 28, 20)), "dust", edge=[("sg_wellhead", 5), ("ab_chain_coil", 4), ("dw_bone_heap", 3)]),
        "_lid": room(lobes((56, 24, 15, 10)), "iron", **_bare), "_c1": room(lobes((82, 74, 7, 6)), "scree", **_bare), "_c2": room(lobes((10, 104, 6, 5)), "grit", **_bare),
    },
    links=[([(38, 126), (54, 110)], 11, "grit"), ([(52, 96), (36, 80)], 11, "scree"), ([(34, 62), (46, 42)], 11, "scree"), ([(72, 94), (81, 78)], 5, "scree"), ([(24, 124), (12, 106)], 5, "grit")], pools=[],
    floors={"grit": (DW + "scree", .8), "scree": (DW + "cave_floor", .95), "dust": (DW + "aged_dust", .95), "iron": (SK + "ab_iron_plates", .75)}, walls={"wall": (DW + "rock_wall", .4)}, glows=[("dust", (255, 220, 160), 3.0, .16)],
    bosses=[(56, 32, "Whoever Put the Cork In")], final="Whoever Put the Cork In", fixed_spawns=False, dressing=[*each(3, ("ip_crates", 46, 40), ("sn_rope_coil", 66, 42))], bits=[], chests=[(82, 74), (10, 104)],
)
PLANS[SPIN] = dict(
    seed=3203,
    rooms={"The Loose End": room(rect(52, 90, 72, 106, 4), "silk", edge=[("dw_web_cocoon", 4)]), "The Winding": room(lobes((62, 54, 52, 44)), "silk", edge=[("ud_cocooned_shape", 5), ("dw_web_cocoon", 4), ("web_tangle", 3)]),
           "_t1": room(lobes((62, 54, 38, 31)), "dark", **_bare), "_t2": room(lobes((62, 54, 34, 27)), "silk", **_bare), "The Middle of It": room(lobes((62, 52, 20, 15)), "glow", **_bare)},
    links=[([(62, 98), (62, 88)], 13, "silk")], pools=[(22, 54, 6, 10, 0), (102, 54, 6, 10, 0), (62, 18, 12, 4, 0)], water=(DW + "stopped_water", .7, DW + "stopped_water", .5), solid_pools=0.8,
    floors={"silk": (DW + "web_floor", .92), "dark": (DW + "cave_floor", .6), "glow": ("lowsky/glow_ground", .75)}, walls={"wall": (DW + "web_floor", .34)}, glows=[("glow", (170, 214, 255), 7.0, .3)],
    bosses=[(62, 50, "Auntie, Who's Nearly Done")], final="Auntie, Who's Nearly Done", fixed_spawns=False, dressing=[*ring("ud_cocooned_shape", 5, 62, 54, 29, 23, (20, 70, 110, 160, 200, 250, 290, 340))], bits=[], chests=[(28, 36), (96, 36)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
UP, CM, AC, PT, LB, GC = "Under-Porter", "Case Moth", "Assistant Counter", "Pinned Thing", "Night Ledger", "Glass-Case Guard"
TRASH = {CABINET: [(86, 136, 47, (UP, UP, CM, LB)), (80, 116, 47, (AC, UP, CM, CM)), (58, 118, 47, (UP, UP, UP, LB)), (24, 136, 48, (UP, LB, LB, AC)), (112, 116, 47, (AC, AC, LB, CM)), (146, 134, 48, (LB, LB, AC, AC)), (92, 96, 48, (GC, CM, AC, GC)),
                   (112, 82, 48, (PT, PT, GC, CM)), (152, 44, 49, (PT, GC, PT, AC)), (120, 46, 49, (GC, GC, PT, PT)), (60, 80, 48, (CM, CM, CM, PT, AC)), (20, 44, 49, (PT, PT, AC, CM)), (54, 48, 49, (AC, PT, GC, CM)), (86, 78, 49, (GC, AC, AC, PT, CM))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 9, "size": 0.35, "fall": -4, "wind": 1, "sway": 8, "spin": 0}
_SLUG = {CABINET: "cabinet", FLUE: "flue", SPIN: "spinning"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="lowsky_" + _s, baked=f"assets/tiles/lowsky/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .22}, particles=_DUST))
KIT = CaveKit("lowsky_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
