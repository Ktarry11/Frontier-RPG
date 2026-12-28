"""
Hand-built: the mythic wings of the five countries behind Stenhald's North Door (docs/mythic_design.md, 28 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE BOWLS (188x176), The Rain-Wives' Hall. Every rain has something in it, and they didn't always want to hear. The ones they didn't like got put down here, a bowl to each.
    The Landing    five bowls, lip to lip (1 The Bowl That Was Never Emptied)    The Great Bowl (2 The Rain She Asked For)
THE WINNERS' ROOM (180x168), The Losers' Hall. It's a very grand room, and nobody's ever used it. You can't sit in there. There's nobody to sit with.
    The Red Carpet    The Cups on the Left, and on the Right    The Podium (1 The Man Who Does the Cups)    The Big Chair (2 Everybody Who Was Ever Right)
THE BACK OF HIS MIND (184x172), Behind the Face. The king was four hundred feet tall, and he'd still go into a room and forget why.
    The Passage    It Was on the Left, and It Was on the Right    The Tip of His Tongue (1 The Name That He Nearly Had)    The Back of His Mind (2 What He Came In Here For)
INSIDE THE BIG ONE (172x186), The Jar House. There's one jar that they've never put on a shelf. It's too big. You can walk about in it.
    The Shoulder    The Neck (1 The Cork)    The Glass (2 The Bolt That Was Too Good to Use)
THE KIT STORE (196x170), The Sunk Muster. They'd ordered for two thousand. It's all here, and it's all still got the string on.
    The Counter    The Left Rank    The Right Rank    The Boots (1 The Quartermaster, Who's Got Your Size)    The Parade (2 The Army That Never Turned Up)
"""
import numpy as np

from tools.cave_kit import contours, heaps, lobes, petals, poly, rect, room
from tools.handbuilt_home_kvernfoss_deeps import _box, _cog

BOWLS, CUPS = "The Rain-Wives' Hall: The Bowls", "The Losers' Hall: The Winners' Room"
MIND, JAR, KITS = "Behind the Face: The Back of His Mind", "The Jar House: Inside the Big One", "The Sunk Muster: The Kit Store"
FLOORS = (BOWLS, CUPS, MIND, JAR, KITS)
OUTSIDE = {
    "The Rain-Wives' Hall": ("The Rain-Wives' Hall", (22, 131), (22, 136)),
    "The Losers' Hall": ("The Losers' Hall", (139, 95), (139, 100)),
    "Behind the Face": ("Behind the Face", (128, 28), (128, 33)),
    "The Jar House": ("The Jar House", (154, 137), (154, 142)),
    "The Sunk Muster": ("The Sunk Muster", (36, 76), (36, 81)),
}
SLUG = {BOWLS: "rainbowls", CUPS: "winnersroom", MIND: "backofmind", JAR: "bigjar", KITS: "kitstore"}
SIZE = {BOWLS: (188, 176), CUPS: (180, 168), MIND: (184, 172), JAR: (172, 186), KITS: (196, 170)}
DOOR = {BOWLS: (94, 175), CUPS: (90, 167), MIND: (92, 171), JAR: (86, 3), KITS: (98, 169)}
START = {BOWLS: (94, 167), CUPS: (90, 159), MIND: (92, 163), JAR: (86, 11), KITS: (98, 161)}
DESC = {
    BOWLS: "There's a bowl, and it's as wide as a pond, and it's full to the lip. There's another past it, and there's another. They've each got a cloth folded beside them, with something sewn on it. One of them says 'Tuesday,' and the one next to it says 'His mother's.' The water's not still in any of them. It's trembling, and if you bend down close then it's nearly a word.",
    CUPS: "It's lit up as if somebody were expected. There's a red carpet, and there are cups down both sides, taller than you are, and you can see your face going by in every one. There's one chair. It's very soft, and there's no mark on it. There's a man up at the far end with a cloth, and he hasn't looked round, because nobody's ever come in.",
    MIND: "It's dim, and it's gray, and it goes in and out of itself. You come round a corner, and there's a spoon on the floor, as big as a cart, and it's looking at you as if you'd know what it was for. You go on. There's half of a tune. You had a reason for coming in here, and it was quite a good one, and you had it a minute ago.",
    JAR: "You're standing on glass, and it curves up on either side of you until you can't see it, only the shine. It's very quiet. There's a label, on the outside, and the writing's back to front. It says 'BEST,' and under that it says 'DO NOT.' All of your hair's standing up. A long way down at the bottom there's something bright, and it's pacing.",
    KITS: "It's shelves, and it's all been squared off. There are two thousand helmets, and there are two thousand belts, and there are four thousand boots with the laces done up in a bow. They've been in the bog for four hundred years, and they're as good as new. There's a counter with a bell on it. You don't touch the bell, and it rings.",
}
TH = "thunvald/th_"
_bare = dict(edge=[], bits=[])
_WET = [("th_orchid_boulder", 6), ("th_runestone", 6)]
_GRAND = [("th_war_banner", 8), ("th_worn_statue", 8)]
_KIT = [("th_shield_rack", 7), ("vot_crate_stack", 5), ("dh_barrels", 4)]
_POTS = [(94, 128, 21, 15), (48, 112, 19, 14), (140, 112, 19, 14), (36, 70, 18, 14), (152, 70, 18, 14)]


def _pot(i, x, y, rx, ry, lip, inside):
    return contours(f"pot{i}", [(x, y, rx, ry)], [("rim", .98), ("glaze", .90), ("rim", .66), *[(k, f) for k, f in zip(inside, (.60, .44, .28))]], .02, i + 2)


def build(ring, grid, each):
    P = {}
    # ============================================================================================ THE BOWLS
    P[BOWLS] = dict(
        seed=2601,
        rooms={"The Landing": room(lobes((94, 160, 14, 9)), "moss", edge=_WET), "The First Bowl": room(lobes(_POTS[0]), "rim", edge=[]), "Tuesday's": room(lobes(_POTS[1]), "rim", edge=[]), "His Mother's": room(lobes(_POTS[2]), "rim", edge=[]), "The One That Hummed": room(lobes(_POTS[3]), "rim", edge=[]), "The Cracked One": room(lobes(_POTS[4]), "rim", edge=[]),
               "The Great Bowl": room(lobes((94, 46, 42, 30)), "rim", edge=_WET)},
        links=[([(94, 160), (94, 174)], 12, "moss"), ([(94, 156), (94, 138)], 13, "moss"), ([(82, 124), (60, 116)], 11, "moss"), ([(106, 124), (128, 116)], 11, "moss"), ([(44, 104), (38, 80)], 11, "moss"), ([(144, 104), (150, 80)], 11, "moss"), ([(94, 120), (94, 70)], 13, "moss")],
        pools=[], water=(TH + "falling_water", .9, TH + "river_stones", .8),
        floors={"moss": (TH + "root_moss", .96), "rim": (TH + "marble_sand", .98), "glaze": (TH + "glacier_ice", .80), "wet": (TH + "falling_water", .92), "deep": (TH + "falling_water", .62), "red": (TH + "red_clay", .92), "gold": (TH + "gold_grass", 1.05), "ink": (TH + "basalt", 1.0), "leaf": (TH + "jungle_floor", 1.0), "sky": (TH + "glacier_ice", 1.08)}, walls={"wall": (TH + "root_moss", .42)},
        floor_shapes={k: v for i, (b, inside) in enumerate(zip(_POTS, (("wet", "deep", "wet"), ("leaf", "wet", "leaf"), ("red", "gold", "red"), ("gold", "wet", "deep"), ("ink", "deep", "sky")))) for k, v in _pot(i, *b, None, inside).items()}
                     | contours("great", [(94, 46, 42, 30)], [("rim", .97), ("glaze", .91), ("rim", .78), ("wet", .74), ("sky", .62), ("wet", .56), ("sky", .44), ("deep", .38), ("sky", .22), ("deep", .16)], .015, 9) | {"crack": ("deep", lambda x, y: np.minimum(.7 - np.abs(x - 152 - 3 * np.sin(y * .5) - (y - 70) * .4), 14 - np.abs(y - 70)))},
        glows=[("rim", (150, 220, 255), 5.0, .12), ("moss", (120, 200, 190), 4.0, .06)],
        dressing=[*each(6, ("th_crystal_torch", 82, 158), ("th_crystal_torch", 106, 158), ("th_crystal_torch", 62, 60), ("th_crystal_torch", 126, 60)), *each(8, ("th_root_tree", 58, 34), ("th_root_tree", 130, 34))],
        chests=[(28, 66), (160, 66), (94, 22)], bosses=[(94, 94, "The Bowl That Was Never Emptied"), (94, 46, "The Rain She Asked For")], final="The Rain She Asked For", bits=[],
        effects=dict(particles={"sprites": ["p_mote"], "count": 34, "size": 0.18, "fall": -20, "wind": 0, "sway": 4, "spin": 0}),
    )
    # ============================================================================================ THE WINNERS' ROOM
    P[CUPS] = dict(
        seed=2602,
        rooms={"The Red Carpet": room(rect(76, 134, 104, 164, 4), "marble", edge=_GRAND), "The Cups on the Left": room(poly((14, 70), (40, 66), (62, 76), (64, 116), (44, 126), (16, 120)), "marble", edge=_GRAND), "The Cups on the Right": room(poly((116, 76), (140, 66), (166, 70), (164, 120), (136, 126), (114, 116)), "marble", edge=_GRAND),
               "The Podium": room(rect(72, 78, 108, 116, 6), "marble", edge=[]), "The Big Chair": room(poly((56, 14), (124, 14), (138, 30), (132, 50), (104, 58), (76, 58), (48, 50), (42, 30)), "marble", edge=_GRAND)},
        links=[([(90, 156), (90, 166)], 12, "marble"), ([(90, 140), (90, 108)], 13, "marble"), ([(56, 98), (78, 98)], 11, "marble"), ([(102, 98), (124, 98)], 11, "marble"), ([(90, 84), (90, 50)], 13, "marble")],
        pools=[], water=(TH + "marble_sand", .8, TH + "marble_sand", .7),
        floors={"marble": (TH + "veined_stone", 1.02), "red": (TH + "red_clay", 1.06), "gold": (TH + "gold_grass", 1.26), "cup": (TH + "cracked_clay", 1.34), "blue": (TH + "glacier_ice", .84), "white": (TH + "marble_sand", 1.12), "dark": (TH + "basalt", .92)}, walls={"wall": (TH + "veined_stone", .56)},
        floor_shapes={"trim": ("gold", _box(90, 104, 5.4, 58)), "carpet": ("red", _box(90, 104, 4.6, 58)), "s1": ("gold", _box(90, 89, 15, 9.4)), "s1i": ("white", _box(90, 89, 14, 8.4)), "s2": ("gold", _box(90, 89, 9, 6)), "s2i": ("red", _box(90, 89, 8.2, 5.2)),
                      **{f"cup{i}": ("gold", _cog(x, y, 6.4, 10, .7, 0, .8)) for i, (x, y) in enumerate(((28, 82), (46, 88), (28, 104), (46, 110), (134, 88), (152, 82), (134, 110), (152, 104)))}, **{f"cupi{i}": ("dark", _cog(x, y, 4.0, 1, 0, 0, .8)) for i, (x, y) in enumerate(((28, 82), (46, 88), (28, 104), (46, 110), (134, 88), (152, 82), (134, 110), (152, 104)))},
                      **petals("laurel", 90, 36, 36, 18, [("gold", 1.0), ("marble", .88), ("red", .74), ("gold", .52), ("red", .46), ("white", .24)], 20, .07)},
        glows=[("marble", (255, 226, 160), 5.0, .08)],
        dressing=[*each(6, ("th_crystal_torch", 80, 140), ("th_crystal_torch", 100, 140), ("th_crystal_torch", 74, 82), ("th_crystal_torch", 106, 82), ("th_crystal_torch", 60, 24), ("th_crystal_torch", 120, 24)), *each(8, ("th_gong", 22, 94), ("th_gong", 158, 94))],
        chests=[(54, 118), (126, 118), (48, 40)], bosses=[(90, 88, "The Man Who Does the Cups"), (90, 34, "Everybody Who Was Ever Right")], final="Everybody Who Was Ever Right", bits=[],
    )
    # ============================================================================================ THE BACK OF HIS MIND
    P[MIND] = dict(
        seed=2603,
        rooms={"The Passage": room(lobes((92, 150, 13, 13)), "pale", edge=[]), "It Was on the Left": room(lobes((40, 118, 20, 14), (24, 100, 12, 12), (54, 104, 11, 10)), "pale", edge=[("th_worn_statue", 7)]), "It Was on the Right": room(lobes((144, 118, 20, 14), (160, 100, 12, 12), (130, 104, 11, 10)), "pale", edge=[("th_worn_statue", 7)]),
               "The Tip of His Tongue": room(lobes((92, 100, 18, 13)), "pink", edge=[]), "The Back of His Mind": room(lobes((92, 42, 34, 24), (62, 34, 18, 17), (122, 34, 18, 17), (74, 56, 16, 12), (110, 56, 16, 12)), "pale", edge=[("th_worn_statue", 7)])},
        links=[([(92, 150), (92, 170)], 12, "pale"), ([(82, 148), (56, 126)], 11, "pale"), ([(102, 148), (128, 126)], 11, "pale"), ([(92, 142), (92, 108)], 13, "pale"), ([(92, 94), (92, 58)], 13, "pink")],
        pools=[], water=(TH + "marble_sand", .8, TH + "marble_sand", .7),
        floors={"pale": (TH + "carved_sand", .78), "fold": (TH + "carved_sand", .54), "pink": (TH + "red_clay", .86), "blue": (TH + "glacier_ice", .82), "gold": (TH + "gold_grass", 1.12), "spark": (TH + "marble_sand", 1.22), "ink": (TH + "basalt", .8)}, walls={"wall": (TH + "carved_sand", .40)},
        floor_shapes={**{f"fold{i}": ("fold", (lambda a, b, s: lambda x, y: .75 - np.abs(np.sin((x - 92) * a + 1.7 * np.sin((y + s) * .19)) * 5.2 + (((y + s) % 11.5) - 5.75)) + np.where(np.hypot((x - 92) / 14, (y - 42) / 11) < 1, -9, 0))(.13, 0, i * 5.75)) for i in range(2)}, **contours("think", [(92, 42, 14, 11)], [("blue", 1.0), ("pale", .84), ("blue", .60), ("spark", .40), ("blue", .24)], .08, 6),
                      "spoon_b": ("gold", lambda x, y: 1 - np.sqrt(((x - 34) / 6) ** 2 + ((y - 118) / 4) ** 2)), "spoon_h": ("gold", _box(46, 114, 8, .9, -.3)), "key_r": ("gold", lambda x, y: np.minimum(4.2 - np.hypot(x - 152, y - 110), np.hypot(x - 152, y - 110) - 2.4)), "key_s": ("gold", _box(142, 117, 8, .8, -.6)), "key_t": ("gold", _box(136, 119, 1, 2.4, -.6))},
        glows=[("pale", (190, 190, 255), 5.0, .08), ("pink", (255, 160, 160), 5.0, .12)],
        dressing=[*each(6, ("th_crystal_torch", 84, 156), ("th_crystal_torch", 100, 156), ("th_crystal_torch", 66, 46), ("th_crystal_torch", 118, 46)), *each(8, ("th_barrel_and_mug", 24, 96), ("th_giant_cart", 162, 96), ("th_war_banner", 56, 26), ("th_beehive", 128, 28))],
        chests=[(54, 100), (130, 100), (92, 22)], bosses=[(92, 98, "The Name That He Nearly Had"), (92, 42, "What He Came In Here For")], final="What He Came In Here For", bits=[],
    )
    # ============================================================================================ INSIDE THE BIG ONE
    P[JAR] = dict(
        seed=2604, cfg=dict(ao=.24, depth=.44, deep_dark=.60, lip=10),
        rooms={"The Shoulder": room(poly((50, 14), (122, 14), (128, 24), (116, 34), (56, 34), (44, 24)), "glass", edge=[("th_chain_bollard", 5)]), "The Neck": room(rect(70, 40, 102, 82, 3), "glass", edge=[]), "The Glass": room(poly((70, 88), (102, 88), (132, 102), (146, 126), (138, 154), (114, 170), (58, 170), (34, 154), (26, 126), (40, 102)), "glass", edge=[])},
        links=[([(86, 24), (86, 2)], 12, "glass"), ([(86, 28), (86, 46)], 13, "glass"), ([(86, 76), (86, 98)], 14, "glass")],
        pools=[], water=(TH + "glacier_ice", 1.0, TH + "glacier_ice", .8),
        floors={"glass": (TH + "glacier_ice", .82), "shine": (TH + "glacier_ice", 1.14), "cork": (TH + "carved_sand", .84), "corkd": (TH + "carved_sand", .60), "iron": (TH + "iron_plates", 1.14), "hot": (TH + "marble_sand", 1.24), "gold": (TH + "gold_grass", 1.28), "burn": (TH + "basalt", .92), "label": (TH + "cracked_clay", 1.10)}, walls={"wall": (TH + "glacier_ice", .46)},
        floor_shapes={**{f"thread{i}": ("iron", _box(86, 46 + i * 9, 15.4, .9, -.05)) for i in range(5)}, "cork": ("cork", _cog(86, 69, 12, 1, 0, 0, .74)), "cork_i": ("corkd", _cog(86, 69, 8.6, 7, .9, 0, .74)), "cork_ii": ("cork", _cog(86, 69, 5, 1, 0, 0, .74)),
                      **{f"shine{i}": ("shine", (lambda r, o: lambda x, y: np.minimum(1.3 - np.abs(np.hypot((x - 86) / 1.35, y - 130) - r), np.minimum(76 - x - o, 134 - y)))(r, o)) for i, (r, o) in enumerate(((37, 0), (33, 8)))},
                      **contours("scorch", [(86, 132, 24, 17)], [("burn", 1.02), ("glass", .92), ("gold", .72), ("burn", .64), ("hot", .44), ("gold", .22)], .14, 11, jag=.5), **{f"fork{i}": ("gold", (lambda a: lambda x, y: np.minimum(.9 - np.abs(-(x - 86) * np.sin(a) + (y - 132) * np.cos(a) + 2.6 * np.sin(((x - 86) * np.cos(a) + (y - 132) * np.sin(a)) * .45)), np.minimum((x - 86) * np.cos(a) + (y - 132) * np.sin(a) - 12, 40 - ((x - 86) * np.cos(a) + (y - 132) * np.sin(a)))))(np.radians(a))) for i, a in enumerate((18, 66, 118, 164, 214, 326))}},
        glows=[("glass", (160, 210, 255), 6.0, .16)],
        dressing=[*each(6, ("th_crystal_torch", 60, 24), ("th_crystal_torch", 112, 24)), *each(9, ("th_chain_link", 50, 150), ("th_chain_link", 122, 150))],
        chests=[(50, 28), (122, 28), (86, 162)], bosses=[(86, 70, "The Cork"), (86, 132, "The Bolt That Was Too Good to Use")], final="The Bolt That Was Too Good to Use", bits=[],
    )
    # ============================================================================================ THE KIT STORE
    P[KITS] = dict(
        seed=2605,
        rooms={"The Counter": room(rect(78, 138, 118, 166, 4), "plank", edge=_KIT), "The Left Rank": room(rect(10, 70, 72, 122, 4), "plank", edge=_KIT), "The Right Rank": room(rect(124, 70, 186, 122, 4), "plank", edge=_KIT), "The Boots": room(rect(82, 82, 114, 118, 3), "plank", edge=[]), "The Parade": room(rect(30, 12, 166, 60, 6), "peat", edge=[("th_war_banner", 8), ("th_shield_rack", 7)])},
        links=[([(98, 156), (98, 168)], 12, "plank"), ([(98, 144), (98, 110)], 13, "plank"), ([(84, 104), (62, 104)], 11, "plank"), ([(112, 104), (134, 104)], 11, "plank"), ([(98, 90), (98, 50)], 13, "peat")],
        pools=[], water=(TH + "peat_bog", .9, TH + "peat_bog", .7),
        floors={"plank": (TH + "tarred_planks", 1.12), "peat": (TH + "peat_bog", 1.12), "chalk": (TH + "marble_sand", 1.08), "iron": (TH + "iron_plates", 1.18), "red": (TH + "red_clay", 1.02), "dark": (TH + "tarred_planks", .62), "brass": (TH + "gold_grass", 1.12), "string": (TH + "carved_sand", 1.12)}, walls={"wall": (TH + "tarred_planks", .54)},
        floor_shapes={"counter": ("dark", _box(98, 146, 15, 2.2)), "bell": ("brass", _cog(108, 146, 1.7, 1, 0)), **{f"crate{s}{i}{j}": ("dark", _box(x0 + i * 13, 80 + j * 15, 4.8, 3.8)) for s, x0 in (("l", 22), ("r", 135)) for i in range(4) for j in range(3)}, **{f"tie{s}{i}{j}": ("string", _box(x0 + i * 13, 80 + j * 15, 4.8, .4)) for s, x0 in (("l", 22), ("r", 135)) for i in range(4) for j in range(3)}, **{f"tye{s}{i}{j}": ("string", _box(x0 + i * 13, 80 + j * 15, .4, 3.8)) for s, x0 in (("l", 22), ("r", 135)) for i in range(4) for j in range(3)},
                      **{f"file{i}{j}": ("chalk", _box(40 + i * 9.7, 20 + j * 8, 1.5, .8)) for i in range(13) for j in range(5) if abs(i - 6) > 1 or j == 4}, **{f"pace{j}": ("chalk", _box(98, 14 + j * 44, 62, .4)) for j in range(2)}, **petals("badge", 98, 34, 13, 11, [("brass", 1.0), ("iron", .80), ("red", .52), ("brass", .26)], 8, .10)},
        glows=[("peat", (200, 210, 160), 4.0, .06), ("plank", (255, 200, 140), 4.0, .05)],
        dressing=[*each(6, ("th_crystal_torch", 82, 142), ("th_crystal_torch", 114, 142), ("th_crystal_torch", 84, 86), ("th_crystal_torch", 112, 86), ("th_crystal_torch", 36, 18), ("th_crystal_torch", 160, 18))],
        chests=[(16, 116), (180, 116), (36, 52)], bosses=[(98, 92, "The Quartermaster, Who's Got Your Size"), (98, 34, "The Army That Never Turned Up")], final="The Army That Never Turned Up", bits=[],
    )
    return P


T0A, T0B, T0C = "Drop That's Got Something to Say", "Ladle With Nobody Holding It", "Frog in the Bowl"
T1A, T1B, T1C = "Second Place", "Cup With Its Lid On", "Moth in the Bunting"
T2A, T2B, T2C = "Half of a Tune", "Thing With No Name to It", "Idea He Had on the Stairs"
T3A, T3B, T3C = "Tingle", "Fingerprint on the Glass", "Label That's Come Loose"
T4A, T4B, T4C = "Uniform, One Size", "Boots, Left and Right", "Store Weevil, Regulation"
TRASH = {
    BOWLS: [(92, 160, (T0C, T0A, T0C)), (94, 128, (T0A, T0B, T0A)), (48, 112, (T0C, T0C, T0A, T0B)), (140, 112, (T0B, T0A, T0B, T0A)), (36, 70, (T0A, T0A, T0C, T0B)), (152, 70, (T0B, T0C, T0A, T0C))],
    CUPS: [(90, 146, (T1C, T1B, T1C)), (90, 122, (T1A, T1C, T1A)), (38, 96, (T1B, T1B, T1A, T1C)), (142, 96, (T1A, T1B, T1C, T1B)), (90, 66, (T1A, T1A, T1C, T1B))],
    MIND: [(92, 150, (T2A, T2B, T2A)), (92, 126, (T2C, T2A, T2C, T2A)), (36, 112, (T2B, T2C, T2B, T2A)), (148, 112, (T2A, T2A, T2B, T2C)), (92, 76, (T2C, T2B, T2A, T2C))],
    JAR: [(86, 24, (T3A, T3C, T3A)), (62, 24, (T3C, T3B, T3C)), (110, 24, (T3B, T3A, T3B)), (86, 90, (T3A, T3B, T3A, T3C)), (50, 128, (T3C, T3A, T3B, T3A)), (122, 128, (T3B, T3B, T3A, T3C))],
    KITS: [(98, 152, (T4C, T4A, T4C)), (98, 124, (T4B, T4C, T4B, T4C)), (40, 96, (T4A, T4A, T4B, T4C)), (156, 96, (T4B, T4A, T4C, T4A)), (98, 66, (T4A, T4B, T4A, T4B)), (56, 36, (T4A, T4A, T4A, T4B)), (140, 36, (T4A, T4A, T4B, T4A))],
}
SHADES = {BOWLS: 0.14, CUPS: 0.06, MIND: 0.18, JAR: 0.08, KITS: 0.20}
