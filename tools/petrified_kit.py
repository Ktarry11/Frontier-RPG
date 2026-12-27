"""What the Petrified Sea's map is made of (docs/petrified_sea_brief.md). The stones are tools/petrified_art.py's: malachite and lapis for the water, white quartz for the foam, and the reef's three colors."""
from tools import caverns_kit as K

PT = "petrified/ground/pt_"
REGION = "The Petrified Sea"


def g(name, bright=1.0, color=1.0, tint=(1.0, 1.0, 1.0)):
    return (PT + name + ".png", bright, color, tint)


SWELL, TROUGH, SHALLOW, SURF, FOAM, DEEP, CREST, WHALE = g("swell", 1.55), g("trough", 1.3), g("shallow", 1.0, 0.95), g("surf", 1.3), g("foam", 1.05), g("deep", 1.7), g("crest", 1.35), g("whale", 1.0)
ROSE, RED, AMBER, KELP, CHIPS = g("coral_rose", 0.95), g("coral_red", 0.95), g("coral_amber", 0.95), g("kelp_floor", 0.92), g("chippings", 0.95)
DECK = ("moonglade/ground/mg_boardwalk.png", 1.35, 1.0, (1.12, 1.0, 0.86))


def sea(**over):
    s = dict(forest_floor=SWELL, forest_grass=g("swell", 1.75), fern_floor=g("swell", 1.42), root_earth=g("swell", 1.65), needle_mulch=g("swell", 1.35), bluebell=SURF, road_centre=g("whale", 1.02, 0.9, (1.0, 1.0, 0.94)), road_edge=g("chippings", 1.35, 0.7),
             lake_shallow=g("trough", 1.1), lake_deep=g("deep", 1.0), stream_bed=CHIPS, lake_mud=CHIPS, beach=g("foam", 0.9), wet_sand=CHIPS, rocky_ground=g("chippings", 0.85), canopy=g("swell", 1.15), cliff_a=g("wall", 1.12), cliff_b=g("wall", 0.95))
    s.update(over)
    return K.sheet(**s)


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("pt_kelp", 9), _T("pt_kelp", 10), _T("pt_stack", 9)], "mid": [_T("pt_bladders", 6), _T("pt_kelp", 7)], "small": [_T("pt_splash_green", 3), _T("pt_cluster_white", 3)], "woods": [_T("pt_kelp", 10), _T("pt_kelp", 12), _T("pt_kelp", 9), _T("pt_bladders", 7)]}
CLUTTER = [(0.006, 22, "pt_splash_green", 2, K.where("pt_splash_green")), (0.005, 26, "pt_cluster_white", 2, K.where("pt_cluster_white")), (0.003, 34, "pt_splash", 2, K.where("pt_splash"))]
