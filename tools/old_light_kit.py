"""What the two maps of the Old Light share (docs/old_light_brief.md, 26 Dec 2026): the salt, the mirror, and the high red country west of it."""
from tools import caverns_kit as K

SF, OL, SK, SN, ST, FE, AS = "shimmering_flats/materials/", "old_light/ground/", "sky/ground/", "southern_needles/materials/", "stonetalon/materials/", "feralas/ground/", "aspen/materials/"
REGION = "Caelora - The Old Light"
MIRROR, EDGE = (OL + "ol_mirror_night.png", 1.12, 1.0, (1.0, 1.0, 1.0)), (OL + "ol_mirror_edge.png", 1.02, 0.9, (1.0, 1.0, 1.0))


def tex(d, n):
    import os
    return d + n + (".png" if os.path.exists("assets/tiles/" + d + n + ".png") else ".webp")


def salt(**over):
    w = lambda n, b=1.0, c=0.8, t=(1.0, 1.0, 1.02): (tex(SF, n), b, c, t)      # noqa: E731
    s = dict(forest_floor=w("sf_salt_white"), forest_grass=w("sf_salt_polygon"), fern_floor=w("sf_salt_plates", 1.04), root_earth=w("sf_salt_ripple", 0.98), needle_mulch=w("sf_salt_glazed", 1.0), bluebell=w("sf_salt_clay", 1.02),
             road_centre=w("sf_track_rut", 1.12, 0.5), road_edge=w("sf_salt_gravel", 1.06, 0.6), lake_shallow=EDGE, lake_deep=MIRROR, stream_bed=EDGE, beach=w("sf_salt_glazed", 1.02), wet_sand=EDGE,
             rocky_ground=w("sf_stones_salt"), cliff_a=(SK + "sk_white_stone.png", 0.86, 0.6, (1.0, 1.0, 1.03)), cliff_b=(SK + "sk_white_stone.png", 0.78, 0.6, (1.0, 1.0, 1.04)), satyr_earth=w("sf_salt_gravel", 1.02, 0.6))
    s.update(over)
    return K.sheet(**s)


def puna(**over):
    """The red country: thin yellow grass, bare red earth, and a lake the color of brick with white shores."""
    s = dict(forest_floor=(tex(AS, "asp_grass_dry"), 1.04, 0.8, (1.04, 1.0, 0.92)), forest_grass=(tex(AS, "asp_grass_seed"), 1.02, 0.8, (1.04, 1.0, 0.92)), fern_floor=(tex(SN, "sn_grass_dirt_mix"), 1.0, 0.8, (1.0, 1.0, 1.0)), root_earth=(tex(SN, "sn_dust_pebbles"), 1.0, 0.8, (1.0, 0.98, 0.95)),
             needle_mulch=(tex(SN, "sn_desert_scrub"), 1.0, 0.85, (1.0, 1.0, 1.0)), bluebell=(tex(AS, "asp_red_grass"), 1.04, 0.9, (1.0, 1.0, 1.0)), road_centre=(tex(SN, "sn_packed_path"), 1.04, 0.8, (1.0, 1.0, 1.0)), road_edge=(tex(SN, "sn_dust_drift"), 1.02, 0.8, (1.0, 1.0, 1.0)),
             lake_shallow=(SK + "sk_river_shallows.png", 1.0, 0.15, (1.36, 0.62, 0.5)), lake_deep=(SK + "sk_lake_deep.png", 1.16, 0.1, (1.62, 0.5, 0.38)), stream_bed=(SK + "sk_river_shallows.png", 1.0, 0.15, (1.36, 0.62, 0.5)),
             beach=(tex(SF, "sf_salt_white"), 1.02, 0.7, (1.0, 0.99, 0.97)), wet_sand=(tex(SF, "sf_salt_thin_mud"), 1.0, 0.7, (1.06, 0.96, 0.92)), rocky_ground=(tex(SN, "sn_rubble_base"), 1.0, 0.8, (1.0, 1.0, 1.0)),
             cliff_a=(tex(SN, "sn_layered_stone"), 0.86, 0.85, (1.0, 1.0, 1.0)), cliff_b=(tex(SN, "sn_layered_stone"), 0.76, 0.85, (1.0, 1.0, 1.0)), satyr_earth=(tex(SN, "sn_camp_dirt"), 1.0, 0.8, (1.0, 1.0, 1.0)))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
CACTUS = {"big": [_T("ds_salt_pinnacles", 4)], "mid": [_T("ds_salt_pinnacles", 3)], "small": [_T("ds_salt_pinnacles", 2)], "woods": [_T("ds_salt_pinnacles", 3)]}      # nothing grows on the salt; the cactus is all on Fish Island, put there by hand
SCRUB = {"big": [_T("sn_layered_stack", 6)], "mid": [_T("sn_thornbush", 3)], "small": [_T("sn_grass_tuft", 2)], "woods": [_T("sn_thornbush", 3), _T("sn_desert_sage", 3), _T("sn_boulder_red", 4)]}
SALT_CLUTTER = []
PUNA_CLUTTER = [(0.016, 32, "sn_grass_tuft", 2, K.where("sn_grass_tuft")), (0.006, 33, "sn_desert_sage", 2, K.where("sn_desert_sage"))]
