"""
Hand-built The Royal Hive (140x160): the silithid hive under the Black Strand. FIVE BOSSES, 54-56. Rebuilt 22 Dec 2026 (Kyle: "make them more
unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same chambers, bosses, fights, loot and
quests; the bores were three tiles wide and they're eight.

Kyle, 13 Nov 2026: "Lets make a lvl 54-56 dungeon with the final boss dropping shoulders under the abyssal sands. Silithid dungeon", "'The royal
hive'".

WHERE IT IS. Hive Queen Zil'kesh in the Black Strand's Royal Cell was a daughter. The floor at the back of her cell goes down, and the hive she
was raised in is underneath. You go in through the narrow end of the Royal Cell and descend south.

What you remember: the Hive-Mother's kept every shell she's ever grown out of. They're lined up along the back wall of the Royal Chamber from the
littlest to the last, and the last one's bigger than her throne.

    door -> The Breach -> 1 Drone Galleries -> 3 Resin Halls -> 4 Deep Burrows -> 5 Royal Chamber
                                       \\-> 2 Brood Chambers (optional, west)

EVERY BOSS ASKS ONE THING (kits in tools/build_isle_dungeon_kits.py): the Warden's carapace, the Nurse's larvae, the Resin-Mother's resin, the
Tunnel-King's burrowing, and at the end the queen AND her Consort in one fight (Kyle, 14 Nov: "another 2 for 1 boss fight. Drops 3 pieces of
loot").

HARD CONTRACTS (world/portal_manager.py): (70, 6) <-> The Black Strand (138, 115), the floor of the Royal Cell. Sherif Gamal stands at (70, 36)
(data/npcs/recruits.json). THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, room

NAME, PARENT = "The Royal Hive", "The Black Strand"
BAKED = "assets/tiles/royal_hive/baked"
BM = "broodspiral/materials/"
#: One encounter, two bosses (world/cave_spawns folds the members into the lead's SpawnPoint).
FINAL_PACK = {"Hive-Mother Ahn'thera": [(77, 142, "Royal Consort Zhir'ak")]}

_HIVE = [("sf_chitin_spire", 5), ("den_chitin_husk", 3), ("resin_pillar", 5), ("sf_carapace_heap", 3)]
_BROOD = [("egg_sac_cluster", 4), ("sf_egg_cluster", 3), ("egg_cluster_b", 3), ("si_hive_chimney", 5)]
_RESIN = [("resin_pillar", 6), ("sf_resin_growth", 4), ("si_hive_crystal", 4)]
_DIRT = [("sf_hive_mound", 4), ("den_chitin_husk", 3), ("si_hive_chimney", 5), ("den_rock_rubble", 2)]
#: every shell she's grown out of
_shells = [("den_chitin_husk", x, y, h, "core") for x, y, h in ((40, 146, 1), (43, 148, 2), (47, 150, 3), (53, 152, 4), (59, 153, 5), (66, 154, 6))]
PLAN = dict(
    region=PARENT, slug="royal_hive", baked=BAKED, seed=563, size=(140, 160), door=(70, 6), start=(70, 10),
    desc="The hive the Black Strand's queen was raised in: resin chambers bored through the rock under the Abyssal Sands, going down.",
    rooms={"The Breach": room(lobes((70, 18, 14, 10)), "hive", edge=_HIVE), "The Drone Galleries": room(lobes((70, 46, 25, 14), (46, 40, 11, 9), (94, 52, 11, 9)), "hive", edge=_HIVE),
           "The Brood Chambers": room(lobes((26, 76, 18, 14), (16, 64, 9, 8), (40, 86, 8, 7)), "brood", edge=_BROOD), "The Resin Halls": room(lobes((102, 82, 22, 15), (120, 74, 9, 9), (84, 93, 9, 8)), "resin", "wall_r", edge=_RESIN),
           "The Deep Burrows": room(lobes((50, 111, 24, 13), (30, 104, 9, 8), (70, 117, 9, 8)), "dirt", edge=_DIRT), "The Royal Chamber": room(lobes((72, 143, 33, 14), (42, 139, 11, 9), (102, 139, 11, 9)), "royal", "wall_q", edge=[("resin_pillar", 6), ("si_hive_crystal_large", 5)]),
           "_c1": room(lobes((14, 40, 7, 6)), "hive", edge=[]), "_c2": room(lobes((127, 50, 7, 6)), "hive", edge=[]), "_c3": room(lobes((124, 110, 7, 6)), "resin", "wall_r", edge=[]), "_c4": room(lobes((16, 130, 7, 6)), "dirt", edge=[])},
    links=[([(70, 20), (70, 46)], 9, "hive"), ([(46, 42), (34, 58), (28, 72)], 8, "brood"), ([(94, 54), (100, 76)], 9, "resin"), ([(84, 95), (62, 106)], 9, "dirt"), ([(70, 118), (72, 138)], 10, "royal"),
           ([(46, 40), (14, 40)], 5, "hive"), ([(94, 52), (127, 50)], 5, "hive"), ([(120, 78), (124, 94), (124, 110)], 5, "resin"), ([(30, 106), (22, 120), (16, 130)], 5, "dirt")],
    pools=[(116, 88, 5, 3.4, 0), (88, 78, 4.5, 3, 0)], water=(BM + "resin_floor", .9, "stonetalon/materials/st_sap_pool", 1.0), glows=[("pool", (230, 150, 40), 2.6, .40)],
    floors={"hive": (BM + "hive_floor", .84), "brood": (BM + "larval_floor", .86), "resin": (BM + "resin_floor", .92), "dirt": ("stonetalon/materials/st_beetle_galleries", .74), "royal": (BM + "resin_floor", .70)},
    walls={"wall": (BM + "chitin_wall", .84), "wall_r": (BM + "resin_wall", .84), "wall_q": (BM + "queens_chamber_wall", .86)}, cfg=dict(ao=0.46, lip_col=(0.95, 0.70, 0.40), deep_dark=0.38),
    bosses=[(70, 48, "Hive-Warden Kasz'ar"), (26, 78, "The Brood Nurse"), (102, 82, "Resin-Mother Vex'ith"), (50, 112, "Tunnel-King Ruzzak"), (72, 144, "Hive-Mother Ahn'thera")],
    final="Hive-Mother Ahn'thera", chests=[(14, 40), (127, 50), (124, 110), (16, 130)], bits=[("den_eggshell_pile", 1), ("den_leg_bones", 1)],
    packs=[
        (54, [(70, 14, "Royal Hive Drone"), (67, 22, "Royal Hive Drone"), (74, 22, "Hive Tunneler")]),
        (54, [(70, 32, "Royal Hive Drone"), (66, 38, "Resin Weaver")]),
        (54, [(54, 40, "Royal Hive Guard"), (58, 50, "Royal Hive Drone"), (50, 46, "Resin Weaver")]),
        (55, [(86, 52, "Royal Hive Guard"), (84, 44, "Venomwing Wasp"), (90, 46, "Venomwing Wasp")]),
        (54, [(38, 58, "Brood Larva"), (34, 64, "Brood Larva"), (40, 66, "Royal Hive Drone")]),
        (54, [(20, 70, "Brood Larva"), (34, 86, "Resin Weaver"), (22, 86, "Brood Larva")]),
        (55, [(94, 66, "Hive Tunneler"), (98, 72, "Royal Hive Guard")]),
        (55, [(112, 76, "Resin Weaver"), (116, 80, "Venomwing Wasp"), (108, 90, "Royal Hive Drone")]),
        (55, [(86, 92, "Royal Hive Guard"), (80, 96, "Resin Weaver")]),
        (55, [(68, 104, "Hive Tunneler"), (62, 108, "Hive Tunneler"), (56, 104, "Venomwing Wasp")]),
        (56, [(36, 106, "Royal Hive Guard"), (40, 118, "Hive Tunneler"), (64, 118, "Resin Weaver")]),
        (56, [(72, 126, "Royal Hive Guard"), (70, 132, "Royal Hive Guard")]),
        (56, [(50, 138, "Venomwing Wasp"), (54, 144, "Royal Hive Guard"), (94, 138, "Venomwing Wasp"), (90, 144, "Royal Hive Guard")]),
    ],
    dressing=_shells + [
        ("queens_throne", 76, 154, 7, "core"), ("sf_egg_cluster", 88, 151, 4, "core"), ("sf_egg_cluster", 95, 148, 4, "core"), ("sf_egg_cluster", 102, 145, 3, "core"),
        # the nursery's in rows: somebody's looking after it
        *[("egg_sac_cluster", x, y, 3, "core") for x in (16, 23, 30, 37) for y in (70, 86)], ("egg_cocoon_hanging", 14, 62, 4, "core"), ("egg_cocoon_hanging", 19, 61, 4, "core"),
        # the galleries' columns
        *[("resin_pillar", x, y, 6, "core") for x, y in ((58, 42), (82, 42), (58, 52), (82, 52))], *[("resin_pillar", x, y, 7, "core") for x, y in ((94, 90), (112, 78), (96, 74))],
        ("sf_tunnel_mouth", 38, 104, 5, "core"), ("sf_tunnel_mouth", 60, 102, 5, "core"), ("sf_tunnel_mouth", 50, 121, 5, "core"),
    ])

KIT = CaveKit("royal_hive", {NAME: PLAN})
W, H = PLAN["size"]
PORTAL = PLAN["door"]
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES[NAME], KIT.CHESTS[NAME], KIT.ROOM_NAMES[NAME]
TRASH = []


def build_royal_hive():
    zone, b = KIT.build(NAME)
    zone.boss_pack = {k: list(v) for k, v in FINAL_PACK.items()}
    return zone, b


def _trash():
    """The packs as (x, y, creature, level), for tools/build_isle_dungeon_kits.py."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in PLAN["packs"]]


def _snap(zone, spots):
    return [t for lvl in {s[3] for s in spots} for t in KIT._stand(zone, NAME, lvl, [s[:3] for s in spots if s[3] == lvl])]


def generate_royal_hive():
    zone = KIT.generate(NAME)
    zone.boss_pack = {k: list(v) for k, v in FINAL_PACK.items()}
    TRASH[:] = list(zone.trash_spawns)
    return zone


if __name__ == "__main__":
    z = generate_royal_hive()
    print(z.name, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns))
