"""
Hand-built: the Glass Vale's dungeon and its two caves (docs/snow_globe_brief.md, Christmas Day 2026).

THE SLEEPING CAT (184x168), level 9-11. It's a cat, curled up on the rug, and you're walking about on her. You mustn't wake her.
    The Tail (the way in)  1 The Old Flea     The Back     The Neck  2 The Bell She Lost     The Stripes     Between Her Shoulders  3 The Burr     The Head (heroic only)  The Rat She Never Caught
THE WALNUT (116x112), level 6-8 ......... half of a walnut, with the nut in it
THE CRACKER (172x88), level 8-10 ........ a cracker, and nobody's pulled it

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_snow_globe_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE (the door's own tile on the map above).
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each
from tools.handbuilt_mythic_wings_4 import _arc

CAT, NUT, CRACKER = "The Great Cat's Den", "The Walnut", "The Midwinter Chest"
FLOORS = (CAT, NUT, CRACKER)
GLOBE, SHELF = "The Glass Vale", "The Giant's Hall"
REGION = {CAT: SHELF, NUT: GLOBE, CRACKER: SHELF}
SIZE = {CAT: (184, 168), NUT: (116, 112), CRACKER: (172, 88)}
DOOR = {CAT: (150, 167), NUT: (58, 111), CRACKER: (86, 87)}
START = {CAT: (150, 159), NUT: (58, 103), CRACKER: (86, 79)}
OUTSIDE = {CAT: (112, 176), NUT: (152, 48), CRACKER: (190, 142)}
FAST = (100, 60)
DESC = {
    CAT: "It's warm in here, and it's dark, and it smells of woodsmoke and cat. There's a blanket on the floor that's as big as a barn, and there's something lying on it, and it's breathing. She's as long as a longboat. It'd be a very good idea to tiptoe.",
    NUT: "It's a walnut, and it's as big as a church hall. It smells of the back of a cupboard. Somebody's been in here with a broom, and there's a row of little coats on a row of little pegs.",
    CRACKER: "It's the inside of a strongbox, and it's as big as a barn. There's red cloth on the walls, and there's gold thread in it. There are two handles on the lid, one at either end, and they're a long way apart. It's been made so that it wants two people.",
}
SK, CL, CS, PL, WT = "sky/ground/", "cold_lands/ground/", "caelora/ground/", "plaguelands/ground/", "worldtree/ground/"
_bare = dict(edge=[], bits=[])
PLANS = {}
PLANS[CAT] = dict(
    seed=3901,
    rooms={
        "The Cat's Door": room(rect(136, 142, 162, 156, 2), "stone", edge=[("fe_woodpile", 3)]), "The Woodpile": room(poly((86, 126), (124, 122), (130, 138), (118, 150), (84, 150), (76, 138)), "boards", edge=[("fe_woodpile", 3), ("fe_woodpile", 3)]),
        "The Scraps": room(lobes((36, 118, 20, 16)), "stone", edge=[("fe_bone_pile", 3)]), "Behind the Chimney": room(poly((28, 46), (60, 36), (112, 34), (134, 52), (130, 84), (104, 98), (56, 96), (34, 78)), "blanket", edge=[]),
        "The Warm Bricks": room(rect(140, 58, 170, 92, 2), "brick", edge=[("fe_woodpile", 3)]), "_her": room(lobes((82, 66, 30, 19), (108, 58, 13, 11)), "fur", **_bare),
    },
    links=[([(150, 148), (150, 164)], 13, "stone"), ([(142, 148), (120, 138)], 11, "boards"), ([(82, 136), (62, 128), (46, 122)], 11, "boards"), ([(38, 106), (42, 92), (50, 80)], 13, "stone"), ([(128, 66), (144, 72)], 11, "brick"), ([(154, 88), (154, 116), (150, 146)], 9, "brick")],
    pools=[], floors={"stone": (CS + "cs_marble_grid", .5), "boards": (WT + "wt_heartwood_floor", .6), "blanket": (CS + "cs_patchwork_rugs", .55), "fur": ("frontier_town/interiors/floor_fur_carpet", .95), "brick": ("mulgore/ground/na_mesa_clay", .74)},
    walls={"wall": ("deadwind/ground/dw_rock_wall", .4)}, glows=[("brick", (255, 170, 90), 4.0, .2), ("fur", (255, 210, 150), 2.4, .1)],
    bosses=[(100, 136, "The Old Flea"), (38, 118, "The Bell She Lost"), (84, 64, "The Burr in Her Side"), (154, 74, "The Rat She Never Caught")], final="The Burr in Her Side",
    dressing=[*each(5, ("fe_woodpile", 92, 126), ("fe_woodpile", 110, 126)), *each(3, ("ip_crates", 24, 124), ("ip_barrel_stack", 162, 62))], bits=[], chests=[(26, 112), (124, 88), (164, 86)],
)
PLANS[NUT] = dict(
    seed=3902,
    rooms={"The Way In": room(rect(49, 92, 67, 106, 2), "shell", edge=[]), "The Shell": room(lobes((58, 58, 38, 31)), "shell", edge=[]), "_kernel": room(lobes((62, 50, 20, 14), (44, 58, 11, 9)), "nut", **_bare), "The Mice's Rooms": room(lobes((100, 34, 13, 11)), "nut", edge=[("ip_drawers", 3)]), "The Larder": room(lobes((16, 26, 13, 11)), "dark", edge=[("ip_crates", 3)])},
    links=[([(58, 98), (58, 80)], 13, "shell"), ([(84, 44), (94, 38)], 9, "shell"), ([(34, 40), (24, 32)], 9, "dark")], pools=[], floors={"shell": (WT + "wt_carved_bark", .82), "nut": (CS + "cs_gold_sand", .8), "dark": (WT + "wt_rot_bark", .7)}, walls={"wall": (WT + "wt_root_bark", .4)}, glows=[("nut", (255, 230, 190), 3.0, .14)],
    bosses=[(60, 48, "The Nutcracker, Off Duty")], final="The Nutcracker, Off Duty", fixed_spawns=False, dressing=[*each(3, ("ip_drawers", 32, 50), ("ip_chair", 84, 62), ("ip_chair", 102, 38)), *each(4, ("ip_bench", 40, 74))], bits=[], chests=[(16, 28), (106, 30)],
)
PLANS[CRACKER] = dict(
    seed=3903,
    rooms={"The Way In": room(rect(77, 64, 95, 82, 2), "iron", edge=[]), "The Middle of It": room(rect(48, 26, 124, 62, 3), "red", edge=[("ip_trunk", 3)]), "_star": room(lobes((86, 43, 17, 11)), "gold", **_bare), "The West End": room(rect(6, 34, 40, 72, 2), "wood", edge=[("ip_crates", 3)]), "The East End": room(rect(132, 14, 166, 46, 2), "wood", edge=[("ip_trunk", 3)])},
    links=[([(86, 74), (86, 56)], 13, "iron"), ([(30, 50), (60, 50)], 11, "wood"), ([(112, 38), (144, 36)], 11, "wood")], pools=[], floors={"iron": (SK + "ab_iron_plates", .7), "red": (PL + "pl_cathedral_runner", 1.0), "gold": (SK + "ae_gold_floor", .9), "wood": (WT + "wt_heartwood_floor", .74)}, walls={"wall": (SK + "ab_iron_plates", .36)}, glows=[("gold", (255, 220, 130), 4.0, .24)],
    bosses=[(22, 52, "The Joke That Nobody Got")], final="The Joke That Nobody Got", fixed_spawns=False, dressing=[*each(6, ("ip_wardrobe", 60, 30), ("ip_wardrobe", 112, 30)), *each(5, ("coin_chest", 86, 34), ("sn_streamers", 70, 34), ("sn_streamers", 102, 34))], bits=[], chests=[(152, 24), (116, 32)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
FL, HB, MD, PU = "Cat Flea", "Hooked Burr", "Wall Rat", "Cold Draft"
TRASH = {CAT: [(146, 150, 9, (FL, FL, FL)), (118, 138, 9, (FL, FL, HB)), (88, 142, 9, (HB, FL, FL)), (56, 124, 10, (MD, MD, PU)), (44, 98, 10, (PU, PU, HB)), (52, 52, 10, (FL, FL, HB)), (110, 86, 10, (HB, HB, PU)), (140, 70, 11, (MD, MD, MD))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 7, "size": 0.3, "fall": 2, "wind": 1, "sway": 6, "spin": 0}
_SLUG = {CAT: "cat", NUT: "walnut", CRACKER: "cracker"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="snowglobe_" + _s, baked=f"assets/tiles/snow_globe/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .12}, particles=_DUST))
KIT = CaveKit("snowglobe_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
