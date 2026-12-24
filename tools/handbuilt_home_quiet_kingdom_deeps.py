"""
Hand-built: the Quiet Kingdom's dungeon and its cave (docs/quiet_kingdom_brief.md, 24 Dec 2026).

THE KING'S SECOND FUNERAL (150x190), level 14-17. King Osmund the Brief reigned for nine days, and the funeral was the only thing that he was ever really there for. The
people who ran it had been hired by the day, and they saw no reason to stop. The place is a coffin, seen from above: wide at the shoulders and narrow at the feet.
    The Foot ............. the narrow end, south    1 The Herald of Nobody in Particular
    The Funeral Tea ...... off the east side        2 Mother Suet, Who Does the Ham
    The Bell Room ........ off the west side        3 Old Bell-Rope
    The Shoulders ........ the widest part          4 The Weeping Committee
    The Head ............. the north end            5 The Stand-In                    (heroic only: The First Funeral)
THE PAUPERS' VAULT (118x126), level 13-15. Three to a bed and pay in advance. It's a set of bunks: one long stair with shelves off it, and somebody on every shelf.

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_quiet_kingdom_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR and START.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each, grid, ring

FUNERAL, VAULT = "The King's Second Funeral", "The Paupers' Vault"
FLOORS = (FUNERAL, VAULT)
REGION = {f: "The Quiet Kingdom" for f in FLOORS}
SIZE = {FUNERAL: (150, 190), VAULT: (118, 126)}
DOOR = {FUNERAL: (75, 189), VAULT: (59, 125)}
START = {FUNERAL: (75, 181), VAULT: (59, 117)}
OUTSIDE = {FUNERAL: (104, 14), VAULT: (28, 48)}
FAST = (75, 2)
DESC = {
    FUNERAL: "There's organ music, and it's been the same four bars since you came in. Somebody hands you a black armband and asks you how you knew him.",
    VAULT: "It's bunks, all the way down. A lot of people are pretending to be asleep, and there's a sign that says, 'No Haunting After Ten.'",
}
MG, PL, DW = "moonglade/ground/mg_", "plaguelands/ground/pl_", "deadwind/ground/dw_"
_bare = dict(edge=[], bits=[])
_PEWS = [("ek_angel_statue", 5), ("uc_coffin_stack", 4), ("spirit_brazier", 4), ("uc_coffin_stack", 4)]
PLANS = {}
PLANS[FUNERAL] = dict(
    seed=1811,
    rooms={
        "The Coffin": room(poly((58, 176), (92, 176), (122, 84), (100, 14), (50, 14), (28, 84)), "marble", edge=_PEWS),
        "The Funeral Tea": room(rect(118, 112, 142, 150, 4), "plank", edge=[("ip_keg_rack", 3), ("ip_crates", 3), ("stv_barrel_stack_orc", 3)]),
        "The Bell Room": room(lobes((18, 134, 13, 18)), "flag", edge=[("dw_gravestone", 3), ("uc_coffin_stack", 4)]),
        "_runner": room(rect(70, 20, 80, 180), "carpet", **_bare), "_cross": room(rect(36, 80, 114, 88), "carpet", **_bare), "_bier": room(lobes((75, 34, 15, 10)), "bier", **_bare),
        "_c1": room(lobes((132, 40, 8, 7)), "flag", **_bare), "_c2": room(lobes((14, 48, 7, 7)), "flag", **_bare),
    },
    links=[([(104, 130), (122, 130)], 8, "plank"), ([(46, 132), (26, 134)], 8, "flag"), ([(112, 50), (128, 42)], 5, "flag"), ([(38, 56), (18, 50)], 5, "flag"), ([(75, 18), (75, 2)], 6, "marble")],
    pools=[], more_doors=[FAST],
    floors={"marble": (PL + "uther_marble", .62), "carpet": (PL + "cathedral_runner", .8), "plank": ("caelora/ground/cs_inn_planks", .7), "flag": (PL + "mossy_flag", .8), "bier": (MG + "petal_carpet", .85)},
    walls={"wall": (DW + "rock_wall", .5)}, glows=[("carpet", (190, 130, 255), 1.6, .08), ("bier", (170, 200, 255), 3.0, .26)],
    bosses=[(75, 162, "The Herald of Nobody in Particular"), (130, 130, "Mother Suet, Who Does the Ham"), (18, 134, "Old Bell-Rope"), (75, 84, "The Weeping Committee"), (75, 36, "The Stand-In")],
    heroic_bosses=[(52, 58, "The First Funeral")], final="The Stand-In",
    dressing=[*grid(("ip_bench",), 2, (52, 57, 62, 88, 93, 98), (104, 110, 116, 122, 138, 144, 150)), *grid(("ip_bench",), 2, (48, 54, 60, 90, 96, 102), (96, 72, 66, 60)), *each(6, ("ek_angel_statue", 58, 26), ("ek_angel_statue", 92, 26), ("uc_throne", 75, 20)),
              *each(4, ("spirit_brazier", 66, 42), ("spirit_brazier", 84, 42), ("spirit_brazier", 66, 154), ("spirit_brazier", 84, 154), ("uc_coffin_stack", 42, 72), ("uc_coffin_stack", 108, 72)),
              *each(3, ("ip_table_dining", 130, 120), ("ip_table_dining", 130, 142), ("goods_table", 124, 136), ("goods_table", 137, 124)), *each(4, ("ip_lute_stand", 100, 96), ("ip_lute_stand", 50, 96)), *each(5, ("dw_crypt", 18, 122),)],
    bits=[("dw_gravestone", 2)], chests=[(134, 38), (12, 48), (136, 146), (10, 140)],
)
_BUNKS = {f"_b{i}": room(rect(x0, y, x1, y + 11, 3), "boards", edge=[("uc_coffin_stack", 4), ("uc_coffin_stack", 4), ("ip_cot", 2)]) for i, (x0, x1, y) in enumerate(((10, 48, 94), (70, 108, 80), (10, 48, 64), (70, 108, 50), (10, 48, 34)))}
PLANS[VAULT] = dict(
    seed=1812,
    rooms={"The Stair": room(rect(50, 22, 68, 120, 3), "flag", edge=[("dw_gravestone", 3), ("dw_iron_lamp", 5)]), "The Rent Office": room(lobes((59, 18, 24, 12)), "flag", edge=[("ip_trunk", 3), ("ip_crates", 3), ("dw_iron_lamp", 5)]),
           **{("The Bottom Bunk", "The Damp Bunk", "The Middle Bunk", "The Bunk With the Draught", "The Top Bunk")[i]: b for i, b in enumerate(_BUNKS.values())}},
    links=[([(44, 100), (56, 100)], 8, "boards"), ([(62, 86), (74, 86)], 8, "boards"), ([(44, 70), (56, 70)], 8, "boards"), ([(62, 56), (74, 56)], 8, "boards"), ([(44, 40), (56, 40)], 8, "boards")],
    pools=[(100, 86, 4, 3, 0)], water=(MG + "shallows_stone", .7, MG + "black_pool", .8), solid_pools=0.75,
    floors={"flag": (PL + "mossy_flag", .72), "boards": ("caelora/ground/cs_inn_planks", .55)}, walls={"wall": (DW + "rock_wall", .42)}, glows=[("pool", (120, 160, 210), 2.4, .2)],
    bosses=[(59, 20, "The Landlord of the Cheap Seats")], final="The Landlord of the Cheap Seats", fixed_spawns=False,
    dressing=[*each(3, ("ip_shop_counter", 59, 13), ("ip_globe", 44, 16), ("ip_goods_shelf", 74, 14)), *each(4, *[("uc_coffin_stack", x, y) for x, y in ((18, 100), (28, 100), (82, 86), (92, 58), (20, 70), (30, 40), (18, 40), (82, 56))])],
    bits=[("dw_gravestone", 2)], chests=[(14, 98), (104, 84), (14, 68), (104, 54), (14, 38)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
PB, HM, FT, CC, RW = "Pallbearer, Fourth Class", "Hired Mourner", "Footman of the Late King", "Cold Cut", "Relative Nobody Invited"
TRASH = {FUNERAL: [(75, 174, 14, (PB, PB, FT, HM)), (66, 142, 14, (HM, HM, PB, FT)), (86, 126, 14, (PB, FT, HM, PB)), (108, 130, 14, (RW, RW, FT, HM)), (132, 118, 15, (CC, CC, RW, FT)), (42, 130, 14, (HM, PB, HM, PB)), (16, 122, 15, (PB, PB, HM, FT)),
                   (75, 104, 15, (FT, RW, HM, PB)), (44, 86, 15, (HM, HM, FT, RW)), (106, 86, 15, (PB, FT, PB, RW)), (92, 60, 16, (FT, FT, HM, RW)), (56, 74, 16, (RW, PB, HM, FT)), (75, 54, 16, (FT, HM, PB, FT))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 6, "size": 0.3, "fall": 5, "wind": 1, "sway": 6, "spin": 0}
for _f, _p in PLANS.items():
    _s = "funeral" if _f == FUNERAL else "vault"
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="quiet_kingdom_" + _s, baked=f"assets/tiles/quiet_kingdom/baked_{_s}",
              packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .22}, particles=_DUST))
KIT = CaveKit("quiet_kingdom_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
