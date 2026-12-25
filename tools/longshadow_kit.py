"""What the two maps of the Long Shadow share (docs/long_shadow_brief.md, 25 Dec 2026): dry red country between the Barrens and Desolace. It's green in the shade. Old art, all of it."""
from tools import caverns_kit as K

SN, MU, DS, FE = "southern_needles/materials/", "mulgore/ground/", "desolace/ground/", "feralas/ground/"
REGION = "Kalimdor - The Long Shadow"
PLANKS = (SN + "sn_plank_deck.png", 1.0, 0.8, (1.04, 1.0, 0.94))
#: what grows where the sun doesn't get
COOL = ("long_shadow/cool_grass.png", 1.2, 0.85, (1.0, 1.0, 0.95))
SPRING = (SN + "sn_spring_grass.png", 1.1, 0.9, (1.0, 1.0, 1.0))


def dry(**over):
    s = dict(canopy=(SN + "sn_needle_sand.png", 0.72, 0.8, (1.04, 1.0, 0.92)), forest_floor=(SN + "sn_grass_dirt_mix.png", 1.08, 0.8, (1.04, 1.0, 0.86)), forest_grass=(SN + "sn_dry_grass.png", 1.1, 0.78, (1.06, 1.02, 0.86)), fern_floor=(SN + "sn_desert_scrub.png", 1.06, 0.8, (1.04, 1.0, 0.9)),
             root_earth=(SN + "sn_dust_pebbles.png", 1.05, 0.78, (1.04, 1.0, 0.9)), needle_mulch=(SN + "sn_hardpan.png", 1.05, 0.78, (1.04, 1.0, 0.9)), bluebell=(DS + "ds_bloom_gold.png", 1.0, 0.9, (1.0, 1.0, 1.0)),
             road_centre=(SN + "sn_packed_path.png", 1.18, 0.7, (1.04, 1.0, 0.9)), road_edge=(SN + "sn_camp_dirt.png", 1.12, 0.75, (1.04, 1.0, 0.92)),
             lake_shallow=(SN + "sn_pool_shallow.png", 1.15, 0.9, (0.96, 1.0, 1.06)), lake_deep=(SN + "sn_pool_deep.png", 1.1, 0.95, (0.92, 1.0, 1.1)), stream_bed=SN + "sn_wash_gravel.png",
             beach=(SN + "sn_wash_gravel.png", 1.06, 0.8, (1.04, 1.0, 0.94)), wet_sand=(SN + "sn_wet_sand.png", 1.05, 0.8, (1.04, 1.0, 0.94)), rocky_ground=(SN + "sn_stone_terrace.png", 1.0, 0.8, (1.04, 1.0, 0.94)),
             cliff_a=(SN + "sn_layered_stone.png", 0.82, 0.8, (1.06, 0.96, 0.86)), cliff_b=(SN + "sn_undercut.png", 1.0, 0.8, (1.04, 1.0, 0.94)))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("ds_joshua_tall", 7), _T("sn_saguaro", 6)], "mid": [_T("ds_joshua_stand", 6), _T("sn_saguaro", 5)], "small": [_T("sn_thornbush", 3), _T("sn_desert_sage", 3), _T("sn_barrel_cactus", 2)], "woods": [_T("ds_joshua_tall", 7), _T("ds_joshua_stand", 6), _T("ds_creosote", 4)]}
CLUTTER = [(0.012, 20, "sn_grass_tuft", 2, K.where("sn_grass_tuft")), (0.010, 24, "ds_desert_holly", 3, K.where("ds_desert_holly"))]
