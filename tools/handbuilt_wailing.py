"""
Hand-built WAILING CAVERNS (240x220): Naralex's dream-warren in the Central Barrens. The Fang lords Anacondra 19, Cobrahn 20, Pythas 21 and
Serpentis 21; Kresh 20, Skum 21, Verdan 22 and Mutanus 24; three rares in the side caves; trash 16-22.

A river loop, as it always was: the water comes in at Skum's Gallery, runs down through Kresh's Pool and the great Serpentbloom Cavern, and out
past the door. The caves go right round and either way works. Naralex's Dream is in the middle and only opens off the Chamber of the Fang.
It had been thin tunnels between small caves; now the caves are the size the names deserve. Rebuilt 22 Dec 2026 on tools/cave_kit.py.

What you remember: the flowers. There are a few by the door and more in every cave as you go, and when you get to Naralex he's lying in a
field of them.

HARD CONTRACTS (world/portal_manager.py)
  portal (120,210) <-> Central Barrens (75,223); you arrive two north of it.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "Wailing Caverns"
REGION = "Central Barrens"
BAKED = "assets/tiles/wailing_caverns/baked"
PORTAL = (120, 210)
SLUG = {NAME: "wailing"}
DESC = {NAME: "A flooded cave system in the middle of the driest land there is, grown over with green. Naralex has been asleep in the heart of it for "
              "a long time, and the flowers from his dream have started coming up in the other rooms."}
EFFECTS = {}
DS, CG, SK, UD, GV = "desolace/ground/ds_", "caelora/ground/cs_", "sky/ground/", "underdark/materials/ud_", "glittervein/_materials/"
_quiet = dict(edge=[], bits=[])


def _ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


def _line(x0, y0, x1, y1, w=2.0):
    """A straight line on the floor, from one point to another."""
    far = math.hypot(x1 - x0, y1 - y0)
    dx, dy = (y1 - y0) / far * w / 2, -(x1 - x0) / far * w / 2
    return poly((x0 + dx, y0 + dy), (x1 + dx, y1 + dy), (x1 - dx, y1 - dy), (x0 - dx, y0 - dy))


WM, FE, MG = "wailing_caverns/materials/wc_", "feralas/ground/fe_", "moonglade/ground/mg_"
_GREEN = [("br_mossy_boulder", 5), ("st_ferns_big", 4), ("vot_reeds", 4), ("cs_glow_mushrooms", 4), ("st_moss_boulder", 5)]
_FANG = [("br_wc_serpent_shrine", 6), ("mg_thorn_barrier", 5), ("st_ferns_big", 4), ("br_mossy_boulder", 5)]
#: where the dream's come up: a few flowers by the door, more further in
_BLOOM = [(126, 194, 4, 3), (96, 150, 5, 4), (142, 164, 5, 4), (38, 128, 6, 5), (194, 122, 7, 5), (44, 68, 7, 5), (134, 30, 8, 5), (206, 50, 10, 7), (182, 66, 9, 6)]
PLANS = {
    NAME: dict(
        seed=1161, size=(240, 220), start=(120, 204),
        rooms={"Lushwater Maw": room(lobes((120, 198, 26, 14), (138, 188, 14, 11)), "floor", edge=_GREEN), "Serpentbloom Cavern": room(lobes((118, 152, 54, 25), (82, 164, 24, 16), (150, 166, 20, 14)), "floor", edge=_GREEN), "Cobrahn's Den": room(lobes((36, 132, 28, 20)), "floor", edge=_FANG), "Kresh's Pool": room(lobes((50, 76, 36, 24)), "floor", edge=_GREEN), "Skum's Gallery": room(lobes((112, 34, 34, 17), (140, 38, 22, 14)), "floor", edge=_GREEN),
               "Chamber of the Fang": room(lobes((196, 56, 38, 25), (176, 68, 16, 13)), "floor", edge=_FANG), "Pythas's Hollow": room(lobes((202, 118, 30, 21)), "floor", edge=_FANG), "Naralex's Dream": room(lobes((120, 96, 34, 21)), "dream", edge=[("mg_violet_tree", 7), ("cs_mote_bush", 3), ("sk_bellflowers", 3), ("ds_phacelia", 3)]), "The Hissing Hollow": room(lobes((56, 194, 18, 12)), "floor", edge=_GREEN), "The Dreamers' Nook": room(lobes((15, 100, 13, 11)), "dream", edge=[]), "The Spore Pit": room(lobes((200, 172, 20, 13)), "floor", edge=[("fe_giant_mushrooms", 5), ("cs_glow_mushrooms", 4), ("ud_shroom_small", 4)]),
               # the river
               "_r1": room(poly((108, 16), (120, 16), (116, 30), (104, 42), (86, 50), (72, 62), (60, 66), (52, 60), (70, 48), (88, 38), (102, 30)), "river", **_quiet), "_r2": room(lobes((52, 76, 20, 12)), "river", **_quiet), "_r3": room(poly((44, 84), (56, 84), (60, 104), (62, 126), (70, 142), (84, 148), (110, 152), (134, 150), (150, 156), (150, 166), (134, 162), (108, 164), (82, 160), (62, 152), (50, 134), (46, 108)), "river", **_quiet),
               "_r4": room(poly((106, 156), (118, 156), (114, 172), (108, 190), (106, 211), (94, 211), (98, 188), (102, 172)), "river", **_quiet), "_deep": room(lobes((52, 76, 11, 6)), "deep", **_quiet), **{f"_b{i}": room(lobes(b), "dream", **_quiet) for i, b in enumerate(_BLOOM)}, "_bed": room(lobes((120, 88, 9, 6)), "bright", **_quiet),
               "_c1": room(lobes((226, 196, 9, 7)), "floor", **_quiet), "_c2": room(lobes((14, 164, 9, 7)), "floor", **_quiet), "_c3": room(lobes((78, 12, 9, 7)), "floor", **_quiet), "_c4": room(lobes((228, 90, 8, 6)), "floor", **_quiet)},
        links=[([(124, 188), (122, 172)], 15, "floor"), ([(70, 156), (54, 144)], 13, "floor"), ([(38, 118), (44, 94)], 13, "floor"), ([(76, 62), (92, 42)], 14, "floor"), ([(156, 42), (172, 50)], 13, "floor"), ([(202, 76), (204, 102)], 13, "floor"), ([(186, 132), (162, 150)], 13, "floor"), ([(166, 74), (146, 88)], 11, "dream"), ([(72, 176), (62, 186)], 9, "floor"), ([(24, 118), (18, 106)], 8, "floor"), ([(166, 168), (186, 172)], 9, "floor"), ([(212, 180), (224, 194)], 6, "floor"), ([(24, 146), (16, 160)], 6, "floor"), ([(92, 26), (80, 14)], 6, "floor"), ([(220, 108), (227, 94)], 6, "floor")],
        solid_floors=("deep",), glows=[("dream", (200, 170, 255), 2.4, .20), ("bright", (220, 210, 255), 4.0, .36), ("river", (120, 210, 190), 1.6, .12)],
        floors={"floor": (WM + "cavern_floor", 1.02), "river": (MG + "shallows_stone", .92), "deep": (FE + "sea_mid", .72), "dream": (FE + "dream_flowers", .74), "bright": (MG + "star_flowers", 1.05)}, walls={"wall": (WM + "cavern_wall", .72)}, cfg=dict(ao=0.40, lip_col=(0.50, 0.62, 0.42), deep_dark=0.40, foam_col=(190, 225, 210)),
        bosses=[(124, 142, "Lady Anacondra"), (32, 130, "Lord Cobrahn"), (74, 84, "Kresh"), (208, 116, "Lord Pythas"), (130, 38, "Skum"), (184, 54, "Lord Serpentis"), (212, 58, "Verdan the Everliving"), (120, 102, "Mutanus the Devourer"), (54, 194, "Old Hissfang"), (14, 99, "Drowsyroot the Dreamer"), (200, 172, "Sporeback the Bloated")], final="Mutanus the Devourer",
        dressing=[("br_wc_serpent_shrine", 124, 132, 9, "core"), ("br_wc_serpent_shrine", 30, 118, 9, "core"), ("br_wc_serpent_shrine", 210, 103, 9, "core"), ("grotto_serpent_skeleton", 198, 66, 9, "core"), ("fe_giant_mushrooms", 200, 162, 8, "core"), *_ring("mg_moonstone", 6, 120, 90, 20, 13, (0, 60, 120, 180, 240, 300)), ("cs_great_tree", 120, 82, 12, "core"), ("si_rug_cushions", 120, 89, 5, False), ("st_ferns_big", 144, 186, 5, "core"),
                  *[(n, x, y, h, "wall") for n, x, y, h in (("mg_lily_cluster", 46, 74, 3), ("mg_lily_cluster", 58, 79, 3), ("mg_reed_bed", 98, 158, 4), ("mg_lily_cluster", 124, 156, 3), ("mg_reed_bed", 64, 138, 4))]],
        bits=[("sk_wind_tuft", 1), ("cs_glow_mushrooms", 2)]),
}

CHESTS = [(226, 196), (14, 164), (78, 12), (228, 90), (117, 43), (60, 82), (232, 55), (32, 92), (152, 93), (88, 94)]
PACKS = [        # (level, [(x, y, who[, a level of their own])])
        (16, [(121, 194, "Deviate Broodling"), (120, 194, "Deviate Python"), (121, 192, "Deviate Broodling"), (121, 196, "Deviate Python")]),
        (17, [(105, 136, "Deviate Python"), (104, 136, "Deviate Broodling", 18), (105, 134, "Deviate Python"), (105, 138, "Deviate Broodling")]),
        (18, [(137, 138, "Deviate Lasher"), (136, 138, "Deviate Raptor", 19), (137, 136, "Deviate Broodling"), (137, 140, "Fang Initiate", 19)]),
        (18, [(82, 145, "Deviate Python"), (80, 145, "Deviate Broodling")]),
        (20, [(158, 146, "Deviate Raptor"), (158, 144, "Dreadfang"), (160, 146, "Deviate Raptor"), (156, 145, "Deviate Ooze", 21)]),
        (19, [(39, 112, "Druid of the Fang"), (37, 112, "Dreadfang"), (39, 114, "Deviate Ravager", 20), (41, 113, "Druid of the Fang")]),
        (20, [(200, 105, "Fang Initiate", 21), (200, 103, "Deviate Ooze"), (200, 107, "Deviate Crocolisk"), (201, 105, "Druid of the Fang", 21)]),
        (21, [(184, 120, "Deviate Raptor"), (182, 120, "Dreadfang"), (184, 118, "Druid of the Fang")]),
        (19, [(20, 130, "Dreadfang"), (18, 130, "Deviate Shambler"), (20, 132, "Druid of the Fang", 20)]),
        (19, [(53, 132, "Fang Initiate"), (51, 132, "Fang Initiate", 20), (53, 130, "Deviate Lasher")]),
        (19, [(18, 108, "Deviate Viper"), (16, 108, "Deviate Adder"), (18, 110, "Deviate Shambler", 20), (20, 109, "Nightmare Wisp", 20)]),
        (21, [(203, 128, "Deviate Ravager"), (203, 126, "Deviate Ravager"), (203, 130, "Druid of the Fang")]),
        (20, [(75, 59, "Fang Initiate"), (75, 57, "Deviate Crocolisk"), (75, 61, "Deviate Ooze", 19), (76, 59, "Druid of the Fang")]),
        (20, [(190, 40, "Deviate Ravager", 22), (190, 38, "Druid of the Fang", 21), (190, 42, "Deviate Shambler"), (191, 40, "Deviate Lasher")]),
        (21, [(162, 45, "Nightmare Wisp"), (161, 45, "Druid of the Fang", 22), (162, 43, "Fang Initiate"), (162, 47, "Fang Initiate", 22)]),
        (21, [(212, 45, "Fang Initiate"), (211, 45, "Druid of the Fang"), (212, 43, "Druid of the Fang", 22), (212, 47, "Deviate Shambler", 22)]),
        (20, [(47, 62, "Deviate Crocolisk", 19), (45, 62, "Deviate Ooze"), (47, 60, "Deviate Lasher")]),
        (21, [(174, 64, "Nightmare Wisp"), (173, 64, "Fang Initiate", 22), (174, 62, "Dreadfang"), (174, 66, "Nightmare Wisp")]),
        (20, [(24, 70, "Druid of the Fang"), (24, 72, "Deviate Faerie Dragon"), (26, 70, "Deviate Ravager")]),
        (21, [(205, 71, "Nightmare Wisp", 22), (205, 69, "Druid of the Fang"), (207, 71, "Deviate Lasher"), (203, 70, "Fang Initiate")]),
        (22, [(109, 86, "Deviate Shambler"), (107, 86, "Nightmare Wisp"), (109, 87, "Deviate Faerie Dragon"), (111, 86, "Nightmare Wisp")]),
        (20, [(103, 26, "Nightmare Wisp", 21), (101, 26, "Deviate Lasher"), (103, 25, "Nightmare Wisp"), (105, 26, "Fang Initiate")]),
        (20, [(142, 33, "Fang Initiate"), (141, 33, "Deviate Raptor", 21), (142, 31, "Deviate Raptor"), (142, 35, "Druid of the Fang")]),
        (20, [(92, 45, "Deviate Faerie Dragon", 21), (91, 45, "Deviate Ravager", 21), (92, 43, "Deviate Shambler"), (92, 47, "Deviate Raptor")]),
        (22, [(131, 86, "Nightmare Wisp"), (130, 86, "Deviate Shambler"), (131, 84, "Nightmare Wisp"), (131, 88, "Deviate Faerie Dragon")]),
        (22, [(106, 107, "Nightmare Wisp"), (105, 107, "Deviate Crocolisk"), (106, 105, "Nightmare Wisp"), (106, 109, "Deviate Python")]),
]
PLANS[NAME].update(region=REGION, slug=SLUG[NAME], baked=BAKED, desc=DESC[NAME], effects=EFFECTS, packs=PACKS, chests=CHESTS, fixed_spawns=True,
                   door=PORTAL, size=(240, 220))
KIT = CaveKit("wailing", PLANS)
SKIPPED = KIT.E.SKIPPED


def build(name=NAME):
    return KIT.build(name)


def generate_wailing_caverns():
    return KIT.generate(NAME)


if __name__ == "__main__":
    z = generate_wailing_caverns()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED])
