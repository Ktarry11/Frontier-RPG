"""
Hand-built: Full Fathom Five's mythic wing (docs/mythic_design.md, 26 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE SEA-CHANGE (188x176). Behind the Lamp Room. It's where the sea turned first, and where it hasn't finished. Everything that ever went to the bottom is in here, and it's turned into something better: eyes to pearls, and ribs to coral.
    The Ladder's End    The Counting-House (pearls)    The Whirl (1 the Whirl, Let Go)    The Drowned Chapel (off to the side)    The Coral Ribs    The Sea-Change (2 Something Rich and Strange)
"""
import math

from tools.cave_kit import lobes, poly, rect, room

CHANGE = "Full Fathom Five: The Sea-Change"
FLOORS = (CHANGE,)
OUTSIDE = {"Full Fathom Five": ("Full Fathom Five", (16, 82), (18, 90))}
SLUG = {CHANGE: "seachange"}
SIZE = {CHANGE: (188, 176)}
DOOR = {CHANGE: (158, 175)}
START = {CHANGE: (158, 167)}
DESC = {CHANGE: "It's the deepest that there is. It ought to be dark. There's a light coming out of the floor, and it's rose, and it's gold, and it's green, and it keeps on changing its mind. There was a ship here once. You can see just where it was, because everything that it was made of has turned into something else."}
PT = "petrified/ground/pt_"
_bare = dict(edge=[], bits=[])
_PEARL = [("pt_clam", 4), ("pt_cluster_white", 4), ("pt_splash", 4)]
_REEF = [("pt_fan_rose", 6), ("pt_barrel_amber", 5), ("pt_fan_amethyst", 6), ("pt_tubes_carnelian", 5), ("pt_glass_blue", 5)]


def build(ring, grid, each):
    def arc(r, a, b, w):                                 # one arm of the whirl
        pts = [(40 + r * 1.15 * math.cos(math.radians(t)), 116 + r * math.sin(math.radians(t))) for t in range(a, b + 1, 15)]
        inn = [(40 + (r - w) * 1.15 * math.cos(math.radians(t)), 116 + (r - w) * math.sin(math.radians(t))) for t in range(b, a - 1, -15)]
        return room(poly(*pts, *inn), "foam", **_bare)
    def swirl(turn, floor):                              # one color going out from the middle, and round
        out, back = [], []
        for i in range(11):
            t, r, w = math.radians(turn + i * 15), 5 + i * 2.2, 4 + i * 0.75
            out.append((117 + (r + w) * 1.6 * math.cos(t), 36 + (r + w) * .72 * math.sin(t)))
            back.append((117 + r * 1.6 * math.cos(t), 36 + r * .72 * math.sin(t)))
        return room(poly(*out, *back[::-1]), floor, **_bare)
    return {CHANGE: dict(
        seed=1701,
        rooms={"The Ladder's End": room(lobes((158, 156, 19, 13)), "blue", edge=_PEARL), "The Counting-House": room(rect(84, 136, 126, 164, 4), "foam", edge=_PEARL), "_coins": room(lobes((105, 150, 13, 8)), "amber", **_bare),
               "The Whirl": room(lobes((40, 116, 30, 25)), "crest", edge=[("pt_splash", 4), ("pt_glass_blue", 5)]), "_arm_a": arc(22, 0, 120, 3), "_arm_b": arc(18, 150, 285, 3), "_arm_c": arc(12, 300, 435, 3), "_mid": room(lobes((40, 116, 6, 5)), "black", **_bare),
               "The Drowned Chapel": room(poly((112, 96), (140, 92), (150, 104), (142, 118), (116, 118)), "blue", edge=[("pt_statue", 6), ("pt_obelisk", 6)]), "The Coral Ribs": room(poly((26, 62), (54, 54), (64, 66), (56, 82), (30, 82)), "rose", edge=[("pt_ribs", 7), ("pt_fan_rose", 5)]),
               "The Sea-Change": room(poly((62, 26), (92, 10), (146, 10), (170, 28), (166, 50), (134, 64), (86, 62), (64, 48)), "rose", edge=_REEF), "_arm1": swirl(0, "red"), "_arm2": swirl(90, "amber"), "_arm3": swirl(180, "violet"), "_arm4": swirl(270, "green"), "_pearl": room(lobes((117, 36, 7, 5)), "foam", **_bare)},
        links=[([(158, 160), (158, 172)], 13, "blue"), ([(144, 154), (120, 150)], 13, "blue"), ([(90, 146), (72, 134), (60, 124)], 13, "crest"), ([(112, 140), (124, 114)], 9, "blue"), ([(42, 96), (42, 76)], 13, "crest"), ([(56, 66), (66, 50), (76, 40)], 13, "rose")],
        pools=[(98, 158, 5, 3, 0), (76, 50, 5, 3, 0), (158, 48, 5, 3, 0)], water=("moonglade/ground/mg_lake_mid", 1.0, "moonglade/ground/mg_lake_mid", .8), solid_pools=0.6,
        floors={"blue": (PT + "trough", .9), "crest": (PT + "crest", .95), "foam": (PT + "foam", .85), "black": (PT + "deep", 1.2), "amber": (PT + "coral_amber", .95), "rose": (PT + "coral_rose", .88), "red": (PT + "coral_red", .9), "violet": (PT + "trough", 1.1), "green": (PT + "shallow", 1.0)}, walls={"wall": (PT + "wall_jet", .6)},
        glows=[("rose", (255, 150, 190), 5.0, .22), ("red", (255, 120, 80), 4.0, .2), ("amber", (255, 210, 110), 5.0, .26), ("violet", (170, 140, 255), 5.0, .24), ("green", (110, 255, 210), 4.0, .2), ("foam", (230, 242, 255), 4.0, .18), ("blue", (90, 150, 255), 4.0, .2), ("crest", (110, 170, 255), 4.0, .18)],
        dressing=[*each(4, ("bs_chart_table", 105, 142), ("bs_treasure_open", 98, 150), ("bs_treasure_open", 112, 152), ("bs_sea_chest", 105, 158)), *each(6, ("pt_figurehead", 128, 100), ("pt_clam", 134, 112)), *each(8, ("pt_ribs", 36, 64), ("pt_ribs", 50, 62), ("pt_spine", 44, 80)),
                  *each(9, ("pt_ship_elf", 34, 100)), *each(8, ("pt_coral_arch", 117, 20)), *each(5, ("pt_clam", 104, 24), ("pt_clam", 130, 24)), *ring(("pt_glass_blue", "pt_tubes_carnelian"), 5, 117, 38, 40, 22, (20, 65, 115, 160))],
        chests=[(144, 100), (88, 160), (158, 30)], bosses=[(40, 118, "The Whirl, Let Go"), (117, 40, "Something Rich and Strange")], final="Something Rich and Strange", bits=[],
    )}


PE, RI, GL = "Eyes to Pearls", "Rib That's Coral Now", "Sea-Glass, Broken Once"
TRASH = {CHANGE: [(134, 150, (PE, GL, PE, GL)), (104, 144, (PE, PE, RI, PE)), (72, 134, (GL, RI, GL, PE)), (128, 108, (RI, PE, RI)), (42, 86, (RI, GL, RI, GL)), (44, 66, (RI, RI, PE, RI)), (70, 44, (GL, PE, GL, RI, PE)), (98, 52, (RI, GL, PE, RI))]}
SHADES = {CHANGE: 0.12}
