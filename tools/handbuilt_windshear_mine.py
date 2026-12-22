"""
Hand-built Windshear Mine, 27-30: the Venture Co.'s dig under Windshear Crag (docs/stonetalon_brief.md). Rebuilt 22 Dec 2026
(Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same
names, bosses, loot and quests.

THE BREAKTHROUGH. A cart road up from the adit, the Sorting Cut west and the Blasting Gallery east round a pillar of bad rock they daren't
touch, and the bottom of a chimney they blew their way into by accident, with daylight coming down it. What you remember: the board by the
door. It says how many days it's been since the last explosion, and it's nought, and there's a whole crate of spare noughts under it.

HARD CONTRACTS (world/portal_manager.py): the door(s) and the start(s). THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, rect, room

NAME, PARENT = "Windshear Mine", "Stonetalon East"
BAKED = BAKED_DIR = "assets/tiles/stonetalon/baked_windshear_mine"
STM, ASP, CS = "stonetalon/materials/st_", "aspen/materials/asp_", "caves/seamless/"

_WORKS = [("gob_ore_cart", 3), ("gob_ore_pile", 3), ("gob_rail_stack", 3), ("gob_mine_frame", 5), ("gob_scrap_heap", 3), ("gob_oil_drums", 3), ("rf_tool_rack", 3)]
_BOOM = [("gob_dynamite_crate", 3), ("gob_explosive_barrels", 4), ("gob_rocket_crates", 4), ("gob_dynamite_crate", 2), ("gob_scrap_heap", 3)]
PLAN = dict(
    region=PARENT, slug="windshear_mine", baked=BAKED, seed=1279, size=(144, 136), door=(72, 135), start=(72, 131),
    desc="The Venture Co.'s dig under Windshear Crag. There's a wind blowing down it, which there oughtn't to be, and there's ash on the floor, and somebody's "
         "put a safety notice up by the way in.",
    rooms={
        "The Adit": room(rect(54, 108, 90, 126, 1), "drift", edge=[]),
        "The Sorting Cut": room(rect(8, 56, 48, 102, 3), "drift", edge=_WORKS),
        "The Blasting Gallery": room(rect(96, 56, 136, 102, 3), "burnt", edge=_BOOM),
        "The Drift": room(rect(48, 60, 96, 98, 2), "drift", edge=[]),
        "Old Pumice's Hollow": room(lobes((118, 28, 19, 16)), "talus", edge=[("st_pumice_pile", 4), ("st_pumice_pile", 3), ("den_stalagmite_pair", 4), ("st_steam_vents", 4)]),
        "The Breakthrough": room(lobes((54, 27, 36, 19)), "ash", "wall_open", []),
    },
    links=[([(72, 112), (72, 92)], 15, "drift"), ([(44, 80), (54, 80)], 13, "drift"), ([(90, 80), (100, 80)], 13, "drift"), ([(66, 64), (60, 40)], 14, "ash"), ([(26, 60), (34, 36)], 12, "ash"), ([(117, 60), (118, 40)], 13, "talus"), ([(102, 28), (86, 27)], 11, "ash")],
    floors={"drift": (STM + "camp_earth", .56), "burnt": (STM + "ash_splinters", .72), "talus": (ASP + "talus", .74), "ash": (ASP + "ash_patch", .78)},
    walls={"wall": (STM + "basalt_cliff", .60), "wall_open": (STM + "sandstone_cliff", .66)},
    rocks=[(66, 72, 78, 86), (64, 75, 80, 83)],
    bosses=[(54, 25, "Driller Mozzik"), (120, 27, "Old Pumice")], final="Driller Mozzik", chests=[(14, 98), (130, 98), (28, 20)], bits=[("den_rock_rubble", 1)],
    dressing=[
        # the board, and the noughts
        ("dw_names_board", 62, 113, 5, "core"), ("gob_dynamite_crate", 57, 114, 2, "core"), ("cs_scroll_crate", 67, 114, 2, "core"), ("gob_searchlight_tower", 84, 114, 5, "core"), ("den_torch", 57, 122, 3, "core"), ("den_torch", 87, 122, 3, "core"),
        # the road up, and the pillar nobody's to touch
        *[("gob_mine_frame", x, 66, 5, "core") for x in (56, 88)], *[("gob_claim_marker", x, y, 4, "core") for x, y in ((60, 88), (84, 70))], ("gob_payroll_cart", 88, 92, 4, "core"), ("gob_tarp_leanto", 54, 92, 4, "core"),
        ("gob_steam_drill", 28, 74, 5, "core"), ("gob_boiler_tank", 116, 76, 5, "core"), ("st_powder_kegs", 108, 88, 4, "core"), ("st_powder_kegs", 124, 88, 4, "core"),
        # what they blew their way into
        ("gob_steam_drill", 70, 22, 6, "core"), ("gob_scrap_heap", 38, 34, 4, "core"), ("gob_pipe_tangle", 72, 34, 4, "core"), *[("asp_snag_charred", x, y, 5, "core") for x, y in ((30, 28), (44, 14), (80, 20))], ("asp_deadfall_pile", 54, 13, 5, "core"), ("st_harpy_nest", 66, 14, 4, "core"), ("st_harpy_nest", 26, 36, 4, "core"),
    ])

KIT = CaveKit("windshear", {NAME: PLAN})
W, H = PLAN["size"]
DESC, PORTAL = PLAN["desc"], PLAN["door"]
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES[NAME], KIT.CHESTS[NAME], KIT.ROOM_NAMES[NAME]


def build_windshear_mine():
    return KIT.build(NAME)


def generate_windshear_mine():
    return KIT.generate(NAME)
