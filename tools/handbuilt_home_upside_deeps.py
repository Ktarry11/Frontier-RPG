"""
Hand-built: the Upside-Down Forest's dungeon and its two caves (docs/upside_down_brief.md, 26 Dec 2026).

THE CROWN (184x188), level 33-34 ... you go down the inside of the Old Well to get to the top of the tree: bark, then boughs, then green leaves, then gold ones, and then it's all in flower
    The Bole  1 Old Hollow    The First Fork    The Owl's Bough  2 The Owl Who Sleeps Standing Up    The Rain Trap  3 Puddle That Fell In    The Gold Leaves  4 The Star-Moss
    The Blossom  5 What's Eating the Blossom    The Forgotten Store (heroic only)  The Squirrel Who Remembers Where
THE LARDER (124x112), level 31-32 ...... round rooms, and every one of them's full of nuts, and somebody's counting
UNDER THE POND (120x104), level 32-33 .. it's the inside of a pool that's hanging in the air. You can see your own boots going by overhead

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_upside_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, room
from tools.handbuilt_mythic_wings import each, ring

CROWN, LARDER, POND = "The Crown", "The Larder", "Under the Pond"
FLOORS = (CROWN, LARDER, POND)
WOOD = "The Upside-Down Forest"
REGION = {f: WOOD for f in FLOORS}
SIZE = {CROWN: (184, 188), LARDER: (124, 112), POND: (120, 104)}
DOOR = {CROWN: (92, 187), LARDER: (104, 111), POND: (60, 103)}
START = {CROWN: (92, 179), LARDER: (104, 103), POND: (60, 95)}
OUTSIDE = {CROWN: (112, 94), LARDER: (212, 78), POND: (14, 62)}
DESC = {
    CROWN: "There's a stair cut into the inside of the trunk, and you go down it for a long time. It ought to be getting darker, and it's getting lighter. The walls have gone from brown to green. There's a wind, and it's coming from underneath, and it smells of flowers.",
    LARDER: "It's a round hole with a round door, and you've got to duck. It's nuts. It's nuts from the floor to the roof, and they've been sorted, and there are little signs. Somewhere at the back a very small voice says, 'Four thousand and eleven.'",
    POND: "You put your head in, and you go up. It's like being inside a marble. The light's all wobbly. There's a newt, a long way off, standing on the ceiling, and you've got a feeling that he thinks it's you who's wrong.",
}
WT, MG, FE, AZ, CS = "worldtree/ground/wt_", "moonglade/ground/mg_", "feralas/ground/fe_", "azshara/ground/az_", "caelora/ground/cs_"
_bare = dict(edge=[], bits=[])
_BARK = [("cs_root_knot", 4), ("wt_shelf_fungus", 4), ("wt_pale_mushrooms", 3)]
_BOUGH = [("wt_side_branch", 5), ("wt_ferns", 3), ("wt_seed_pod", 3), ("wt_lichen_tuft", 3)]
_LEAF, _GOLDEN, _BLOOM = [("fe_bigleaf_bush", 4), ("wt_ferns", 3), ("wt_leaf_crown", 5)], [("az_gold_tree", 6), ("wt_fallen_leaf", 3), ("mg_gold_flowers", 3)], [("mg_blossom_tree", 7), ("wt_blossoms", 4), ("mg_star_flowers", 3), ("cr_lupins", 3)]


def _petal(cx, cy, turn, long, wide):
    """One petal of the flower on the floor."""
    import math
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    pts = [(.12, -.12), (.35, -.38), (.68, -.5), (.92, -.3), (1.0, 0), (.92, .3), (.68, .5), (.35, .38), (.12, .12)]
    return room(poly(*[(cx + (u * long * c - v * wide * s) * 1.5, cy + (u * long * s + v * wide * c)) for u, v in pts]), "pink", **_bare)


PLANS = {}
PLANS[CROWN] = dict(
    seed=5901,
    rooms={
        "The Bole": room(lobes((92, 162, 26, 17)), "bark", edge=_BARK), "_rings3": room(lobes((92, 162, 19, 12)), "heart", **_bare), "_rings2": room(lobes((92, 162, 13, 8)), "bark", **_bare), "_rings1": room(lobes((92, 162, 7, 4)), "heart", **_bare),
        "The First Fork": room(poly((80, 126), (98, 118), (112, 124), (108, 138), (90, 142), (78, 136)), "mossy", edge=_BOUGH), "The Owl's Bough": room(poly((22, 110), (44, 98), (66, 104), (70, 118), (52, 130), (28, 126)), "mossy", edge=_BOUGH), "_perch": room(lobes((46, 114, 14, 9)), "heart", **_bare),
        "The Rain Trap": room(lobes((146, 112, 24, 19)), "leaf", edge=_LEAF), "_trap": room(lobes((146, 112, 13, 9)), "soft", **_bare), "The Gold Leaves": room(poly((122, 58), (146, 50), (166, 60), (168, 78), (146, 86), (126, 78)), "gold", edge=_GOLDEN),
        "The Forgotten Store": room(lobes((26, 62, 17, 14)), "bark", edge=[("wt_seed_pod", 4), ("cs_trunk_stack", 4), ("fe_egg_cluster", 3)]),
        "The Blossom": room(poly((48, 28), (70, 10), (114, 8), (136, 24), (132, 48), (108, 62), (72, 62), (50, 50)), "leaf", edge=_BLOOM), **{f"_petal{i}": _petal(92, 36, 36 + i * 72, 24, 15) for i in range(5)}, "_eye": room(lobes((92, 36, 9, 6)), "gold", **_bare),
    },
    links=[([(92, 172), (92, 184)], 13, "bark"), ([(92, 150), (94, 136)], 13, "bark"), ([(82, 130), (62, 118)], 13, "mossy"), ([(108, 128), (128, 118)], 13, "mossy"), ([(148, 98), (146, 80)], 13, "leaf"), ([(128, 66), (116, 58), (106, 50)], 13, "gold"), ([(38, 104), (30, 72)], 9, "bark")],
    pools=[(134, 104, 5, 3, 0), (158, 118, 5, 3, 0), (150, 100, 4, 2, 0)], water=(MG + "lake_mid", 1.0, MG + "lake_mid", .8), solid_pools=0.7,
    floors={"bark": (WT + "root_moss", .85), "heart": (WT + "dappled_bark", 1.0), "mossy": (WT + "bark_moss", 1.0), "leaf": (FE + "fern_floor", 1.05), "soft": (FE + "sorrel_moss", 1.05), "gold": (AZ + "leaf_gold", 1.0), "pink": ("upside/ground/ud_petal", .74)}, walls={"wall": (WT + "bark_moss", .42)},
    glows=[("bark", (255, 200, 130), 4.0, .12), ("mossy", (200, 255, 150), 4.0, .14), ("leaf", (170, 255, 140), 5.0, .2), ("gold", (255, 220, 110), 5.0, .26), ("pink", (255, 170, 215), 6.0, .16), ("soft", (190, 255, 160), 4.0, .14)],
    bosses=[(92, 160, "Old Hollow"), (46, 114, "The Owl Who Sleeps Standing Up"), (146, 113, "Puddle That Fell In"), (146, 68, "The Star-Moss"), (92, 38, "What's Eating the Blossom"), (24, 62, "The Squirrel Who Remembers Where")], final="What's Eating the Blossom",
    dressing=[*each(6, ("cs_branch_lantern", 80, 176), ("cs_branch_lantern", 104, 176)), *each(8, ("cs_root_arch", 94, 146)), *each(5, ("ud_pool_small", 140, 122), ("ud_pool_small", 156, 106)), *each(6, ("cs_leaf_chimes", 34, 104)), *ring("mg_blossom_tree", 7, 92, 36, 36, 20, (25, 75, 105, 155, 205, 335))], bits=[], chests=[(20, 54), (166, 104), (62, 20)],
)
_NUTS = [("wt_seed_pod", 3), ("fe_egg_cluster", 3), ("cs_trunk_stack", 4), ("wt_seed_pod", 4)]
PLANS[LARDER] = dict(
    seed=5902,
    rooms={"The Round Door": room(lobes((104, 92, 12, 11)), "loam", edge=_NUTS), "Acorns": room(lobes((70, 82, 17, 14)), "loam", edge=_NUTS), "Hazels": room(lobes((36, 92, 12, 11)), "loam", edge=_NUTS), "Not Sure": room(lobes((92, 48, 12, 11)), "loam", edge=_NUTS), "The Best Ones": room(lobes((44, 36, 26, 20)), "litter", edge=_NUTS), "_pile": room(lobes((44, 36, 14, 10)), "gold", **_bare)},
    links=[([(98, 90), (80, 84)], 10, "loam"), ([(58, 86), (44, 90)], 9, "loam"), ([(78, 72), (88, 56)], 9, "loam"), ([(62, 72), (52, 52)], 11, "loam"), ([(82, 46), (64, 40)], 8, "loam")],
    pools=[(74, 90, 4, 2, 0)], water=(MG + "lake_mid", .8, MG + "lake_mid", .6), solid_pools=0.6, floors={"loam": (FE + "loam_roots", 1.1), "litter": (FE + "leaf_litter", 1.05), "gold": (AZ + "leaf_gold", 1.0)}, walls={"wall": (WT + "root_moss", .45)}, glows=[("loam", (255, 200, 130), 4.0, .14), ("gold", (255, 220, 120), 5.0, .22)],
    bosses=[(44, 38, "The One Who's Been Counting")], final="The One Who's Been Counting", fixed_spawns=False, dressing=[*each(4, ("cs_signpost", 82, 76), ("cs_signpost", 44, 84), ("cs_signpost", 60, 44))], bits=[], chests=[(30, 98), (98, 42)],
)
_WET = [("mg_lily_cluster", 3), ("mg_reed_bed", 4), ("mg_shore_boulders", 3), ("mg_moon_lilies", 3)]
PLANS[POND] = dict(
    seed=5903,
    rooms={"Where You Came Up": room(lobes((60, 86, 14, 10)), "water", edge=_WET), "The Left Eye": room(lobes((26, 64, 15, 13)), "water", edge=_WET), "The Right Eye": room(lobes((94, 64, 15, 13)), "water", edge=_WET), "The Lid": room(poly((30, 24), (50, 12), (74, 12), (92, 24), (86, 40), (60, 46), (36, 40)), "pale", edge=_WET), "_sun": room(lobes((61, 28, 14, 9)), "sun", **_bare)},
    links=[([(50, 82), (34, 72)], 10, "water"), ([(70, 82), (86, 72)], 10, "water"), ([(28, 54), (42, 36)], 10, "water"), ([(92, 54), (80, 36)], 10, "water")],
    pools=[(24, 66, 6, 4, 0), (96, 66, 6, 4, 0)], water=(MG + "lake_mid", .7, MG + "lake_mid", .5), solid_pools=0.7, floors={"water": (MG + "lake_mid", .95), "pale": (MG + "lake_ripple", 1.1), "sun": ("round_road/ground/rr_raked_gravel", 1.0)}, walls={"wall": (MG + "lake_mid", .32)}, glows=[("water", (120, 210, 255), 5.0, .24), ("pale", (170, 225, 255), 5.0, .2), ("sun", (255, 240, 190), 6.0, .34)],
    bosses=[(61, 28, "The Newt on the Ceiling")], final="The Newt on the Ceiling", fixed_spawns=False, dressing=[*each(3, ("mg_lily_cluster", 48, 20), ("mg_lily_cluster", 76, 22))], bits=[], chests=[(16, 56), (104, 56)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
BB, LM, SP, PS, CG = "Borer in the Bole", "Leaf Mite, Well Fed", "Sprite Who's Allergic", "Loose Petal", "Bough With a Grudge"
TRASH = {CROWN: [(78, 156, 33, (BB, BB, CG, BB)), (106, 168, 33, (BB, CG, BB, BB)), (94, 128, 33, (CG, BB, BB, CG)), (74, 124, 33, (LM, BB, LM, BB)), (34, 118, 33, (CG, LM, CG, LM)), (120, 122, 33, (LM, LM, SP, LM)), (138, 100, 33, (SP, LM, SP, LM)), (158, 110, 33, (LM, SP, LM, CG)), (148, 90, 34, (SP, SP, LM, SP)), (132, 72, 34, (SP, LM, SP, CG)), (160, 70, 34, (LM, LM, LM, SP)),
                 (114, 56, 34, (PS, SP, PS, SP)), (66, 44, 34, (PS, PS, LM, PS)), (116, 26, 34, (PS, LM, PS, PS)), (34, 84, 33, (BB, BB, CG, BB))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_ember"], "count": 5, "size": 0.25, "fall": -4, "wind": 1, "sway": 8, "spin": 0}
_SLUG = {CROWN: "crown", LARDER: "larder", POND: "pond"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="upside_" + _s, baked=f"assets/tiles/upside/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .12}, particles=_DUST))
KIT = CaveKit("upside_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
