"""
Hand-built Deadwind's two caves (docs/deadwind_brief.md, docs/deadwind_quest_plan.md). Caves, not dungeons: one boss pinned by the
map, trash rolled from the cave's own table (zone.fixed_spawns = False), no set packs. Rebuilt 22 Dec 2026
(Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same
names, bosses, loot and quests.

  THE WIDOWS' NEST   off Deadwind West (150,24), 56-58. THE FUNNEL. You come in on the Sheet, a wide fan of silk that narrows as you
                     cross it into the Throat, with the widows' retreat holes either side and the brood chamber at the top. What
                     you remember: there's a coach in there, with the horses still in front of it, all wrapped up for later.
  THE DROWNED SEEP   off Deadwind East (30,145), 57-58. THE DRAIN. The channel that the fallout pools cut on their way out of the
                     hill, with a bank down each side and places to wade across. What you remember: the street lamp. It's stood
                     up in the mud at the end of the sump, and it's lit, and something's been keeping it clean.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, poly, room

NEST, SEEP = "The Widows' Nest", "The Drowned Seep"
CAVES = (NEST, SEEP)
SLUG = {NEST: "widows_nest", SEEP: "drowned_seep"}
BAKED = {n: f"assets/tiles/deadwind/baked_{SLUG[n]}" for n in CAVES}
PARENT = {NEST: "Deadwind West", SEEP: "Deadwind East"}
#: the way in from the open map: cave -> (parent tile, the mouth's sprite, w, h)
MOUTHS = {NEST: ((150, 24), "ent_spider_lair", 8, 6), SEEP: ((30, 145), "ent_plague_cave", 8, 6)}
DW = "deadwind/ground/dw_"


def _plan(name, seed, **kw):
    return dict(region=PARENT[name], slug=SLUG[name], baked=BAKED[name], seed=seed, **kw)


_SILK = [("den_web_boulder", 3), ("dw_web_cocoon", 4), ("spider_husk", 3), ("den_web_wall", 4), ("dw_bone_heap", 2), ("dw_web_mass", 4)]
P_NEST = _plan(
    NEST, 1011, size=(136, 138), door=(68, 137), start=(68, 133),
    desc="The funnel-web spiders of the Widows' Wood live in here. The floor's silk from one wall to the other, and it all slopes the same way. "
         "There's something very big hung up on the left, and it takes a moment to see that it's a coach.",
    rooms={
        "The Sheet": room(poly((8, 118), (128, 118), (82, 78), (54, 78)), "web", edge=[]),
        "The Mouth": room(lobes((68, 122, 26, 10)), "web"),
        "The West Holes": room(lobes((22, 72, 13, 11), (26, 42, 12, 10)), "silk", "wall_seep"),
        "The East Holes": room(lobes((114, 72, 13, 11), (110, 42, 12, 10)), "silk", "wall_seep"),
        "The Brood Chamber": room(lobes((68, 20, 27, 16)), "egg", "wall_seep", []),
    },
    links=[([(68, 84), (74, 66), (62, 50), (68, 28)], 11, "web"), ([(28, 112), (18, 94), (20, 78)], 8, "silk"), ([(108, 112), (118, 94), (116, 78)], 8, "silk"),
           ([(30, 70), (66, 64)], 7, "silk"), ([(106, 70), (72, 66)], 7, "silk"), ([(22, 64), (24, 48)], 8, "silk"), ([(114, 64), (112, 48)], 8, "silk"),
           ([(30, 36), (46, 24)], 7, "silk"), ([(106, 36), (90, 24)], 7, "silk")],
    floors={"web": (DW + "web_floor", .86), "silk": (DW + "cave_floor", .88), "egg": (DW + "egg_floor", .84)},
    walls={"wall": (DW + "black_rock", .60), "wall_seep": (DW + "cave_wall", .72)},
    pools=[(50, 15, 4, 2.6, 0), (87, 15, 4, 2.6, 0)], water=(DW + "toxic_water", .7, DW + "toxic_water", 1.0), glows=[("pool", (190, 225, 70), 3.0, .55)],
    bosses=[(68, 21, "The Silk Mother")], final="The Silk Mother", chests=[(16, 74), (120, 74), (110, 38)],
    edge=_SILK, bits=[("web_tangle", 2), ("den_leg_bones", 1), ("den_eggshell_pile", 1)],
    dressing=[
        # the coach, put by
        ("dw_wagon_wreck", 42, 108, 5, "core"), ("dw_horse_skeleton", 52, 108, 4, "core"), ("dw_horse_skeleton", 58, 110, 4, "core"), ("den_web_wall", 36, 108, 5, "core"),
        ("den_web_wall", 47, 103, 5, "core"), ("web_curtain", 55, 104, 4, "core"), ("cocoon_victim", 40, 114, 4, "core"), ("cocoon_victim", 46, 114, 4, "core"),
        ("dw_iron_lamp", 33, 113, 3, "core"),
        ("dw_web_mass", 88, 104, 5, "core"), ("dw_ogre_cocoon", 96, 110, 4, "core"), ("dw_carcass_heap", 80, 112, 3, "core"), ("dw_web_cocoon", 74, 92, 4, "core"),
        ("dw_web_cocoon", 60, 88, 4, "core"), ("dw_stopped_crow", 104, 114, 3, "core"),
        # the brood
        *[("dw_egg_sacs", x, y, 4, "core") for x, y in ((56, 12), (68, 9), (80, 12), (50, 24), (86, 24))], ("dw_shed_skin", 58, 29, 4, "core"), ("dw_shed_skin", 78, 29, 4, "core"),
        ("spider_nest", 45, 20, 4, "core"), ("spider_nest", 91, 20, 4, "core"),
    ])

_MUD = [("dw_seep_boulder", 3), ("dw_fungus_log", 3), ("dw_eye_mushrooms", 3), ("dw_hand_roots", 3), ("dw_thornbush", 3), ("dw_bone_heap", 2), ("dw_flesh_pods", 3)]
P_SEEP = _plan(
    SEEP, 1013, size=(140, 134), door=(24, 133), start=(24, 129),
    desc="The drain under the Drowned Hollow. The channel winds down through the hill with a bank on either side of it, and all sorts of things "
         "have come down with the water and stopped here. There's a light on at the far end.",
    rooms={
        "The Mouth": room(lobes((24, 119, 14, 11)), "mud"),
        "The First Bend": room(lobes((40, 98, 30, 16)), "mud"),
        "The Oxbow": room(lobes((112, 104, 16, 13)), "vein"),
        "The Middle Reach": room(lobes((84, 78, 32, 16)), "mud"),
        "The Dead Bend": room(lobes((22, 58, 15, 14)), "vein"),
        "The Last Bend": room(lobes((62, 46, 28, 14)), "mud"),
        "The Sump": room(lobes((104, 26, 28, 19)), "flesh", "wall_flesh", []),
    },
    links=[([(26, 114), (32, 102)], 10, "mud"), ([(60, 92), (68, 84)], 16, "mud"), ([(66, 66), (60, 56)], 16, "mud"), ([(80, 38), (90, 32)], 14, "mud"),
           ([(66, 104), (98, 106)], 7, "vein"), ([(112, 94), (106, 86)], 8, "vein"), ([(20, 88), (20, 70)], 8, "vein"), ([(32, 52), (42, 48)], 8, "vein"),
           ([(112, 70), (118, 54), (112, 42)], 7, "vein")],
    floors={"mud": (DW + "ooze_mud", .90), "vein": (DW + "cave_seep", .86), "flesh": (DW + "flesh_mat", .80)},
    walls={"wall": (DW + "cave_wall", .66), "wall_flesh": (DW + "flesh_growth", .58)},
    pools=[(28, 98, 10, 5, 0), (50, 96, 10, 5, 0), (74, 80, 11, 5, 0), (96, 78, 11, 5, 0), (54, 47, 11, 4.4, 0), (74, 45, 8, 4, 0), (112, 105, 7, 4, 0), (104, 22, 12, 7, 0)],
    water=(DW + "toxic_water", .66, DW + "black_pond", .80), glows=[("pool", (180, 215, 60), 2.0, .20)],
    bosses=[(100, 36, "The Drowned Thing")], final="The Drowned Thing", chests=[(116, 110), (16, 56), (122, 32)],
    edge=_MUD, bits=[("den_leg_bones", 1), ("den_rock_rubble", 1), ("dw_bone_heap", 1)],
    dressing=[
        # what's come down, and what's been kept
        ("dw_iron_lamp", 119, 22, 6, "core"), ("dw_black_well", 86, 24, 4, "core"), ("dw_wagon_wreck", 90, 15, 4, "core"), ("dw_rotted_signpost", 122, 28, 4, "core"),
        ("dw_rotted_angel", 113, 37, 5, "core"), ("dw_sample_crate", 87, 34, 3, "core"), ("dw_iron_fence", 118, 35, 3, "core"), ("dw_flesh_mass", 80, 28, 5, "core"),
        ("dw_wagon_wreck", 58, 104, 4, "core"), ("dw_rotted_signpost", 40, 88, 4, "core"), ("dw_dissolved_deer", 104, 88, 3, "core"), ("dw_carcass_heap", 86, 68, 3, "core"),
        ("dw_quarantine_stake", 18, 116, 4, "core"), ("dw_quarantine_stake", 32, 118, 4, "core"), ("dw_split_tree", 24, 50, 5, "core"), ("dw_tumour_growth", 64, 36, 5, "core"),
        ("dw_slag_crystals", 118, 98, 4, "core"), ("dw_slag_crystals", 14, 62, 4, "core"), ("dw_fume_vent", 68, 70, 3, "core"), ("dw_fume_vent", 110, 70, 3, "core"),
    ])

KIT = CaveKit("deadwind", {NEST: P_NEST, SEEP: P_SEEP})
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
SIZE = {n: p["size"] for n, p in KIT.plans.items()}
DESC = {n: p["desc"] for n, p in KIT.plans.items()}
PORTAL = {n: p["door"] for n, p in KIT.plans.items()}
START = {n: p["start"] for n, p in KIT.plans.items()}
build, generate = KIT.build, KIT.generate
