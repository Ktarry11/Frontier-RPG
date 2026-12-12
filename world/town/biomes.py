"""The founding choice: where your town stands (claude/unmapped_town_design.md, section 2).

Kyle, 11 Dec 2026: "I want the zone fully customizable. Like you're given multiple 'options' which then sets the base of
the zone....island, desert, forest, swamp etc." Ten in all: eight to found on, and two strange ones that open deep in
the Unmapped (level-60 depths 75 and 150) and can be moved to by re-founding.

A biome sets the ground, the weather and what grows on the land you haven't cleared yet. It never decides how
buildings look: you pick a style for each building yourself (section 3.2).

  ground:  the painter's materials for the baked ground (tools/bake_town_ground.py), texture stems copied into
           assets/tiles/frontier_town/materials/ under the stem given here, with their weights
  wilds:   the props uncleared land is thick with, (image, height in tiles)
  docks:   whether docks can be built (only by water)
"""

TP = "assets/tiles/"

BIOMES = {
    "island": {
        "name": "Island", "blurb": "Sand, palms and the sea on every side.",
        "ground": [("echo_isles/materials/echo_sand", 1.0), ("echo_isles/materials/echo_jungle_a", 0.55),
                   ("echo_isles/materials/echo_wetsand", 0.45)],
        "wilds": [(TP + "echo_isles/props/palm_cluster.png", 6), (TP + "echo_isles/props/palm_lean_a.png", 6),
                  (TP + "echo_isles/props/palm_lean_b.png", 6), (TP + "stranglethorn/props/stv_palm_young.png", 4),
                  (TP + "stranglethorn/props/stv_boulder_mossy.png", 2)],
        "docks": True,
    },
    "coast": {
        "name": "Coast", "blurb": "Green headland running down to a long grey shore.",
        "ground": [("hillsbrad/materials/hb_grass", 1.0), ("echo_isles/materials/echo_sand", 0.5),
                   ("hillsbrad/materials/hb_field", 0.5)],
        "wilds": [(TP + "feralas/props/fe_resin_tree.png", 7), (TP + "barrens/props/br_mossy_boulder.png", 2),
                  (TP + "feralas/props/fe_bigleaf_bush.png", 2), (TP + "feralas/props/fe_reeds.png", 2)],
        "docks": True,
    },
    "desert": {
        "name": "Desert", "blurb": "Red sand, cracked clay and a sky with nothing in it.",
        "ground": [("aspen/materials/asp_red_dust", 1.0), ("orgrimmar_city/materials/vot_hardpan", 0.6),
                   ("durotar_caves/materials/vot_dune_dim92", 0.4)],
        "wilds": [(TP + "southern_needles/props/sn_barrel_cactus.png", 2),
                  (TP + "barrens/props/barrens_cactus.png", 4), (TP + "southern_needles/props/sn_boulder_red.png", 3),
                  (TP + "southern_needles/props/sn_rock_spire.png", 6), (TP + "southern_needles/props/sn_thornbush.png", 2)],
        "docks": False,
    },
    "forest": {
        "name": "Forest", "blurb": "Old woods, ferns and a carpet of leaves.",
        "ground": [("hillsbrad/materials/hb_grass", 1.0), ("hillsbrad/materials/hb_forest", 0.45),
                   ("hillsbrad/materials/hb_earth", 0.4)],
        "wilds": [(TP + "ashenvale/props/large_canopy_tree.png", 9), (TP + "ashenvale/props/medium_canopy_tree.png", 7),
                  (TP + "ashenvale/props/canopy_tree_cluster.png", 8), (TP + "feralas/props/fe_moss_boulder.png", 2)],
        "docks": False,
    },
    "swamp": {
        "name": "Swamp", "blurb": "Black water, mud and trees standing in it.",
        "ground": [("silverpine/materials/sp_bog_mud", 1.0), ("stranglethorn/materials/stv_fern", 0.5),
                   ("silverpine/materials/sp_cold_grass", 0.45)],
        "wilds": [(TP + "stranglethorn/props/stv_mangrove.png", 7), (TP + "barrens/props/nb_fen_willow.png", 7),
                  (TP + "stranglethorn/props/stv_stump_fungus.png", 2), (TP + "feralas/props/fe_reeds.png", 2)],
        "docks": True,
    },
    "jungle": {
        "name": "Jungle", "blurb": "Green so thick it drips.",
        "ground": [("echo_isles/materials/echo_jungle_a", 1.0), ("echo_isles/materials/echo_jungle_b", 0.7),
                   ("stranglethorn/materials/stv_fern", 0.5)],
        "wilds": [(TP + "stranglethorn/props/stv_tree_buttress.png", 9), (TP + "stranglethorn/props/stv_tree_cluster.png", 8),
                  (TP + "stranglethorn/props/stv_screw_pine.png", 6), (TP + "stranglethorn/props/stv_palm_frond.png", 3)],
        "docks": False,
    },
    "tundra": {
        "name": "Tundra", "blurb": "Packed snow, frozen pines and a long white quiet.",
        "ground": [("underdark/materials/ud_snow_pack", 1.0), ("aspen/materials/asp_snow_packed", 0.5),
                   ("aspen/materials/asp_pond_ice", 0.25)],
        "wilds": [(TP + "plaguelands_secrets/props/ps_snow_pines.png", 9), (TP + "aspen/props/asp_pine_krummholz.png", 5),
                  (TP + "aspen/props/asp_boulder_lichen.png", 2)],
        "docks": False,
    },
    "mountain": {
        "name": "Mountain", "blurb": "Scree, bare stone and tall pines on a high shelf.",
        "ground": [("aspen/materials/asp_dirt_grazed", 1.0), ("aspen/materials/asp_bedrock", 0.55),
                   ("aspen/materials/asp_scree", 0.4)],
        "wilds": [(TP + "aspen/props/asp_pine_tall.png", 9), (TP + "aspen/props/asp_pine_bent.png", 6),
                  (TP + "aspen/props/asp_boulder.png", 3), (TP + "aspen/props/asp_boulder_split.png", 3)],
        "docks": False,
    },
    # the strange two, opened deep in the Unmapped (level-60 depths 75 and 150)
    "sky_shelf": {
        "name": "Sky Shelf", "blurb": "A shelf of ground hanging in open sky.", "strange": True, "opens_at": 75,
        "ground": [("hillsbrad/materials/hb_grass", 1.0), ("aspen/materials/asp_bedrock", 0.5)],
        "wilds": [(TP + "aspen/props/asp_boulder.png", 3)],
        "docks": False,
    },
    "seam_waste": {
        "name": "Seam-Scarred Waste", "blurb": "Ground where two worlds were joined badly.", "strange": True,
        "opens_at": 150,
        "ground": [("southern_needles/materials/sn_cracked_clay", 1.0), ("aspen/materials/asp_bedrock", 0.5)],
        "wilds": [(TP + "southern_needles/props/sn_rock_spire.png", 6)],
        "docks": False,
    },
}

ORDER = ["island", "coast", "desert", "forest", "swamp", "jungle", "tundra", "mountain", "sky_shelf", "seam_waste"]


def get(biome_id):
    return BIOMES.get(biome_id)


def open_to(biome_id, best_depth_60=0):
    """Can this biome be chosen now? The strange two wait on the level-60 Unmapped record."""
    b = BIOMES.get(biome_id)
    if not b:
        return False
    return not b.get("strange") or best_depth_60 >= int(b.get("opens_at", 10 ** 9))


def baked_dir(biome_id):
    return f"assets/tiles/frontier_town/baked_{biome_id}"
