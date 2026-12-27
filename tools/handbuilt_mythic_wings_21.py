"""
Hand-built: the Well of Embers' mythic wing (docs/mythic_design.md, 27 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE OTHER NOON (200x168). There's a stone, and there's daylight behind it. It's the Barrens in the middle of the day, gold from one side to the other, and nothing in it has got a shadow. That's because the shadows are all down here.
    Out of the Dark    The Long Grass    The Shade (1 Your Own Two Feet)    The Waterhole (off to the side)    High Noon (2 the Sun, From Behind)
"""
import math

from tools.cave_kit import lobes, poly, room

NOON = "The Well of Embers: The Other Noon"
FLOORS = (NOON,)
OUTSIDE = {"The Well of Embers": ("The Well of Embers", (186, 80), (180, 84))}
SLUG = {NOON: "othernoon"}
SIZE = {NOON: (200, 168)}
DOOR = {NOON: (24, 167)}
START = {NOON: (24, 159)}
DESC = {NOON: "You've got to shut your eyes. When you open them it's the Barrens. It's the middle of the day, and it's hot, and the grass is gold, and there's a bird singing. You stand there with your face turned up. It's a minute or two before you look down, and you see that you haven't got a shadow."}
G = "barrens/grass/"
UN = "under/ground/un_"
_bare = dict(edge=[], bits=[])
_PLAIN = [("br_umbrella_acacia", 8), ("br_golden_grass_tuft", 3), ("br_sandstone_boulders", 5), ("br_golden_grass_tuft", 3)]


def build(ring, grid, each):
    rays = {f"_ray{k}": room(poly(*[(158 + r * math.cos(a) * 1.0, 44 + r * math.sin(a) * .82) for r, a in ((9, 2 * math.pi * k / 12 - .10), (25, 2 * math.pi * k / 12 - .045), (25, 2 * math.pi * k / 12 + .045), (9, 2 * math.pi * k / 12 + .10))]), "blaze", **_bare) for k in range(12)}
    return {NOON: dict(
        seed=2101,
        rooms={"Out of the Dark": room(poly((10, 146), (20, 138), (36, 142), (40, 154), (32, 164), (14, 162)), "dark", edge=[("un_thorn_scrub", 3), ("un_sandstone_boulders", 5)]),
               "The Long Grass": room(poly((26, 104), (50, 94), (86, 98), (104, 112), (100, 132), (70, 140), (38, 134), (26, 120)), "gold", edge=_PLAIN), "_tall": room(lobes((64, 116, 24, 12)), "tall", **_bare),
               "The Shade": room(lobes((96, 66, 26, 19)), "gold", edge=[("br_baobab", 10), ("br_golden_grass_tuft", 3)]), "_shade": room(lobes((96, 66, 17, 12)), "stars", **_bare), "The Waterhole": room(lobes((36, 58, 20, 14)), "green", edge=[("br_green_oak", 8), ("br_agave_spike", 4), ("br_mossy_boulder", 6)]),
               "High Noon": room(lobes((158, 44, 32, 27)), "gold", edge=[("br_sandstone_spire", 8), ("br_golden_grass_tuft", 3), ("br_kodo_tusk_gate", 8)]), **rays, "_disc": room(lobes((158, 44, 11, 9)), "blaze", **_bare), "The Way Round": room(poly((132, 96), (150, 90), (166, 98), (164, 114), (144, 118), (130, 110)), "flowers", edge=_PLAIN)},
        links=[([(24, 154), (24, 166)], 13, "dark"), ([(32, 146), (42, 132)], 14, "dark"), ([(84, 104), (90, 82)], 14, "gold"), ([(74, 64), (52, 60)], 10, "gold"), ([(118, 70), (136, 56)], 14, "gold"), ([(100, 118), (134, 108)], 10, "gold")],
        pools=[(36, 58, 9, 5, 0), (146, 108, 3, 2, 0)], water=("moonglade/ground/mg_lake_mid", 1.1, "moonglade/ground/mg_lake_mid", .9), solid_pools=0.7,
        floors={"gold": (G + "savanna_dry_grass", 1.02), "tall": (G + "tall_dry_grass", 1.1), "flowers": (G + "grass_with_flowers", 1.1), "green": (G + "overgrown_brush", 1.1), "dark": (UN + "glass", 1.8), "stars": (UN + "stars", 1.8), "blaze": ("bone_country/ground/bn_sponge_gold", .72)},
        walls={"wall": ("barrens/grass/red_grass_mix", .35)},
        glows=[("gold", (255, 220, 130), 6.0, .24), ("tall", (255, 210, 110), 5.0, .16), ("green", (190, 255, 160), 5.0, .18), ("blaze", (255, 226, 130), 8.0, .3), ("stars", (90, 120, 240), 4.0, .2), ("dark", (90, 120, 230), 4.0, .16), ("flowers", (255, 226, 160), 5.0, .2)],
        dressing=[*each(9, ("br_umbrella_acacia", 56, 106), ("br_umbrella_acacia", 80, 122)), *each(5, ("br_termite_mound", 40, 118), ("br_raptor_nest", 88, 126)), *each(7, ("br_kodo_skeleton", 148, 100))],
        chests=[(24, 52), (94, 102), (160, 108)], bosses=[(121, 67, "Your Own Two Feet"), (158, 44, "The Sun, From Behind")], final="The Sun, From Behind", bits=[],
    )}


GR, HE, MI = "Grass Fire, Standing Up", "Heat Off the Ground", "Hart With No Shadow"
TRASH = {NOON: [(40, 128, (HE, GR, HE, GR)), (60, 104, (MI, HE, MI, HE)), (84, 130, (GR, GR, HE, GR)), (92, 90, (MI, MI, HE, MI)), (42, 66, (HE, MI, HE)), (126, 64, (GR, HE, GR, MI)), (146, 106, (MI, GR, MI, HE)), (150, 64, (GR, HE, GR, HE, GR))]}
SHADES = {NOON: 0.0}
