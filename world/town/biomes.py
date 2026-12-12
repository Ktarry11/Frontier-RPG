"""The founding choice: where your town stands (claude/unmapped_town_design.md, section 2).

Kyle, 11 Dec 2026: "I want the zone fully customizable. Like you're given multiple 'options' which then sets the base of
the zone....island, desert, forest, swamp etc." Fifteen in all: nine to found on (autumn added at Kyle's ask, "red and
gold"), four more that open by Unmapped depth or town rank, and two strange ones deep in the Unmapped (level-60 depths
75 and 150). Any of them can be moved to later by re-founding.

A biome sets the ground, the weather and what grows on the land you haven't cleared yet. It never decides how
buildings look: you pick a style for each building yourself (section 3.2).

  ground:  the painter's materials for the baked ground (tools/bake_town_ground.py), texture stems copied into
           assets/tiles/frontier_town/materials/ under the stem given here, with their weights
  trees, rocks, debris:
           what the land you haven't cleared yet is thick with, (image, height in tiles), all of it the biome's own.
           Kept apart because clearing pays by what you cleared (Kyle, 11 Dec 2026: "Ensure cleanable trees, rocks,
           debris is zone specific"): a palm on the island, a snow pine in the tundra, a mossy log in the forest.
  docks:   whether docks can be built (only by water)
"""

TP = "assets/tiles/"

BIOMES = {
    "island": {
        "name": "Island", "blurb": "Sand, palms and the sea on every side.",
        "ground": [("echo_isles/materials/echo_sand", 1.0), ("echo_isles/materials/echo_jungle_a", 0.55),
                   ("echo_isles/materials/echo_wetsand", 0.45)],
        "trees": [(TP + "echo_isles/props/palm_cluster.png", 6), (TP + "echo_isles/props/palm_lean_a.png", 6), (TP + "echo_isles/props/palm_lean_b.png", 6), (TP + "stranglethorn/props/stv_palm_young.png", 4)],
        "rocks": [(TP + "stranglethorn/props/stv_boulder_mossy.png", 2), (TP + "sea/props/sea_barnacle_rock.png", 2)],
        "debris": [(TP + "sea/props/dc_shell_bed.png", 1), (TP + "stranglethorn/props/stv_stump_fungus.png", 2)],
        "docks": True,
    },
    "coast": {
        "name": "Coast", "blurb": "Green headland running down to a long grey shore.",
        "ground": [("hillsbrad/materials/hb_grass", 1.0), ("echo_isles/materials/echo_sand", 0.5),
                   ("hillsbrad/materials/hb_field", 0.5)],
        "trees": [(TP + "aspen/props/asp_pine_bent.png", 7), (TP + "moonglade/props/mg_pine.png", 8),
                  (TP + "feralas/props/fe_bigleaf_bush.png", 2)],
        "rocks": [(TP + "barrens/props/br_mossy_boulder.png", 2), (TP + "feralas/props/fe_river_boulders.png", 2)],
        "debris": [(TP + "feralas/props/fe_reeds.png", 2), (TP + "ashenvale/props/ash_felled_tree.png", 2)],
        "docks": True,
    },
    "desert": {
        "name": "Desert", "blurb": "Red sand, cracked clay and a sky with nothing in it.",
        "ground": [("aspen/materials/asp_red_dust", 1.0), ("orgrimmar_city/materials/vot_hardpan", 0.6),
                   ("durotar_caves/materials/vot_dune_dim92", 0.4)],
        "trees": [(TP + "barrens/props/barrens_cactus.png", 4), (TP + "southern_needles/props/sn_barrel_cactus.png", 2), (TP + "barrens/props/br_dead_tree_vulture.png", 5)],
        "rocks": [(TP + "southern_needles/props/sn_boulder_red.png", 3), (TP + "southern_needles/props/sn_rock_spire.png", 6), (TP + "barrens/props/br_sandstone_boulders.png", 2)],
        "debris": [(TP + "southern_needles/props/sn_thornbush.png", 2)],
        "docks": False,
    },
    "forest": {
        "name": "Forest", "blurb": "Old woods, ferns and a carpet of leaves.",
        "ground": [("hillsbrad/materials/hb_grass", 1.0), ("hillsbrad/materials/hb_forest", 0.45),
                   ("hillsbrad/materials/hb_earth", 0.4)],
        "trees": [(TP + "ashenvale/props/large_canopy_tree.png", 9), (TP + "ashenvale/props/medium_canopy_tree.png", 7), (TP + "ashenvale/props/canopy_tree_cluster.png", 8)],
        "rocks": [(TP + "feralas/props/fe_moss_boulder.png", 2)],
        "debris": [(TP + "ashenvale/props/ash_felled_tree.png", 2), (TP + "moonglade/props/mg_mossy_log.png", 2)],
        "docks": False,
    },
    "swamp": {
        "name": "Swamp", "blurb": "Black water, mud and trees standing in it.",
        "ground": [("frontier_town/ground/ft_peat_moss", 1.0), ("frontier_town/ground/ft_bog_mud", 0.55), ("frontier_town/ground/ft_marsh_grass", 0.5), ("frontier_town/ground/ft_algae_mud", 0.35)],
        "trees": [(TP + "stranglethorn/props/stv_mangrove.png", 7), (TP + "barrens/props/nb_fen_willow.png", 7)],
        "rocks": [(TP + "stranglethorn/props/stv_boulder_mossy.png", 2)],
        "debris": [(TP + "stranglethorn/props/stv_stump_fungus.png", 2), (TP + "feralas/props/fe_reeds.png", 2)],
        "docks": True,
    },
    "jungle": {
        "name": "Jungle", "blurb": "Green so thick it drips.",
        "ground": [("echo_isles/materials/echo_jungle_a", 1.0), ("echo_isles/materials/echo_jungle_b", 0.7),
                   ("stranglethorn/materials/stv_fern", 0.5)],
        "trees": [(TP + "stranglethorn/props/stv_tree_buttress.png", 9), (TP + "stranglethorn/props/stv_tree_cluster.png", 8), (TP + "stranglethorn/props/stv_screw_pine.png", 6)],
        "rocks": [(TP + "feralas/props/fe_fern_rocks.png", 2), (TP + "stranglethorn/props/stv_boulder_mossy.png", 2)],
        "debris": [(TP + "stranglethorn/props/stv_palm_frond.png", 3), (TP + "stranglethorn/props/stv_stump_fungus.png", 2)],
        "docks": False,
    },
    "tundra": {
        "name": "Tundra", "blurb": "Packed snow, frozen pines and a long white quiet.",
        "ground": [("frontier_town/ground/ft_snow_powder", 1.0), ("frontier_town/ground/ft_snow_wind", 0.6), ("frontier_town/ground/ft_frost_grass", 0.4), ("frontier_town/ground/ft_snow_soil", 0.3)],
        "trees": [(TP + "plaguelands_secrets/props/ps_snow_pines.png", 9), (TP + "aspen/props/asp_pine_krummholz.png", 5)],
        "rocks": [(TP + "aspen/props/asp_boulder_lichen.png", 2)],
        "debris": [(TP + "plaguelands_secrets/props/ps_frozen_dead_tree.png", 5)],
        "docks": False,
    },
    "mountain": {
        "name": "Mountain", "blurb": "Scree, bare stone and tall pines on a high shelf.",
        "ground": [("aspen/materials/asp_dirt_grazed", 1.0), ("aspen/materials/asp_bedrock", 0.55),
                   ("aspen/materials/asp_scree", 0.4)],
        "trees": [(TP + "aspen/props/asp_pine_tall.png", 9), (TP + "aspen/props/asp_pine_bent.png", 6)],
        "rocks": [(TP + "aspen/props/asp_boulder.png", 3), (TP + "aspen/props/asp_boulder_split.png", 3)],
        "debris": [(TP + "aspen/props/asp_aspen_stump.png", 2)],
        "docks": False,
    },
    "autumn": {
        "name": "Autumn", "blurb": "Red and gold woods, and leaves that never stop falling.",
        "ground": [("frontier_town/ground/ft_autumn_grass", 1.0), ("frontier_town/ground/ft_autumn_leaves", 0.6), ("aspen/materials/asp_duff_gold", 0.3)],
        "trees": [(TP + "azshara/props/az_autumn_tree.png", 8), (TP + "azshara/props/az_gold_tree.png", 8), (TP + "azshara/props/az_birch_trio.png", 7)],
        "rocks": [(TP + "azshara/props/az_lichen_boulder.png", 2)],
        "debris": [(TP + "azshara/props/az_autumn_log.png", 2), (TP + "azshara/props/az_crimson_bush.png", 2)],
        "docks": False,
    },
    # four more that open later (Kyle, 11 Dec 2026: "a few more unlocks"), by Unmapped depth or by town rank
    "glowcap": {
        "name": "Glowcap Hollow", "blurb": "Glowing mushrooms and crystals under a cavern sky.", "opens_depth": 25,
        "ground": [("frontier_town/ground/ft_cavern_loam", 1.0), ("frontier_town/ground/ft_glow_lichen_stone", 0.5), ("frontier_town/ground/ft_crystal_grit", 0.4), ("frontier_town/ground/ft_mycelium_mat", 0.3)],
        "trees": [(TP + "underdark/props/ud_shroom_canopy.png", 8), (TP + "underdark/props/ud_shroom_cluster_blue.png", 4), (TP + "underdark/props/ud_fungal_shelf.png", 3)],
        "rocks": [(TP + "underdark/props/ud_crystal_spire.png", 6), (TP + "underdark/props/ud_crystal_violet.png", 4), (TP + "underdark/props/ud_lichen_boulder.png", 2)],
        "debris": [(TP + "underdark/props/ud_masonry_rubble.png", 2)],
        "docks": False,
    },
    "moonlit": {
        "name": "Moonlit Grove", "blurb": "Silver woods and still water, quiet as a held breath.", "opens_rank": 3,
        "ground": [("ashenvale/materials/av_forest_grass", 1.0), ("ashenvale/materials/av_bluebell", 0.5),
                   ("ashenvale/materials/av_forest_floor", 0.45)],
        "trees": [(TP + "moonglade/props/mg_ancient_oak.png", 9), (TP + "moonglade/props/mg_silver_birch.png", 8), (TP + "moonglade/props/mg_blossom_tree.png", 7)],
        "rocks": [(TP + "moonglade/props/mg_moonstone.png", 3)],
        "debris": [(TP + "moonglade/props/mg_mossy_log.png", 2), (TP + "moonglade/props/mg_owl_stump.png", 2), (TP + "moonglade/props/mg_silver_mushrooms.png", 2)],
        "docks": True,
    },
    "ashen": {
        "name": "Ashen Caldera", "blurb": "Black rock, ember vents and the bones of burnt trees.", "opens_depth": 50,
        "ground": [("stonetalon/materials/st_ash_plain", 1.0), ("stonetalon/materials/st_basalt", 0.55),
                   ("stonetalon/materials/st_obsidian", 0.35)],
        "trees": [(TP + "stonetalon/props/st_giant_snag.png", 9)],
        "rocks": [(TP + "stonetalon/props/st_obsidian_boulder.png", 3), (TP + "stonetalon/props/st_cinder_cone.png", 4), (TP + "stonetalon/props/st_fumarole.png", 3)],
        "debris": [(TP + "aspen/props/asp_stump_burned.png", 2), (TP + "stonetalon/props/st_pumice_pile.png", 2)],
        "docks": False,
    },
    "canopy": {
        "name": "Canopy Bough", "blurb": "A broad branch of a tree so vast it has its own weather.", "opens_rank": 6,
        "ground": [("frontier_town/ground/ft_bark_floor", 1.0), ("frontier_town/ground/ft_bark_moss", 0.5)],
        "trees": [(TP + "worldtree/props/wt_leaf_crown.png", 8)],
        "rocks": [(TP + "worldtree/props/wt_fork_boulder.png", 3)],
        "debris": [(TP + "worldtree/props/wt_fallen_branch.png", 3), (TP + "worldtree/props/wt_bromeliads.png", 2), (TP + "worldtree/props/wt_dead_stub.png", 3), (TP + "worldtree/props/wt_lightning_stump.png", 4)],
        "docks": False,
    },
    # the strange two, opened deep in the Unmapped (level-60 depths 75 and 150)
    "sky_shelf": {
        "name": "Sky Shelf", "blurb": "A shelf of ground hanging in open sky.", "strange": True, "opens_depth": 75,
        "ground": [("hillsbrad/materials/hb_grass", 1.0), ("aspen/materials/asp_bedrock", 0.5)],
        "trees": [(TP + "aspen/props/asp_pine_young.png", 5)],
        "rocks": [(TP + "aspen/props/asp_boulder.png", 3)],
        "debris": [(TP + "aspen/props/asp_aspen_stump.png", 2)],
        "docks": False,
    },
    "seam_waste": {
        "name": "Seam-Scarred Waste", "blurb": "Ground where two worlds were joined badly.", "strange": True,
        "opens_depth": 150,
        "ground": [("southern_needles/materials/sn_cracked_clay", 1.0), ("aspen/materials/asp_bedrock", 0.5)],
        "trees": [(TP + "barrens/props/br_dead_tree_vulture.png", 5)],
        "rocks": [(TP + "southern_needles/props/sn_rock_spire.png", 6), (TP + "southern_needles/props/sn_rock_arch.png", 5)],
        "debris": [(TP + "stonetalon/props/st_pumice_pile.png", 2)],
        "docks": False,
    },
}

ORDER = ["island", "coast", "desert", "forest", "autumn", "swamp", "jungle", "tundra", "mountain",
         "glowcap", "moonlit", "ashen", "canopy", "sky_shelf", "seam_waste"]


def get(biome_id):
    return BIOMES.get(biome_id)


def open_to(biome_id, best_depth_60=0, town_rank=0):
    """Can this biome be chosen now? Nine are open from the start; the rest wait on the level-60 Unmapped record
    (opens_depth) or on the town's rank (opens_rank)."""
    b = BIOMES.get(biome_id)
    if not b:
        return False
    if "opens_depth" in b and best_depth_60 < int(b["opens_depth"]):
        return False
    if "opens_rank" in b and town_rank < int(b["opens_rank"]):
        return False
    return True


def unlock_line(biome_id):
    b = BIOMES.get(biome_id) or {}
    if "opens_depth" in b:
        return f"Opens at depth {b['opens_depth']} in the Unmapped."
    if "opens_rank" in b:
        return f"Opens when your town reaches rank {b['opens_rank']}."
    return ""


def baked_dir(biome_id):
    return f"assets/tiles/frontier_town/baked_{biome_id}"


def wilds(biome):
    """[(path, height, kind)] for everything a biome's wild land grows; kind is tree, rock or debris."""
    b = BIOMES.get(biome) if isinstance(biome, str) else biome
    out = []
    for kind in ("trees", "rocks", "debris"):
        out += [(p, h, kind[:-1] if kind != "debris" else "debris") for p, h in (b or {}).get(kind, [])]
    return out
