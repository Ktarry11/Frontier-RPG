"""Hand-placed dungeon layouts (Kyle: "lets hand build some of them").

Replaces the generator-driven versions of Blackfathom Deeps, Widow's Lair
and Shadowfang Keep. Every room, corridor and prop below is placed at an
explicit coordinate - no random scatter decides the shape. Hard contracts
kept exactly (world/portal_manager.py _links):
    Blackfathom Deeps  portal (120, 205) <-> Ashenvale West (30, 20)
    Widow's Lair       portal ( 70, 108) <-> Silverpine North (170, 100)
    Shadowfang Keep    portal ( 85, 152) <-> Silverpine South (100, 155)
Each generator ends with Builder.verify(): a 4-way flood fill from the
portal must reach every boss and chest or the zone fails to build.
"""
from world.tilemap import Tilemap
from tools.dungeon_builder import Builder
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

NAGA = "assets/tiles/naga_dungeon/"
SEABED = "assets/tiles/seabed/"
RUINS = "assets/tiles/ruins/"
CORR = "assets/tiles/ashenvale_corruption/props/"
DEN = "assets/tiles/the_den/props/"
CAVE_LM = "assets/tiles/cave_landmarks/"
TIRA = "assets/tiles/tiragarde_keep/props/"
HAUNT = "assets/tiles/haunted_forest/props/"
SKULL = "assets/tiles/skull_rock/props/"
DP = "assets/tiles/dungeon_props/"




GRO = DP + "grotto_"


def generate_sunken_grotto_of_the_deep():
    """Sunken Grotto of the Deep (110x95): the Durotar naga sea-cave, drawn by hand.

    Landing -> Flooded Hall (tidepool, coiled serpent skeleton) with two side
    wings (west: Pearl Nook treasure alcove, east: Kelp Garden) and a fork:
      WEST  Shipwreck Cove   - Captain Silas Blackwake (wrecked bow, cannons, skeletons)
      EAST  Crab Den         - Old Ironshell (nest, molted shells, tide pools)
    Both forks rejoin at the Naga Shrine (statues, shell altars), which leads
    north into the Naga Sanctum - Ves'thalla the Shrinekeeper before a coral throne.
    Hard contract kept: portal (55, 92) <-> Durotar (120, 40).
    """
    zone = Tilemap("Sunken Grotto of the Deep", 110, 95,
                   "A drowned sea-cave beneath Durotar's northeast coast, "
                   "claimed by naga.")
    zone.is_cave = True
    zone.region = "Durotar"
    b = Builder(zone, wall_id="wall", floor_id="dirt")

    entrance = (55, 92)
    pirate = (22, 50)
    crab = (88, 50)
    guardian = (55, 10)

    # --- Landing + Flooded Hall ---
    b.lobes([(55, 87, 10, 6), (46, 86, 4, 3), (64, 86, 4, 3)])
    b.corridor([(55, 81), (55, 75)], width=1)
    b.lobes([(55, 66, 15, 9), (42, 64, 6, 5), (68, 64, 6, 5), (55, 74, 6, 3)])
    b.water([(55, 65, 8, 4)], island=[(55, 65, 2, 1)])
    zone.add_subzone("The Landing", 43, 80, 25, 14)
    zone.add_subzone("The Flooded Hall", 38, 56, 36, 22)

    # --- West wing: Pearl Nook (optional treasure alcove) ---
    b.corridor([(40, 66), (28, 68)], width=1)
    b.lobes([(20, 68, 9, 6), (14, 64, 4, 3)], base="sand")
    zone.add_subzone("The Pearl Nook", 9, 60, 24, 16)

    # --- East wing: Kelp Garden (dead end, flavour + trash) ---
    b.corridor([(70, 66), (82, 68)], width=1)
    b.lobes([(91, 68, 10, 7), (98, 63, 4, 3)], base="grass")
    zone.add_subzone("The Kelp Garden", 79, 59, 26, 18)

    # --- West fork: Shipwreck Cove ---
    b.corridor([(46, 58), (34, 54), (28, 50)], width=1)
    b.lobes([(22, 46, 14, 10), (12, 40, 6, 5), (31, 38, 6, 5), (20, 55, 7, 3)])
    b.restyle(12, 38, 34, 58, floor="path")           # deck planks around the wreck
    b.water([(26, 50, 6, 3)])
    zone.add_subzone("Shipwreck Cove", 6, 33, 34, 26)

    # --- East fork: Crab Den ---
    b.corridor([(64, 58), (76, 54), (82, 50)], width=1)
    b.lobes([(88, 46, 14, 10), (98, 40, 6, 5), (79, 38, 6, 5), (90, 55, 7, 3)])
    b.restyle(76, 36, 102, 58, floor="sand")
    b.water([(84, 49, 5, 3)])
    zone.add_subzone("The Crab Den", 74, 33, 34, 26)

    # --- Both forks rejoin at the Naga Shrine ---
    b.corridor([(22, 36), (24, 29), (42, 27)], width=1)
    b.corridor([(88, 36), (86, 29), (68, 27)], width=1)
    b.lobes([(55, 26, 16, 8), (42, 25, 5, 4), (68, 25, 5, 4)])
    b.restyle(38, 18, 72, 34, floor="stone", wall="cliff")
    zone.add_subzone("The Naga Shrine", 37, 17, 36, 18)

    # --- Naga Sanctum (boss) ---
    b.corridor([(55, 18), (55, 15)], width=2)
    b.rect(36, 2, 74, 15, chamfer=3)
    b.restyle(36, 1, 74, 16, floor="stone", wall="cliff")
    zone.add_subzone("The Naga Sanctum", 34, 0, 42, 18)

    # --- Markers ---
    zone.set_tile(*entrance, "portal", "interaction")
    for pos in (pirate, crab, guardian):
        zone.set_tile(pos[0], pos[1], "boss_marker", "interaction")
    chests = [(44, 5), (14, 68)]
    for cx, cy in chests:
        zone.set_tile(cx, cy, "chest", "interaction")
    zone.boss_position = guardian
    zone.boss_positions = [
        (crab[0], crab[1], "Old Ironshell"),
        (pirate[0], pirate[1], "Captain Silas Blackwake"),
        (guardian[0], guardian[1], "Ves'thalla the Shrinekeeper"),
    ]

    # --- Props ---
    # Landing + Flooded Hall
    b.prop(GRO + "naga_column.png", 47, 83, 5, solid="core")
    b.prop(GRO + "naga_column.png", 63, 83, 5, solid="core")
    b.prop(GRO + "glow_coral.png", 50, 90, 3)
    b.prop(GRO + "barnacle_pillar.png", 45, 62, 5, solid="core")
    b.prop(GRO + "barnacle_pillar.png", 66, 62, 5, solid="core")
    b.prop(GRO + "serpent_skeleton.png", 47, 72, 6)
    b.prop(GRO + "glow_coral.png", 68, 72, 3)
    b.prop(GRO + "tide_pool.png", 58, 59, 3)
    # Pearl Nook
    b.prop(GRO + "giant_clam.png", 20, 66, 3)
    b.prop(GRO + "treasure_chest.png", 25, 72, 2)
    b.prop(GRO + "anchor.png", 15, 72, 3)
    b.prop(GRO + "glow_coral.png", 12, 66, 3)
    # Kelp Garden
    b.prop(GRO + "kelp_stalks.png", 88, 66, 4)
    b.prop(GRO + "kelp_stalks.png", 96, 70, 4)
    b.prop(GRO + "kelp_stalks.png", 90, 73, 4)
    b.prop(GRO + "tide_pool.png", 95, 64, 3)
    # Shipwreck Cove
    b.prop(GRO + "ship_bow.png", 16, 47, 11, solid="core")
    b.prop(GRO + "ship_cannon.png", 29, 44, 3, solid="core")
    b.prop(GRO + "pirate_skeletons.png", 27, 54, 3)
    b.prop(GRO + "ship_wheel.png", 14, 55, 3)
    b.prop(GRO + "barrel_stack.png", 30, 40, 3, solid="core")
    b.prop(GRO + "fishing_net.png", 12, 43, 3)
    b.prop(GRO + "anchor.png", 19, 56, 3)
    # Crab Den
    b.prop(GRO + "crab_nest.png", 94, 45, 4)
    b.prop(GRO + "crab_molt.png", 82, 44, 3)
    b.prop(GRO + "tide_pool.png", 82, 55, 4)
    b.prop(GRO + "barnacle_pillar.png", 98, 52, 5, solid="core")
    b.prop(GRO + "glow_coral.png", 79, 40, 3)
    b.prop(GRO + "crab_nest.png", 98, 40, 3)
    # Naga Shrine
    b.prop(GRO + "shell_altar.png", 47, 23, 5, solid="core")
    b.prop(GRO + "shell_altar.png", 63, 23, 5, solid="core")
    b.prop(GRO + "naga_priestess_statue.png", 41, 29, 6, solid="core")
    b.prop(GRO + "naga_priestess_statue.png", 69, 29, 6, solid="core")
    b.prop(GRO + "naga_rune_stone.png", 55, 21, 4)
    b.prop(GRO + "blue_brazier.png", 49, 31, 4, solid="core")
    b.prop(GRO + "blue_brazier.png", 61, 31, 4, solid="core")
    # Naga Sanctum
    b.prop(GRO + "naga_throne.png", 55, 7, 9, solid="core")
    for x in (41, 69):
        b.prop(GRO + "naga_warrior_statue.png", x, 10, 6, solid="core")
        b.prop(GRO + "naga_column.png", x, 5, 5, solid="core")
    b.prop(GRO + "blue_brazier.png", 46, 13, 4, solid="core")
    b.prop(GRO + "blue_brazier.png", 64, 13, 4, solid="core")
    b.prop(GRO + "shackle_frame.png", 48, 6, 4)
    b.prop(GRO + "naga_rune_stone.png", 62, 6, 4)

    b.verify(entrance, [(*pirate, "pirate"), (*crab, "crab"), (*guardian, "guardian")]
             + [(cx, cy, "chest") for cx, cy in chests])
    return zone


RF = DP + "rf_"
