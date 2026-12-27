"""What the Drowned Cathedral's map is made of (docs/drowned_cathedral_brief.md): roofs, and the black water under them, and a city with its lights on."""
from tools import caverns_kit as K

SK = "sky/ground/sk_"
DN, CL, DW, MG = "drowned/ground/dn_", "cold_lands/ground/cl_", "deadwind/ground/dw_", "moonglade/ground/mg_"
REGION = "The Drowned Cathedral"


def r(name, bright=1.0, tint=(1.0, 1.0, 1.0)):
    return (DN + name + ".png", bright, 1.0, tint)


SLATE, CLAY, COPPER, LEAD, THATCH, MOSS = r("slate", 1.4), r("clay", 1.4), r("copper", 1.2), r("lead", 1.25), r("thatch", 1.35), r("mossy", 1.35)
PLANK = (MG + "boardwalk.png", 1.7, 0.9, (1.0, 0.96, 0.9))
WATER = (CL + "mere_deep.png", 1.05, 1.0, (0.62, 1.1, 1.15))
STREETS = (DW + "broken_cobble.png", 0.85, 0.5, (0.55, 1.05, 1.1))
LIT = (SK + "gold_moss.png", 1.9, 0.6, (1.35, 1.1, 0.75))
GARDEN = (MG + "moss.png", 1.0, 0.9, (1.0, 1.0, 0.95))


def city(**over):
    s = dict(forest_floor=SLATE, forest_grass=SLATE, fern_floor=r("slate", 1.32), root_earth=SLATE, needle_mulch=r("slate", 1.36), bluebell=MOSS, road_centre=SLATE, road_edge=SLATE, lake_shallow=WATER, lake_deep=WATER, stream_bed=WATER, lake_mud=SLATE, beach=SLATE, wet_sand=SLATE, rocky_ground=LEAD, canopy=r("slate", 0.8),
             cliff_a=(DW + "black_rock.png", 1.2, 0.5, (0.9, 1.0, 1.05)), cliff_b=(DW + "black_rock.png", 1.0, 0.5, (0.9, 1.0, 1.05)))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("dn_chimney_stone", 5), _T("dn_chimney_cold", 5)], "mid": [_T("dn_chimney_brick", 5), _T("dn_chimney_cold", 4)], "small": [_T("dn_chimney_cold", 3)], "woods": [_T("dn_chimney_brick", 5), _T("dn_chimney_stone", 5), _T("dn_chimney_cold", 5)]}
CLUTTER = [(0.004, 30, "mg_fern", 2, K.where("mg_fern")), (0.003, 34, "cs_bird_nest", 2, K.where("cs_bird_nest"))]
