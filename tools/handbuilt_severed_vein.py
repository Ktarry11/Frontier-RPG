"""
Hand-built The Severed Vein, the Shattered Reaches' cave, 8-9 (tools/handbuilt_caelora_reaches_caves.py hands its names on). Rebuilt 22 Dec 2026 (Kyle: "make them more
unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same names, bosses and quests.

THE CRACK AND THE BORES. The anchor's crystal root runs down through the rock in a wide crack, and the Gnawers have bored round tunnels
straight across it. What you remember: they sort it. Everything they've chewed out of the anchor's been carried off and put away, and
every nest is one colour.

HARD CONTRACTS (world/portal_manager.py): the door and the start in the plan. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, room

NAME = "The Severed Vein"
CS, UD = "caelora/ground/", "underdark/materials/"
#: the nests: (where, its name, its floor, its crystal)
NESTS = [((18, 98), "The Blue Nest", "blue", "cs_crystal_burst"), ((110, 90), "The Gold Nest", "gold", "sk_crystal_gold"),
         ((18, 54), "The Violet Nest", "violet", "ud_crystal_violet"), ((110, 46), "The Green Nest", "sea", "ud_crystal_cyan")]
_hoard = []
for (_x, _y), _n, _f, _c in NESTS:
    _hoard += [(_c, _x + dx, _y + dy, h, "core") for dx, dy, h in ((-8, -4, 3), (-1, -7, 4), (7, -5, 3), (-9, 3, 3), (8, 5, 3))]
    _hoard += [("cs_mite_eggs", _x - 2, _y + 7, 2, "core")]
PLAN = dict(
    region="The Shattered Reaches", slug="severed_vein", baked="assets/tiles/caelora/baked_severed_vein", seed=953, size=(130, 134), door=(64, 133), start=(64, 129),
    desc="The crack where the anchor's crystal root runs down through the rock, and the round bores that something has chewed straight across it. "
         "It's bright in the side tunnels, and each one's a different colour.",
    rooms={
        "The Crack": room(lobes((64, 118, 14, 10)), "rock"),
        **{n: room(lobes((*p, 16, 13)), f, "wall_geode", []) for p, n, f, _c in NESTS},
        "The Gnawed Root": room(lobes((64, 20, 28, 15)), "crystal", "wall_geode", []),
    },
    links=[([(64, 112), (50, 98), (74, 78), (54, 58), (72, 40), (64, 28)], 10, "rock"), ([(24, 98), (104, 90)], 8, "bore"), ([(24, 54), (104, 46)], 8, "bore"),
           ([(16, 88), (16, 64)], 7, "bore"), ([(112, 80), (112, 56)], 7, "bore"), ([(20, 44), (30, 28), (42, 22)], 7, "bore"), ([(108, 36), (98, 26), (86, 22)], 7, "bore")],
    floors={"rock": (CS + "cs_fissured_rock", .80), "bore": (CS + "cs_bored_rock", .80), "crystal": (CS + "cs_chewed_crystal", .76), "blue": (CS + "cs_sapphire_dust", .80),
            "gold": (CS + "cs_gold_sand", .78), "violet": (CS + "cs_amethyst_dust", .80), "sea": (CS + "cs_aquamarine_bed", .74)},
    walls={"wall": (CS + "cs_lichen_stone", .50), "wall_geode": (UD + "ud_geode_wall", .72)},
    bosses=[(64, 21, "The Root-Gnawer")], final="The Root-Gnawer", chests=[(14, 104), (114, 96), (14, 58), (114, 42)],
    edge=[("cs_split_outcrop", 3), ("sk_crystal_dim", 3), ("cs_heaved_slab", 3)], bits=[("den_rock_rubble", 1), ("ff_dim_shards", 1)],
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.3}, light={"layer": "light_crystal_cave", "strength": 0.26, "breathe": 0.3},
                 particles={"sprites": ["p_shard_crystal", "p_dust_mote"], "count": 6, "size": 0.4, "fall": 6, "wind": 0, "sway": 8, "spin": 30}),
    dressing=_hoard + [
        ("cs_crystal_grey_core", 64, 14, 8, "core"), ("cs_crystal_dark", 50, 18, 5, "core"), ("cs_crystal_dark", 78, 18, 5, "core"), ("cs_gnawed_crystal_boulder", 46, 26, 4, "core"),
        ("cs_gnawed_crystal_boulder", 82, 26, 4, "core"), ("cs_chain_pile", 56, 29, 3, "core"), ("cs_chain_anchor", 72, 116, 4, "core"), ("cs_crystal_burst", 56, 114, 3, "core"),
        ("sk_crystal_dim", 50, 94, 3, "core"), ("sk_crystal_blue", 74, 74, 3, "core"), ("sk_crystal_dim", 54, 62, 3, "core"), ("cs_gnawer_burrow", 72, 36, 3, "core"),
    ])
KIT = CaveKit("severed_vein", {NAME: PLAN})
VEIN_SIZE, VEIN_PORTAL, VEIN_BAKED = PLAN["size"], PLAN["door"], PLAN["baked"]
VEIN_BOSSES, VEIN_CHESTS, VEIN_ROOMS = KIT.BOSSES[NAME], KIT.CHESTS[NAME], KIT.ROOM_NAMES[NAME]


def build_vein_full():
    return KIT.build(NAME)


def generate_vein():
    return KIT.generate(NAME)
