"""
Hand-built: the Underbed's dungeon and its cave (docs/underbed_brief.md, 24 Dec 2026).

THE PUMPHOUSE (150x168), level 11-14. The Venture Co. found a river going past over their heads and it wasn't nailed down. There are nine pumps, and they're sucking the Southfury down
out of the roof and putting it into bottles. The place is a spanner: a ring at one end, a long handle, and a pair of jaws.
    The Gatehouse ........ the ring, south      1 Shift-Boss Nettie Clamp
    Pump Row ............. the handle           2 Number Four
    The Sump ............. off it, west         3 The Blockage
    The Bottling Hall .... off it, east         4 Fizwick Drams, Who Tastes It
    The Main ............. the jaws, north      5 Chief Engineer Grix Fullbore       (heroic only: What's in the Tank)
THE LONG DROP (120x132), level 10-12. It's the deepest hole in the river, and everything that anybody ever dropped in the Southfury rolled down into it in the end. It's a
fish hook: a shank, a bend, and a barb with something old asleep on it.

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_underbed_deeps
HARD CONTRACTS (world/portal_manager.py): DOOR and START.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each, grid, ring

PUMPS, DROP = "The Pumphouse", "The Long Drop"
FLOORS = (PUMPS, DROP)
REGION = {f: "The Underbed" for f in FLOORS}
SIZE = {PUMPS: (150, 168), DROP: (120, 132)}
DOOR = {PUMPS: (75, 167), DROP: (30, 3)}
START = {PUMPS: (75, 159), DROP: (30, 11)}
OUTSIDE = {PUMPS: (30, 16), DROP: (152, 136)}
#: the way out past the Chief Engineer, back to the oxbow
FAST = (75, 2)
DESC = {
    PUMPS: "There's a bang, and then another one, and the floor jumps. There are pipes going up into the roof, and they're drinking. A sign says, 'Genuine Southfury River. Still Wet.'",
    DROP: "It goes down, and it goes round. There's an oar, and a boot, and somebody's wedding ring, and they've all rolled the same way.",
}
MG, AZ, DW, PL, SK, WT = "moonglade/ground/mg_", "azshara/ground/az_", "deadwind/ground/dw_", "plaguelands/ground/pl_", "sky/ground/", "worldtree/ground/wt_"
_bare = dict(edge=[], bits=[])
_WORKS = [("rf_supply_crates", 3), ("uc_pipe_cluster", 4), ("rf_ore_cart", 3), ("ip_barrel_stack", 3)]
PLANS = {}
PLANS[PUMPS] = dict(
    seed=1801,
    rooms={
        "The Gatehouse": room(lobes((75, 138, 30, 20)), "plank", edge=_WORKS),
        "Pump Row": room(rect(62, 52, 88, 122, 5), "grate", edge=[("uc_pipe_cluster", 4), ("sg_wellhead", 5), ("uc_pipe_cluster", 4)]),
        "The Sump": room(lobes((30, 92, 20, 17), (22, 80, 13, 11)), "sludge", edge=[("fe_driftwood", 3), ("stv_fish_bones", 2), ("bbc_rubble", 3)]),
        "The Bottling Hall": room(rect(100, 70, 140, 106, 6), "plank", edge=[("ip_keg_rack", 3), ("ip_crates", 3), ("ip_barrel_stack", 3)]),
        "The Main": room(lobes((75, 28, 44, 16), (42, 22, 14, 13), (108, 22, 14, 13)), "grate", edge=[("uc_pipe_cluster", 5), ("sg_wellhead", 6), ("ab_crane", 6)]),
        "_belt": room(rect(104, 84, 136, 91), "belt", **_bare), "_wet": room(lobes((75, 26, 20, 9)), "wet", **_bare), "_lane": room(rect(72, 54, 78, 150), "belt", **_bare),
        "_c1": room(lobes((10, 112, 6, 6)), "sludge", **_bare), "_c2": room(rect(118, 122, 132, 134, 3), "plank", **_bare),
    },
    links=[([(75, 126), (75, 112)], 13, "grate"), ([(66, 94), (46, 92)], 10, "grate"), ([(84, 88), (106, 88)], 10, "plank"), ([(75, 58), (75, 36)], 13, "grate"),
           ([(30, 76), (30, 50), (40, 30)], 8, "sludge"), ([(120, 74), (120, 50), (110, 30)], 8, "plank"), ([(20, 98), (11, 110)], 5, "sludge"), ([(124, 102), (125, 124)], 5, "plank"), ([(75, 20), (75, 2)], 6, "grate")],
    pools=[(75, 137, 9, 6, 0), (24, 90, 7, 5, 0), (40, 98, 4, 3, 0)], water=(MG + "shallows_stone", .9, AZ + "lake_water", .8), solid_pools=0.8, more_doors=[FAST],
    floors={"plank": ("caelora/ground/cs_inn_planks", .72), "grate": (SK + "ab_iron_plates", .85), "sludge": (DW + "rust_sludge", .7), "belt": (SK + "ab_hazard_bronze", .8), "wet": (AZ + "wet_marble", .6)},
    walls={"wall": (AZ + "dig_earth", .5)},
    glows=[("pool", (120, 210, 230), 3.0, .28), ("wet", (130, 200, 230), 2.4, .2), ("belt", (255, 200, 90), 1.2, .05)],
    bosses=[(75, 126, "Shift-Boss Nettie Clamp"), (75, 78, "Number Four"), (24, 78, "The Blockage"), (122, 88, "Fizwick Drams, Who Tastes It"), (75, 28, "Chief Engineer Grix Fullbore")],
    heroic_bosses=[(110, 22, "What's in the Tank")], final="Chief Engineer Grix Fullbore",
    dressing=[*grid(("sg_wellhead",), 6, (66, 84), (58, 66, 100, 112)), *each(4, ("goods_table", 58, 132), ("goods_table", 92, 132), ("ip_shop_counter", 75, 150), ("gs_lantern_post", 62, 146), ("gs_lantern_post", 88, 146)),
              *each(4, ("ab_conveyor", 110, 80), ("ab_conveyor", 122, 80), ("ab_conveyor", 134, 80), ("uc_copper_still", 108, 98), ("uc_copper_still", 134, 98), ("ip_goods_shelf", 120, 102)),
              *each(6, ("uc_plague_vat", 100, 16), ("uc_plague_vat", 50, 16), ("ab_crane", 60, 36), ("ab_crane", 92, 36)), *ring("gs_lantern_post", 5, 75, 28, 30, 11, (20, 160, 200, 340)), *each(4, ("dw_wagon_wreck", 34, 104), ("az_wreck_prow", 18, 74))],
    bits=[("bbc_rubble", 1)], chests=[(10, 112), (126, 130), (40, 16), (136, 74)],
)
PLANS[DROP] = dict(
    seed=1802,
    rooms={
        "The Eye": room(lobes((30, 20, 18, 14)), "gravel", edge=[("fe_driftwood", 3), ("fe_river_boulders", 4), ("stv_fish_bones", 2)]),
        "The Shank": room(lobes((30, 52, 13, 26), (28, 72, 14, 16)), "silt", edge=[("fe_driftwood", 3), ("stv_rowboat", 4), ("fe_moss_boulder", 3)]),
        "The Bend": room(lobes((44, 102, 26, 18), (66, 108, 22, 16)), "silt", edge=[("stv_anchor", 3), ("fe_driftwood", 3), ("grotto_barrel_stack", 3), ("stv_shells", 2)]),
        "The Barb": room(lobes((94, 72, 18, 20), (90, 92, 14, 14)), "gravel", edge=[("fe_river_boulders", 4), ("den_glow_mushrooms", 3), ("stv_fish_bones", 2)]),
        "_lost": room(lobes((52, 104, 13, 9)), "lost", **_bare), "_c1": room(lobes((62, 50, 7, 6)), "gravel", **_bare), "_c2": room(lobes((8, 104, 5, 5)), "silt", **_bare),
    },
    links=[([(30, 28), (30, 44)], 11, "gravel"), ([(30, 78), (38, 94)], 13, "silt"), ([(76, 104), (88, 94)], 12, "silt"), ([(40, 58), (60, 51)], 5, "gravel"), ([(24, 102), (9, 104)], 5, "silt")],
    pools=[(56, 114, 6, 4, 0), (98, 66, 8, 6, 0)], water=(MG + "shallows_stone", .8, AZ + "lake_water", .7), solid_pools=0.75,
    floors={"gravel": (MG + "river_stones", .8), "silt": ("feralas/ground/fe_river_mud", .8), "lost": (MG + "pebbles", .95)}, walls={"wall": (AZ + "dig_earth", .45)},
    glows=[("pool", (110, 190, 220), 3.0, .26), ("lost", (255, 220, 130), 2.0, .14)],
    bosses=[(94, 82, "Grandfather Whisker")], final="Grandfather Whisker", fixed_spawns=False,
    dressing=[*each(4, ("grotto_ship_wheel", 46, 100), ("ip_trunk", 58, 100), ("ip_rocking_chair", 50, 108), ("ip_chest_small", 62, 106), ("wt_rowboat", 36, 110), ("ip_lute_stand", 42, 106)), *each(5, ("grotto_ship_bow", 72, 98), ("dw_black_well", 22, 16)),
              *each(3, ("ip_globe", 40, 98), ("ip_music_box", 54, 98), ("ip_boar_head", 66, 100), ("ip_armour_stand", 34, 104))],
    bits=[("stv_shells", 1), ("fe_river_boulders", 1)], chests=[(62, 50), (8, 104), (104, 86)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
BD, PH, SG, BG, TK = "Bedminer", "Pump Hand", "Works Guard", "Bottler's Bot", "Tank Drip"
TRASH = {PUMPS: [(75, 152, 11, (BD, BD, SG)), (54, 140, 11, (BD, PH, BD)), (98, 138, 11, (SG, PH, BD)), (75, 112, 12, (PH, PH, SG, PH)), (75, 96, 12, (SG, PH, BD)), (52, 92, 12, (TK, TK, PH)), (30, 100, 12, (TK, TK, TK)), (30, 60, 13, (TK, BD, TK, PH)),
                 (98, 88, 12, (BG, PH, BG)), (112, 98, 13, (BG, BG, SG)), (120, 58, 13, (SG, BG, SG, PH)), (75, 62, 13, (SG, PH, SG)), (48, 24, 14, (TK, PH, TK, SG)), (96, 32, 14, (SG, BG, PH, SG))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 6, "size": 0.3, "fall": 5, "wind": 1, "sway": 6, "spin": 0}
for _f, _p in PLANS.items():
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="underbed_" + ("pumps" if _f == PUMPS else "drop"), baked=f"assets/tiles/underbed/baked_{'pumps' if _f == PUMPS else 'drop'}",
              packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .22}, particles=_DUST))
KIT = CaveKit("underbed_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
