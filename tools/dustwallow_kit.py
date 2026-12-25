"""What Dustwallow's three maps share (docs/dustwallow_brief.md, 24 Dec 2026): the ground, the water and the trees. Old art, all of it."""
from tools import caverns_kit as K

FT, FE, PL, DW, MG, DM, ST = "frontier_town/ground/", "feralas/ground/", "plaguelands/ground/", "deadwind/ground/", "moonglade/ground/", "dire_maul/ground/", "stranglethorn/materials/"
SV, FEP, NB, PSP, ASP, WTP, EK = (K.K.T + d for d in ("stranglethorn/props/", "feralas/props/", "northern_barrens/props/", "shadowpine/props/", "aspen/props/", "worldtree/props/", "eastern_kingdoms/props/"))
REGION = "Kalimdor - Dustwallow Marsh"
FLAGS = (PL + "pl_mossy_flag.png", 1.12, 0.7, (1.0, 1.0, 0.94))
PLANKS = (MG + "mg_boardwalk.png", 1.05, 0.55, (1.1, 0.98, 0.84))


def marsh(**over):
    s = dict(forest_floor=(FT + "ft_algae_mud.png", 1.12, 0.8, (1.0, 1.0, 0.92)), forest_grass=(FE + "fe_marsh_grass.png", 1.0, 0.72, (0.98, 1.0, 0.86)), fern_floor=(FT + "ft_marsh_grass.png", 1.1, 0.8, (1.0, 1.0, 0.94)),
             root_earth=(FT + "ft_peat_moss.png", 1.2, 0.8, (1.0, 1.0, 0.96)), needle_mulch=(FE + "fe_river_mud.png", 0.94, 0.8, (1.0, 0.98, 0.92)), bluebell=(FE + "fe_moss.png", 1.0, 0.75, (1.0, 1.0, 1.0)),
             road_centre=(FE + "fe_river_mud.png", 1.3, 0.75, (1.06, 1.0, 0.9)), road_edge=(FT + "ft_peat_moss.png", 1.1, 0.7, (1.0, 1.0, 0.92)),
             lake_shallow=(FE + "fe_reed_water.png", 0.92, 0.7, (0.94, 1.0, 0.92)), lake_deep=(FE + "fe_river_deep.png", 0.72, 0.6, (0.84, 1.0, 0.9)), stream_bed=FE + "fe_reed_water.png",
             beach=(MG + "mg_mud_shore.png", 0.86, 0.65, (1.0, 0.98, 0.9)), wet_sand=(FE + "fe_river_mud.png", 0.7, 0.7, (0.9, 0.96, 0.92)), rocky_ground=(PL + "pl_grey_moss.png", 1.1, 0.4, (0.98, 1.0, 0.94)),
             cliff_a=(FE + "fe_granite_cliff.png", 0.9, 0.6, (0.98, 1.0, 0.94)), cliff_b=(FE + "fe_granite_cliff.png", 0.8, 0.6, (0.98, 1.0, 0.94)), satyr_earth=(FE + "fe_river_mud.png", 0.9, 0.7, (1.0, 0.98, 0.92)))
    s.update(over)
    return K.sheet(**s)


#: mangroves with their feet in it, and willows on the dry ground
TREES = {"big": [(K.where("stv_mangrove") + "stv_mangrove.png", 11), (K.where("nb_fen_willow") + "nb_fen_willow.png", 11), (K.where("fe_moss_curtain_tree") + "fe_moss_curtain_tree.png", 12)],
         "mid": [(K.where("stv_mangrove") + "stv_mangrove.png", 9), (K.where("ps_bog_oak_stump") + "ps_bog_oak_stump.png", 5)], "small": [(K.where("bog_reeds_cluster") + "bog_reeds_cluster.png", 3), (K.where("fe_reeds") + "fe_reeds.png", 3)],
         "woods": [(K.where("stv_mangrove") + "stv_mangrove.png", 10), (K.where("nb_fen_willow") + "nb_fen_willow.png", 10)]}
CLUTTER = [(0.034, 11, "fe_reeds", 3, K.where("fe_reeds")), (0.022, 14, "bog_reeds_cluster", 3, K.where("bog_reeds_cluster")), (0.008, 26, "fe_moss_boulder", 4, K.where("fe_moss_boulder"))]
