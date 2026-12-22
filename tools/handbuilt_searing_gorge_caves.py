"""
Hand-built Searing Gorge caves (claude/badlands_gorge_steppes_brief.md). Caves, not dungeons: three bosses pinned by the map, trash
rolled from the cave's own table (zone.fixed_spawns = False), no set packs. Kyle, 8 Dec 2026: "Dont make them bare bones", "still want
quality". Rebuilt 22 Dec 2026
(Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same
names, bosses, loot and quests.

  THE SLAVE TUNNELS  under the slag pits on the Gorge Rim (172,18), 46-48. THE CHAIN. Four great galleries, each dug round the pillars of
                     ore they left standing, with cart roads between them. What you remember: the hide on the wall of the slave pen.
                     They've been digging behind it, and it comes up in the overseer's office.
  THE SEAM BELOW     under the cinder rise in the Cauldron (184,120), 50-52. THE CROSSING. A lake of the Seam's own fire with an island in
                     the middle, four causeways out to it, and a road all the way round. What you remember: you fight Obsidion on the
                     island, and the causeway you walk in on is the one they carry its dinner over.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, rect, room

TUNNELS, BELOW = "The Slave Tunnels", "The Seam Below"
CAVES = (TUNNELS, BELOW)
SLUG = {TUNNELS: "slave_tunnels", BELOW: "seam_below"}
BAKED = {n: f"assets/tiles/searing_gorge/baked_{SLUG[n]}" for n in CAVES}
PARENT = {TUNNELS: "The Gorge Rim", BELOW: "The Cauldron"}
CS, ST = "caves/seamless/", "stonetalon/materials/st_"


def _plan(name, seed, **kw):
    return dict(region=PARENT[name], slug=SLUG[name], baked=BAKED[name], seed=seed, **kw)


_WORKS = [("rf_ore_cart", 3), ("rf_shackle_frame", 4), ("di_slag_heap", 3), ("rf_tool_rack", 3), ("di_crane_hook", 5), ("rf_supply_crates", 3), ("di_ore_cart", 3)]
#: every pillar's been left with a brazier on it so they can see to dig
P_TUNNELS = _plan(
    TUNNELS, 1061, size=(148, 136), door=(20, 135), start=(20, 131),
    desc="The Dark Irons' slave workings under the slag pits: four big galleries dug round the pillars of ore they've left standing, joined up "
         "like the links of a chain. The chains on the walls are real ones. It's louder than you'd think, and nobody's singing.",
    rooms={
        "The Mine Ramp": room(rect(8, 110, 34, 126, 2), "ore"),
        "The First Link": room(rect(8, 66, 50, 100, 5), "ore"),
        "The Second Link": room(rect(8, 14, 50, 50, 5), "ore"),
        "The Third Link": room(rect(62, 14, 104, 50, 5), "molten", "wall_hot", [("di_slag_heap", 4), ("rf_ore_cart", 3), ("di_crucible", 4), ("rf_lava_stalagmite", 3)]),
        "The Last Link": room(rect(62, 66, 104, 100, 5), "ore"),
        "The Slave Pen": room(rect(64, 112, 100, 128, 2), "pen", edge=[]),
        "The Overseer's Office": room(rect(116, 58, 141, 84, 2), "office", "wall_brick", []),
        "The Way Out": room(lobes((124, 112, 13, 10)), "dirt", edge=[]),
    },
    links=[([(22, 114), (24, 94)], 11, "ore"), ([(29, 70), (29, 46)], 12, "ore"), ([(46, 32), (66, 32)], 12, "ore"), ([(83, 46), (83, 70)], 12, "ore"), ([(46, 83), (66, 83)], 9, "ore"),
           ([(83, 96), (83, 118)], 8, "pen"), ([(100, 74), (120, 72)], 9, "office"), ([(96, 120), (116, 114)], 6, "dirt"), ([(126, 106), (130, 80)], 6, "dirt")],
    floors={"ore": (CS + "rf_ore_floor_a", 1.06), "molten": (CS + "rf_molten_floor_a", .74), "pen": (CS + "rf_trogg_floor_a", .74), "office": (CS + "rf_scaffold_floor_a", .84), "dirt": (CS + "rf_trogg_floor_a", .62)},
    walls={"wall": (ST + "basalt_cliff", .66), "wall_hot": (CS + "rf_lava_wall_a", .60), "wall_brick": (CS + "rf_brick_wall_a", .84)},
    rocks=[(24, 79, 34, 87), (24, 28, 34, 37), (78, 28, 88, 37), (78, 79, 88, 87)],
    bosses=[(129, 70, "Overseer Maltorius"), (29, 22, "The Chainmistress"), (95, 32, "Slag-Fed Golem")], final="Overseer Maltorius", chests=[(70, 124), (98, 18), (136, 80)],
    edge=_WORKS, bits=[("den_rock_rubble", 1), ("den_leg_bones", 1)],
    dressing=[
        # a light at every pillar's foot
        *[("rf_brazier", x, y, 3, "core") for x, y in ((22, 90), (37, 90), (22, 40), (37, 40), (76, 90), (91, 90))],
        # the chainmistress's wall
        *[("bbc_chains", x, 20, 4, "core") for x in (16, 22, 37, 43)],
        # the golem's supper
        ("di_blast_furnace", 68, 22, 7, "core"), ("di_crucible", 72, 42, 4, "core"), ("di_bellows", 99, 44, 4, "core"), ("di_steam_pipes", 78, 20, 4, "core"), ("rf_golem_husk", 98, 24, 3, "core"),
        # the pen, and what's behind the hide
        ("di_cage", 68, 117, 4, "core"), ("di_cage", 74, 117, 4, "core"), ("rf_shackle_frame", 78, 126, 4, "core"), ("dh_bedrolls", 88, 124, 2, False),
        ("dh_bedrolls", 80, 121, 2, False), ("vot_hide_rack", 98, 116, 4, "core"), ("dw_names_board", 90, 116, 3, "core"),
        ("rf_tool_rack", 118, 107, 3, "core"), ("den_rock_rubble", 132, 114, 2, False), ("den_rock_rubble", 122, 119, 2, False), ("den_torch", 116, 119, 3, "core"), ("den_rock_rubble", 130, 118, 3, "core"),
        # the office
        ("bbc_warlock_desk", 129, 64, 4, "core"), ("bbc_bookshelf", 121, 62, 4, "core"), ("bbc_bookshelf", 137, 62, 4, "core"), ("di_brazier", 119, 79, 3, "core"), ("di_brazier", 138, 74, 3, "core"),
        ("loot_crate_barrel", 122, 80, 3, "core"),
    ])

LX, LY = 74, 66
_VENT = [("rf_lava_stalagmite", 4), ("rf_obsidian_spikes", 4), ("lava_spikes", 3), ("rf_lava_fissure", 3)]
P_BELOW = _plan(
    BELOW, 1063, size=(156, 136), door=(74, 135), start=(74, 131),
    desc="A lava tube under the cinder rise, with a lake of the Seam's own fire in the middle of it and an island in the middle of that. The "
         "loyalists come down here to pray, and to feed something. There's a queue of carts at the near side.",
    rooms={
        "The Spur": room(lobes((74, 119, 18, 9)), "scoria"),
        "The Ring": room(rect(22, 28, 126, 106, 16), "scoria", edge=[]),
        "The Lake of Fire": room(lobes((LX, LY, 17, 13)), "glass", edge=[]),
        "Lathoric's Altar": room(lobes((LX, 18, 28, 12)), "cult", "wall_hot", []),
        "The Wyrm's Tube": room(lobes((16, 66, 12, 16)), "scoria", "wall_hot", []),
        "The Offering Shelf": room(lobes((138, 66, 13, 16)), "scoria"),
    },
    links=[([(74, 114), (74, 100)], 12, "scoria"), ([(74, 34), (74, 22)], 13, "cult"), ([(20, 66), (30, 66)], 11, "scoria"), ([(118, 66), (132, 66)], 11, "scoria"),
           ([(14, 56), (30, 26), (54, 18)], 8, "scoria"), ([(136, 54), (118, 26), (96, 18)], 8, "scoria")],
    floors={"scoria": (ST + "scoria", .72), "glass": (ST + "obsidian", .84), "cult": (CS + "rf_cult_floor_a", .76)},
    walls={"wall": (CS + "rf_basalt_wall_a", .72), "wall_hot": (CS + "rf_lava_wall_a", .66)},
    pools=[(51, 50, 17, 11, 0), (97, 50, 17, 11, 0), (51, 83, 17, 11, 0), (97, 83, 17, 11, 0)],
    solid_pools=True,
    water=(ST + "obsidian", .62, CS + "rf_lava_floor_a", 1.05), glows=[("pool", (255, 120, 34), 3.4, .36)],
    bosses=[(LX, LY, "Obsidion"), (LX, 19, "Lathoric the Black"), (17, 66, "Emberwyrm")], final="Obsidion", chests=[(144, 60), (10, 58), (98, 16)],
    edge=_VENT, bits=[("den_rock_rubble", 1)],
    dressing=[
        # its dinner, in a line
        *[("rf_ore_cart", 66, y, 3, "core") for y in (95, 101, 114)], ("rf_ore_cart", 82, 101, 3, "core"), ("di_crane_hook", 82, 94, 5, "core"),
        # the island
        ("rf_golem_husk", 62, 60, 3, "core"), ("rf_golem_husk", 86, 72, 3, "core"), ("rf_obsidian_spikes", 62, 73, 4, "core"), ("rf_obsidian_spikes", 86, 60, 4, "core"),
        # the altar
        ("rf_obsidian_throne", LX, 10, 6, "core"), ("rf_sacrificial_altar", 62, 14, 4, "core"), ("rf_sacrificial_altar", 87, 14, 4, "core"), *[("rf_cult_banner", x, 13, 5, "core") for x in (54, 95)],
        ("ritual_brazier", 60, 25, 4, "core"), ("ritual_brazier", 88, 25, 4, "core"), ("di_rune_obelisk", 48, 18, 5, "core"), ("di_rune_obelisk", 101, 21, 5, "core"),
        # the road round
        *[("di_rune_obelisk", x, y, 5, "core") for x, y in ((29, 44), (120, 44), (29, 92), (120, 92))], *[("rf_lava_stalagmite", x, y, 4, "core") for x, y in ((40, 34), (108, 34), (40, 102), (108, 102), (27, 80), (122, 80))],
        # the wyrm
        ("bone_pile", 12, 76, 3, "core"), ("vot_beast_ribcage", 20, 54, 4, "core"), ("rf_obsidian_spikes", 9, 62, 4, "core"),
    ])

KIT = CaveKit("searing_gorge", {TUNNELS: P_TUNNELS, BELOW: P_BELOW})
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
SIZE = {n: p["size"] for n, p in KIT.plans.items()}
DESC = {n: p["desc"] for n, p in KIT.plans.items()}
PORTAL = {n: p["door"] for n, p in KIT.plans.items()}
PORTALS = {n: [d] for n, d in PORTAL.items()}
START = {n: p["start"] for n, p in KIT.plans.items()}
build, generate = KIT.build, KIT.generate
