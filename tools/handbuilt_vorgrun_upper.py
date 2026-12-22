"""
Hand-built VORGRUN HALL: THE UPPER HALL, levels 35-37: the Stonefallen's dungeon, first wing (project doc
claude/caelora_24_48_brief.md). One map, four bosses.

Kyle, 15 Dec 2026: Vorgrun Hall in "Two wings", like Stratholme's living and dead: the upper hall (the giants' halls and
tombs) and the frozen deep below it (the bound titan). This is the upper hall: the Kharad's great hall, built at a
giant's scale, where the chain-singers were honoured and the kings sat. The titan's breath came up through the floor
and stood their dead back up in their own hall.

A BASILICA, the only cross-shaped plan on the route:
    The Gatehall .......... the south: the doors in from the Stonefallen, the guard's floor
        1 Hallwarden Bjarnok        where the gatehall meets the long hall: the hall's warden, frozen at his post
    The Long Hall ......... the nave: running north between two rows of pillars, frost on every one
    The Tomb Galleries .... the west arm: the singers' niches in rows, the dead in them
        2 The Tomb-Choir            three singers bound into one, still singing, and singing it wrong
    The Chain Forge ....... the east arm: where the chains were made and mended, the anvils cold
        3 Keeper Saldrun            the last chain-smith, with a hammer and a length of frozen chain
    The Throne Hall ....... the north: the kings' hall, the throne on its dais
        4 Queen Asvra the Frostcrowned   the last queen of Vorgrun, risen from her throne in a crown of ice
    then the fast exit, one way, out of the throne hall's east door and back out to Vorgrun

The arms loop: the tomb galleries and the chain forge each reach the throne hall by their own stair, as well as the
long hall itself, so a party can take the middle bosses in either order.

Rebuilt 22 Dec 2026 (Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"):
the same plan, wider, on tools/cave_kit.py. What you remember: there's a giant kneeling at every pillar the whole length of the hall, both sides,
and one of them's got up.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (75,139) <-> the Stonefallen (40,26)
  FAST_EXIT (148,26) -> the Stonefallen, past Queen Asvra
"""
from tools.cave_kit import CaveKit, lobes, rect, room

NAME, REGION = "Vorgrun Hall: The Upper Hall", "The Stonefallen"
BAKED = "assets/tiles/sky/baked_vorgrun_upper"
FAST_EXIT = (148, 26)
SK, CL = "sky/ground/", "cold_lands/ground/"
_ICE = [("ashx_ice_stalagmites", 4), ("kh_urn", 3), ("ashx_icicle_pillar", 5), ("ud_ice_stalagmites", 4)]
#: kneeling, all the way up both sides. One of them isn't.
_kneeling = [("kh_kneeling_statue", x, y, 6, "core") for y in (56, 66, 76, 86, 96) for x in (64, 86) if (x, y) != (86, 66)] + [("kh_ancestor_statue", 80, 69, 7, "core"), ("kh_quarry_blocks", 88, 66, 3, "core")]
_niches = [("ashx_frost_sarcophagus", x, y, 3, "core") for x in (13, 23, 33, 43) for y in (75, 101)] + [("ashx_burial_niche_wall", x, 69, 5, "core") for x in (12, 38)]
PLAN = dict(
    region=REGION, slug="vorgrun_upper", baked=BAKED, seed=771, size=(150, 140), door=(75, 139), start=(75, 132), more_doors=[FAST_EXIT],
    desc="The Kharad's great hall at a giant's scale: a gatehall, a long pillared hall, the chain-singers' tombs on one arm and the chain forge on the other, and "
         "the kings' throne hall at the top, all of it frozen and its dead standing up.",
    rooms={"The Gatehall": room(rect(48, 113, 102, 135, 3), "floor", edge=_ICE), "The Long Hall": room(rect(58, 46, 92, 114, 0), "floor", edge=[]), "The Tomb Galleries": room(rect(5, 64, 50, 107, 2), "tombs", edge=[]),
           "The Chain Forge": room(lobes((122, 88, 20, 17), (138, 70, 10, 9)), "forge", "forge_w", edge=[("kh_urn", 3), ("kh_quarry_blocks", 4), ("ab_chain_coil", 3)]),
           "The Throne Hall": room(rect(38, 7, 112, 41, 4), "throne", "throne_w", edge=[])},
    links=[([(75, 120), (75, 100)], 18, "floor"), ([(75, 60), (75, 34)], 16, "floor"), ([(46, 88), (64, 88)], 11, "tombs"), ([(86, 88), (108, 88)], 11, "forge"), ([(22, 70), (22, 48), (46, 28)], 9, "floor"), ([(134, 70), (130, 48), (104, 28)], 9, "floor"), ([(106, 26), (148, 26)], 8, "floor")],
    floors={"floor": (CL + "cl_stone_frost", .62), "tombs": (SK + "kh_temple_floor_clean", .68), "forge": (SK + "kh_gravity_cracks", .62), "throne": (SK + "kh_gold_marble", .70)},
    walls={"wall": (SK + "sk_ancient_wall", .42), "forge_w": (SK + "kh_bronze_wall", .48), "throne_w": (SK + "sk_ancient_wall", .46)}, cfg=dict(ao=0.44, lip_col=(0.86, 0.93, 1.0), deep_dark=0.38),
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.42}, light={"layer": "light_winter_sun", "strength": 0.16, "breathe": 0.10},
                 particles={"sprites": ["p_snow_soft"], "count": 4, "size": 0.32, "fall": 4, "wind": 1, "sway": 4, "spin": 10}),
    bosses=[(75, 111, "Hallwarden Bjarnok"), (28, 88, "The Tomb-Choir"), (122, 90, "Keeper Saldrun"), (75, 19, "Queen Asvra the Frostcrowned")], heroic_bosses=[(75, 74, "The Coldhearth")], final="Queen Asvra the Frostcrowned",
    chests=[(9, 86), (138, 66), (44, 12)], bits=[("den_rock_rubble", 1)],
    packs=[
        (35, [(66, 124, "Vorgrun Honour Guard"), (70, 126, "Vorgrun Honour Guard"), (68, 120, "Hall Shardling"), (64, 128, "Hall Shardling")]),
        (35, [(84, 124, "Vorgrun Honour Guard"), (80, 126, "Hall Sentinel"), (82, 120, "Hall Shardling"), (86, 128, "Hall Shardling")]),
        (35, [(72, 100, "Vorgrun Honour Guard"), (78, 100, "Vorgrun Honour Guard"), (75, 96, "Tomb-Chanter"), (73, 104, "Hall Shardling")]),
        (36, [(72, 80, "Hall Sentinel"), (78, 80, "Vorgrun Honour Guard"), (75, 76, "Tomb-Chanter"), (74, 84, "Hall Shardling"), (77, 84, "Hall Shardling")]),
        (36, [(72, 60, "Vorgrun Honour Guard"), (78, 60, "Hall Sentinel"), (75, 56, "Tomb-Chanter"), (75, 64, "Vorgrun Honour Guard")]),
        (36, [(20, 80, "Tomb-Chanter"), (24, 78, "Tomb-Chanter"), (18, 84, "Vorgrun Honour Guard"), (22, 86, "Hall Shardling")]),
        (36, [(40, 96, "Tomb-Chanter"), (44, 94, "Vorgrun Honour Guard"), (38, 92, "Tomb-Chanter"), (42, 100, "Hall Shardling"), (46, 98, "Hall Shardling")]),
        (36, [(22, 60, "Vorgrun Honour Guard"), (26, 56, "Tomb-Chanter"), (20, 56, "Hall Shardling"), (24, 64, "Hall Shardling")]),
        (36, [(110, 82, "Hall Sentinel"), (114, 80, "Hall Sentinel"), (108, 86, "Hall Shardling"), (112, 88, "Hall Shardling")]),
        (36, [(128, 98, "Hall Sentinel"), (132, 92, "Vorgrun Honour Guard"), (124, 100, "Hall Shardling"), (130, 102, "Hall Shardling"), (126, 94, "Vorgrun Honour Guard")]),
        (36, [(126, 60, "Hall Sentinel"), (124, 54, "Vorgrun Honour Guard"), (128, 56, "Hall Shardling"), (126, 64, "Hall Shardling")]),
        (37, [(56, 30, "Vorgrun Honour Guard"), (60, 28, "Vorgrun Honour Guard"), (58, 34, "Tomb-Chanter"), (54, 26, "Hall Sentinel")]),
        (37, [(94, 30, "Vorgrun Honour Guard"), (90, 28, "Hall Sentinel"), (92, 34, "Tomb-Chanter"), (96, 26, "Vorgrun Honour Guard"), (88, 32, "Hall Shardling")]),
        (37, [(66, 24, "Vorgrun Honour Guard"), (84, 24, "Vorgrun Honour Guard"), (70, 30, "Tomb-Chanter"), (80, 30, "Tomb-Chanter")]),
    ],
    dressing=_kneeling + _niches + [
        ("kh_standard", 54, 118, 6, "core"), ("kh_standard", 96, 118, 6, "core"), ("kh_brazier", 64, 131, 4, "core"), ("kh_brazier", 87, 131, 4, "core"), ("kh_bench", 56, 126, 3, "core"), ("kh_bench", 94, 126, 3, "core"), ("ashx_frozen_warrior", 62, 122, 3, "core"),
        ("kh_lantern", 60, 50, 5, "core"), ("kh_lantern", 90, 50, 5, "core"), ("kh_lantern", 60, 109, 5, "core"), ("kh_lantern", 90, 109, 5, "core"),
        # three stands in the galleries and nobody at them
        ("kh_ancestor_shrine", 27, 71, 8, "core"), ("ab_lectern", 22, 94, 3, "core"), ("ab_lectern", 28, 95, 3, "core"), ("ab_lectern", 34, 94, 3, "core"), ("kh_lantern", 8, 104, 5, "core"), ("kh_lantern", 47, 104, 5, "core"),
        ("ff_cold_forge", 124, 81, 8, "core"), ("kh_forge", 134, 92, 8, "core"), ("kh_chain_anchor", 110, 82, 6, "core"), ("kh_chain_anchor", 112, 99, 6, "core"), ("kh_crane", 126, 101, 7, "core"),
        # the kings' hall: a table laid for giants, and her
        ("kh_throne", 75, 15, 9, "core"), ("kh_obelisk", 60, 14, 7, "core"), ("kh_obelisk", 90, 14, 7, "core"), ("kh_table", 54, 24, 5, "core"), ("kh_table", 54, 33, 5, "core"), ("kh_table", 96, 24, 5, "core"), ("kh_table", 96, 33, 5, "core"),
        ("kh_standard", 44, 14, 6, "core"), ("kh_standard", 106, 14, 6, "core"), ("kh_standard", 66, 38, 6, "core"), ("kh_standard", 85, 38, 6, "core"), ("ashx_icicle_pillar", 43, 37, 6, "core"), ("ashx_icicle_pillar", 107, 37, 6, "core"),
        ("ashx_spirit_brazier", 67, 24, 4, "core"), ("ashx_spirit_brazier", 84, 24, 4, "core"),
    ])

KIT = CaveKit("vorgrun_upper", {NAME: PLAN})
DOOR, SKIPPED = PLAN["door"], KIT.E.SKIPPED
BOSSES = {}


def build():
    zone, b = KIT.build(NAME)
    BOSSES.clear()
    BOSSES.update({n: (x, y) for (x, y, n) in zone.boss_positions + zone.heroic_boss_positions})
    return zone, b


def generate():
    build()
    return KIT.generate(NAME)


def trash():
    """The packs as (x, y, creature, level), for the content builders."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in PLAN["packs"]]


def trash_names():
    return {m for p in trash() for (_x, _y, m, _l) in p}


if __name__ == "__main__":
    z = generate()
    print(z.name, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", SKIPPED)
