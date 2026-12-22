"""
Hand-built underground of the Gilded Canopy (docs/gilded_canopy_brief.md): Kyle, 28 Nov 2026, "Two caves". Rebuilt 22 Dec 2026 (Kyle: "make them
more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same names, bosses and quests.

  THE GLIMMERPOOLS     off the Strangled Sanctuary (22,96), 12-14. THE TERRACES. Three wide shelves stepping up the grotto with the sap
                       pools set into them, and the Wellpool at the top. What you remember: they go out as you climb. The bottom shelf's
                       so bright you've got a shadow, and by the top the pools are dry, and there's one light left, and it's his.
  ROOTMOTHER'S HOLLOW  under the fastest-growing tree (60,150), 14-16. THE ROOTS. Down the taproot, out along the big roots either side,
                       round the Knot, and in to the heart. What you remember: her garden. She's planted the cutters' tools in rows, and
                       they've come up.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, rect, room

PARENT = "The Gilded Canopy"
POOLS_NAME, HOLLOW = "The Glimmerpools", "Rootmother's Hollow"
CS, SK, UD = "caelora/ground/", "sky/ground/", "underdark/materials/"


def _plan(slug, seed, **kw):
    return dict(region=PARENT, slug=slug, baked=f"assets/tiles/caelora/baked_{slug}", seed=seed, **kw)


def _air(shade, light, breathe, sprites, count, size, fall, wind, sway, spin=0):
    return dict(shade={"layer": "shade_cave_vignette", "strength": shade}, light={"layer": "light_crystal_cave", "strength": light, "breathe": breathe},
                particles={"sprites": sprites, "count": count, "size": size, "fall": fall, "wind": wind, "sway": sway, "spin": spin})


_GLOW = [("cs_glow_mushrooms", 3), ("cs_lantern_fungus", 4), ("cs_glow_lilies", 2), ("cs_amber_sap_pool", 2), ("cs_glow_moss_curtain", 3), ("cs_sap_crystal_cluster", 3)]
_DULL = [("cs_withered_ferns", 3), ("cs_rot_stump", 3), ("den_rock_rubble", 2), ("cs_black_vine", 4), ("cs_scorched_tree", 5)]
P_POOLS = _plan(
    "glimmerpools", 1109, size=(136, 138), door=(68, 137), start=(68, 133),
    desc="The sap seeps down through the rock here and pools, and the pools glow. The bottom ones do, anyway. Further up they've started going out, "
         "and there are dry basins where they used to be.",
    rooms={
        "The Low Terrace": room(rect(10, 98, 126, 124, 6), "moss"),
        "The Middle Terrace": room(rect(14, 64, 122, 86, 5), "stone"),
        "_dry1": room(lobes((92, 75, 10, 5)), "basin", edge=[]),
        "The High Terrace": room(rect(24, 36, 112, 54, 4), "dull", "wall_dull", _DULL),
        "_dry2": room(lobes((46, 46, 9, 4.6), (90, 46, 9, 4.6)), "basin", edge=[]),
        "The Wellpool": room(lobes((68, 17, 27, 13)), "dull", "wall_dull", []),
    },
    links=[([(26, 104), (28, 76)], 12, "stone"), ([(110, 104), (108, 76)], 12, "stone"), ([(68, 100), (68, 82)], 9, "stone"), ([(34, 70), (36, 48)], 12, "dull"), ([(102, 70), (100, 48)], 12, "dull"), ([(68, 42), (68, 24)], 13, "dull")],
    floors={"moss": (CS + "cs_glow_moss", .84), "stone": (CS + "cs_pool_stone", .74), "dull": (CS + "cs_pool_stone", .48), "basin": (CS + "cs_cracked_mud", .50)},
    walls={"wall": (CS + "cs_wall_lichen_drip", .70), "wall_dull": (CS + "cs_wall_lichen_drip", .46)},
    pools=[(34, 112, 11, 6, 0), (68, 111, 11, 6, 0), (102, 112, 11, 6, 0), (44, 75, 10, 5, 0)], water=(UD + "ud_lumen_shallow", .98, UD + "ud_lumen_deep", .96), glows=[("pool", (110, 240, 235), 4.6, .56)],
    effects=_air(0.42, 0.32, 0.35, ["p_seed_glow", "p_bubble"], 8, 0.4, -4, 0, 10, 20),
    bosses=[(68, 17, "Lanternjaw")], final="Lanternjaw", chests=[(118, 116), (18, 68), (106, 40)],
    edge=_GLOW, bits=[("cs_glow_lilies", 1)],
    dressing=[
        ("ab_glow_fan", 68, 8, 4, "core"), ("cs_black_vine", 48, 14, 5, "core"), ("cs_black_vine", 89, 14, 5, "core"), ("cs_heaved_slab", 54, 24, 3, "core"), ("cs_heaved_slab", 84, 24, 3, "core"), ("den_leg_bones", 76, 10, 2, False),
        # where the keepers bathe
        ("cs_washing_line", 52, 103, 4, "core"), ("cs_star_bench", 84, 103, 2, "core"), ("cs_offering_bowl", 50, 120, 3, "core"), ("cs_stone_trough", 86, 121, 2, "core"), ("cs_branch_shrine", 68, 121, 4, "core"),
        *[("cs_travertine_lip", x, 91, 4, "core") for x in (22, 114)], ("cs_lantern_fungus", 68, 68, 6, "core"), ("cs_lantern_fungus", 78, 82, 4, "core"), ("cs_lantern_fungus", 60, 82, 4, "core"),
        # somebody's been marking when each one went
        ("cs_measuring_post", 104, 70, 3, "core"), ("cs_measuring_post", 57, 41, 3, "core"), ("cs_measuring_post", 78, 41, 3, "core"),
    ])

_ROOT = [("cs_root_knot", 3), ("cs_root_wall", 5), ("cs_root_cocoon", 4), ("cs_gnawer_burrow", 3), ("cs_sap_column", 4), ("cs_root_arch", 4), ("cs_gnawed_root", 3)]
#: her garden: a tool, and what's come up behind it
_garden = []
for _i, (_x, _y) in enumerate([(x, y) for y in (90, 99, 108) for x in (18, 28, 38)]):
    _garden += [("cs_pruner_gear", _x, _y, 2, "core"), (("cs_young_tree", "cs_rose_sapling", "cs_aquamarine_sapling")[_i % 3], _x + 3, _y - 2, 4, "core")]
P_HOLLOW = _plan(
    "rootmothers_hollow", 1117, size=(146, 142), door=(74, 141), start=(74, 137),
    desc="Down among the fastest tree's roots, where it's warm and it smells of sap. The roots are moving, if you stand still long enough. Off to the west "
         "somebody's been gardening.",
    rooms={
        "The Taproot": room(lobes((74, 118, 15, 16), (74, 94, 13, 14)), "rings"),
        "The West Roots": room(lobes((28, 98, 20, 19)), "loam", edge=[]),
        "The East Roots": room(lobes((118, 98, 20, 18)), "woven"),
        "The Knot": room(lobes((74, 64, 25, 17)), "woven", edge=[]),
        "The Gnawed Hollow": room(lobes((124, 50, 15, 15)), "loam"),
        "The Heart of the Roots": room(lobes((74, 24, 32, 17)), "rings", "wall_heart", []),
    },
    links=[([(74, 88), (74, 70)], 13, "rings"), ([(66, 108), (44, 100)], 10, "woven"), ([(82, 108), (104, 100)], 10, "woven"), ([(34, 84), (56, 68)], 10, "woven"), ([(112, 84), (92, 68)], 10, "woven"),
           ([(74, 52), (74, 34)], 13, "rings"), ([(24, 84), (28, 50), (48, 30)], 10, "loam"), ([(122, 84), (124, 62)], 10, "loam"), ([(118, 40), (100, 28)], 10, "loam")],
    floors={"rings": (CS + "cs_heartwood_rings", .78), "woven": (CS + "cs_woven_roots", .74), "loam": (CS + "cs_rootlet_loam", .80)},
    walls={"wall": (CS + "cs_wall_deep_bark", .60), "wall_heart": (CS + "cs_wall_gold_bark", .56)},
    rocks=[(70, 62, 78, 66)],
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.50}, light={"layer": "light_ember_underglow", "strength": 0.22, "breathe": 0.25},
                 particles={"sprites": ["p_sap_drop", "p_seed_glow"], "count": 6, "size": 0.4, "fall": 7, "wind": 0, "sway": 6, "spin": 10}),
    bosses=[(74, 23, "The Rootmother")], final="The Rootmother", chests=[(14, 94), (132, 46), (130, 108)],
    edge=_ROOT, bits=[("cs_gold_fern", 1)],
    dressing=_garden + [
        ("cs_farm_gate", 46, 94, 3, "core"), ("cs_wheelbarrow", 44, 106, 2, "core"), ("cs_scarecrow", 28, 85, 3, "core"),
        ("cs_root_heart", 74, 10, 8, "core"), ("cs_root_cocoon", 54, 16, 5, "core"), ("cs_root_cocoon", 95, 16, 5, "core"), ("cs_root_cocoon", 46, 26, 4, "core"), ("cs_root_cocoon", 102, 26, 4, "core"), ("cs_amber_sap_pool", 60, 34, 3, "core"), ("cs_amber_sap_pool", 88, 34, 3, "core"),
        ("cs_root_knot", 74, 59, 6, "core"), ("cs_sap_column", 56, 58, 5, "core"), ("cs_sap_column", 92, 58, 5, "core"), ("cs_root_crystal", 60, 74, 4, "core"), ("cs_root_crystal", 90, 74, 4, "core"),
        *[("cs_branch_lantern", x, y, 5, "core") for x, y in ((63, 124), (85, 102))],
    ])

KIT = CaveKit("caelora_canopy", {POOLS_NAME: P_POOLS, HOLLOW: P_HOLLOW})


def _exports(name):
    p = KIT.plans[name]
    return (p["size"], p["door"], p["baked"], KIT.BOSSES[name], KIT.CHESTS[name], KIT.ROOM_NAMES[name],
            lambda: KIT.build(name), lambda: KIT.generate(name))


POOLS_SIZE, POOLS_PORTAL, POOLS_BAKED, POOLS_BOSSES, POOLS_CHESTS, POOLS_ROOMS, build_pools_full, generate_pools = _exports(POOLS_NAME)
HOLLOW_SIZE, HOLLOW_PORTAL, HOLLOW_BAKED, HOLLOW_BOSSES, HOLLOW_CHESTS, HOLLOW_ROOMS, build_hollow_full, generate_hollow = _exports(HOLLOW)
CAVES = {POOLS_NAME: generate_pools, HOLLOW: generate_hollow}
