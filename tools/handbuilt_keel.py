"""
Hand-built The Keel, 53-54: the root of the Anchorfields' third anchor, inside the shelf. Kyle, 20 Nov 2026: "hallway simulators are boring
and uninspired", "aurelion is ancient, we are new". Rebuilt 22 Dec 2026
(Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same
names, bosses, loot and quests.

THE CHAINWELL. A round hall with a shaft in the floor and the anchor chain going down it into open sky, the Ballast Halls west, the Wardens'
Last Post east, and the keel itself at the bottom, cracked. What you remember: the captain's got a bed made up and a lamp lit for whoever's
coming to relieve him, and by the look of the lamp he's been filling it every night.

The Crystal Keel is where Oliver cuts his glass (tools/recruit_quests_content.py): keep the name.

HARD CONTRACTS (world/portal_manager.py): the door(s) and the start(s). THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, rect, room

NAME, PARENT = "The Keel", "The Anchorfields"
BAKED = BAKED_DIR = "assets/tiles/sky/baked_keel"
SK = "sky/ground/"

PLAN = dict(
    region=PARENT, slug="keel", baked=BAKED, seed=1277, size=(148, 140), door=(74, 0), start=(74, 5),
    desc="The root of the third anchor, inside the shelf: the crystal keel it was grown round a thousand years ago, and the shaft the chain goes down. There's a "
         "wind coming up it. Every so often the whole place drops about an inch.",
    rooms={
        "The Root Stair": room(rect(60, 6, 88, 18, 1), "slab", edge=[]),
        "The Chainwell": room(lobes((74, 46, 44, 27)), "stone", edge=[]),
        "The Ballast Halls": room(rect(6, 60, 38, 108, 2), "granite", "wall_bronze", [("kh_quarry_blocks", 4), ("kh_quarry_blocks", 3), ("kh_chain_anchor", 4)]),
        "The Wardens' Last Post": room(rect(108, 60, 142, 108, 2), "slab", edge=[]),
        "The Crystal Keel": room(lobes((74, 110, 38, 21)), "vein", "wall_keel", []),
    },
    links=[([(74, 14), (74, 28)], 14, "slab"), ([(42, 56), (26, 70)], 13, "granite"), ([(106, 56), (122, 70)], 13, "slab"), ([(34, 100), (48, 106)], 13, "granite"), ([(112, 100), (100, 106)], 13, "slab"), ([(74, 70), (74, 94)], 14, "vein")],
    floors={"slab": (SK + "ae_marble_cobbles", .72), "stone": (SK + "ae_engraved_stone", .74), "granite": (SK + "kh_quartz_granite", .72), "vein": (SK + "sk_crystal_veins", .82)},
    walls={"wall": (SK + "sk_ancient_wall", .62), "wall_bronze": (SK + "kh_bronze_wall", .60), "wall_keel": (SK + "ab_wall_crystal", .60)},
    solid_pools=0.96, pools=[(74, 46, 19, 12, 0)], water=(SK + "sk_cloud_thin", .90, SK + "sk_cloud_thin", .76), glows=[("pool", (150, 200, 255), 2.6, .30), ("vein", (110, 170, 255), 1.0, .14)],
    bosses=[(74, 112, "The Keel-Heart"), (126, 82, "Warden-Captain Oris Hale")], final="The Keel-Heart", chests=[(12, 104), (136, 104), (100, 34)], bits=[("den_rock_rubble", 1)],
    dressing=[
        # the chain
        *[("kh_chain_anchor", x, y, 6, "core") for x, y in ((50, 34), (98, 34), (50, 60), (98, 60))], ("ae_chain_hoist", 62, 28, 6, "core"), ("ae_chain_hoist", 87, 28, 6, "core"), ("sk_sky_chain", 40, 46, 6, "core"), ("sk_sky_chain", 109, 46, 6, "core"),
        # the ballast
        *[("kh_gravity_sled", x, y, 5, "core") for x, y in ((22, 76), (22, 92))], ("kh_crane", 14, 68, 5, "core"),
        # the post: eleven beds nobody's slept in, and one that's been turned down
        *[("dh_bedrolls", x, y, 2, "core") for y in (92, 98, 104) for x in (114, 120, 132)], ("ae_soldier_tent", 136, 68, 5, "core"), ("dh_bedrolls", 114, 70, 3, "core"), ("ae_lamp_post", 118, 69, 4, "core"), ("ae_captain_chair", 126, 70, 3, "core"), ("ae_chart_desk", 126, 66, 4, "core"),
        ("ae_banner", 111, 80, 5, "core"), ("ae_banner", 139, 80, 5, "core"), ("ab_lance_rack", 138, 90, 4, "core"), ("ae_supply_crates", 112, 86, 3, "core"),
        # the keel
        ("sk_crystal_spire", 74, 98, 9, "core"), ("sk_crystal_blue", 56, 102, 6, "core"), ("sk_crystal_blue", 93, 102, 6, "core"), ("sk_crystal_dim", 50, 116, 5, "core"), ("sk_crystal_dim", 98, 116, 5, "core"), ("ae_failing_pylon", 62, 124, 5, "core"), ("ae_failing_pylon", 87, 124, 5, "core"),
        ("ud_crystal_float", 66, 108, 4, "core"), ("ud_crystal_float", 83, 108, 4, "core"),
    ])

KIT = CaveKit("keel", {NAME: PLAN})
W, H = PLAN["size"]
DESC, PORTAL = PLAN["desc"], PLAN["door"]
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES[NAME], KIT.CHESTS[NAME], KIT.ROOM_NAMES[NAME]
PORTALS = {PORTAL: "The Anchorfields"}
ARRIVALS = {PORTAL: PLAN["start"]}


def build_keel_baked():
    return KIT.build(NAME)


def generate_keel():
    return KIT.generate(NAME)
