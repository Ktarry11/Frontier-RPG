"""
Hand-built: the seventh eight mythic wings (docs/mythic_design.md, 25 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE BALL OF WOOL (170x178), the Sleeping Cat. She's had it since she was a kitten, and she's never got to the middle.
    The Loose End    The Thread (1 the Kitten She Was)    The Ball    The Middle (2 the Knot)
THE FOURTH LEAF (172x178), the Dandelion. Everybody's looked for it, and it was over here.
    The Stalk (1 the Ladybird, Counting Them)    Three leaves    The Fourth Leaf (2 Your Luck, Running Out)
THE HOOK (168x176), the Big One. Somebody's been fishing from the shore, and he's got a very long line.
    The Eye    The Shank (1 the Angler)    The Bend (2 the One That Got Away)    The Barb
THE WINNER'S CUP (164x178), Gurbashi Arena. It's never been given to anybody.
    The Plinth    The Stem (1 the Bookmaker)    The Bowl (2 Every Fight He Ever Won)    Two handles
THE WHEEL (176x180), the Bloodsail Raider. It's been let go of.
    The South Spoke (1 the Cabin Boy)    The Rim    Eight handles    The Hub (2 the Wheel)
THE CROWN (176x174), Mazthoril. It's at the bottom of the hoard, and it's got somebody's name in it.
    The Way Out (1 the Thief)    The Band    Five points    The Great Stone (2 the King Who'd Like It Back)
THE KEYHOLE (150x176), Darkwhisper Gorge. They spent a hundred years on the seals, and there was a gap.
    The Step (1 the Locksmith)    The Slot    The Round (2 What's Been Looking Back)
THE SPADE (150x178), the Scarlet Monastery's Graveyard. It's been left standing in the last one that he dug.
    The Grip    The Shaft (1 the Sexton)    The Blade    The Last One (2 the One They Buried Too Soon)
"""
import math

from tools.cave_kit import lobes, poly, rect, room
from tools.handbuilt_mythic_wings_4 import _arc, _line

WOOL, LEAF, HOOK, CUP = "The Sleeping Cat: The Ball of Wool", "The Dandelion: The Fourth Leaf", "The Big One: The Hook", "Gurbashi Arena: The Champions' Vault"
WHEEL, CROWN, KEYHOLE, SPADE = "The Bloodsail Raider: The Flooded Hold", "Mazthoril: The Buried Court", "Darkwhisper Gorge: The Far Side", "Scarlet Graveyard: The Fever Pit"
FLOORS = (WOOL, LEAF, HOOK, CUP, WHEEL, CROWN, KEYHOLE, SPADE)
OUTSIDE = {
    "The Sleeping Cat": ("The Sleeping Cat", (156, 73), (156, 78)),
    "The Dandelion": ("The Dandelion", (84, 14), (84, 19)),
    "The Big One": ("The Big One", (53, 57), (53, 62)),
    "Gurbashi Arena": ("Gurbashi Arena", (63, 78), (63, 83)),
    "The Bloodsail Raider": ("The Bloodsail Raider", (77, 24), (77, 29)),
    "Mazthoril": ("Mazthoril", (38, 9), (38, 14)),
    "Darkwhisper Gorge": ("Darkwhisper Gorge", (133, 36), (133, 41)),
    "Scarlet Monastery: Graveyard": ("Scarlet Monastery: Graveyard", (44, 9), (44, 14)),
}
SLUG = {WOOL: "wool", LEAF: "fourleaf", HOOK: "hook", CUP: "winnerscup", WHEEL: "shipwheel", CROWN: "crown", KEYHOLE: "keyhole", SPADE: "spade"}
SIZE = {WOOL: (170, 178), LEAF: (172, 178), HOOK: (168, 176), CUP: (156, 176), WHEEL: (150, 178), CROWN: (170, 176), KEYHOLE: (164, 178), SPADE: (160, 176)}
DOOR = {WOOL: (36, 177), LEAF: (84, 177), HOOK: (118, 3), CUP: (78, 175), WHEEL: (75, 177), CROWN: (85, 175), KEYHOLE: (82, 177), SPADE: (40, 175)}
START = {WOOL: (36, 169), LEAF: (84, 169), HOOK: (118, 11), CUP: (78, 167), WHEEL: (75, 169), CROWN: (85, 167), KEYHOLE: (82, 169), SPADE: (40, 167)}
DESC = {
    WOOL: "It's blue, and it's round, and it's as big as a hill. There's a thread coming off it as wide as a street, and it goes off across the floor in a great big loop. Something small and quick has just gone round the back of it.",
    LEAF: "It's green underfoot, and it's soft, and there's dew on it. There are three great leaves, all the same. You look over to the right, and there's another one, and it isn't green, it's gold.",
    HOOK: "It's come down from a very long way up, on a line that you can't see the end of. It's steel, and it's cold, and it's got a bend in it like a bay. There's a worm. It looks as though it'd like a word with you.",
    CUP: "There's a stair under the arena, and nobody who's won has ever been shown it until the day that he lost. It's cool down here. There's a stone box in every alcove with a troll's face carved on the lid, and the noise of the crowd comes down through the roof, very faint, all the time.",
    WHEEL: "It's a hold, and it isn't the one that you just climbed out of. The timbers are older, and there's weed on them, and the water's up to your knees and it's as cold as iron. They'd built the raider on top of another ship. They hadn't told anybody.",
    CROWN: "There's a hall under the hoard. It's black marble, and it's all frozen, and there are benches down both sides, and the benches are full. They're sitting up very straight. The dragons had only wanted somewhere dry to put the gold. They'd never looked to see what the floor was the roof of.",
    KEYHOLE: "You're on the other side of the door. It's the same rock, and it's the same dark, only it's been scratched. There are marks all the way up the back of the seal, as high as you can see, and they're in rows. Something's been counting how long it's had to wait.",
    SPADE: "It's the far end of the yard, where there aren't any stones. The rows get shorter, and then there's only a trench, and then there's a hole. It's been limed. There's a lantern on a post, and there's a man digging, and there's something under the lime, and it's knocking.",
}
DW, PL, CS, SK, UF, NA = "deadwind/ground/dw_", "plaguelands/ground/pl_", "caelora/ground/cs_", "sky/ground/", "underforge/ground/uf_", "mulgore/ground/"
KW_ = "tallows/ground/kw_"
FE, SN, CL, WT, MG = "feralas/ground/fe_", "southern_needles/materials/", "cold_lands/ground/cl_", "worldtree/ground/", "moonglade/ground/"
_bare = dict(edge=[], bits=[])


def _ends(cx, cy, r, n, skip=()):
    return [(round(cx + r * math.cos(math.radians(90 + 360 * i / n))), round(cy + r * math.sin(math.radians(90 + 360 * i / n)))) for i in range(n) if i not in skip]


def _heart(cx, cy, dx, dy):
    """One leaf of a clover, out from (cx, cy) towards a corner: two round lobes and the point between them."""
    return lobes((cx + dx * 37, cy + dy * 19, 17, 15), (cx + dx * 20, cy + dy * 35, 16, 15), (cx + dx * 19, cy + dy * 18, 16, 14))


def _wind(name, cx, cy, radii, a, b):
    """The strands on the ball: arcs round a point outside it, and only where they're on the wool."""
    out = {}
    for r in radii:
        pts = [p for p in _arc(cx, cy, r, r, a, b, 18) if ((p[0] - 86) / 54) ** 2 + ((p[1] - 64) / 46) ** 2 < 1]
        out.update(_line(f"{name}{r}_", [p for p, q in zip(pts, pts[1:] + [None]) if p != q], 1.8, "dark"))
    return out


def build(ring, grid, each):
    """The eight plans; the helpers are the first module's."""
    P = {}
    # ============================================================================================ THE BALL OF WOOL
    P[WOOL] = dict(
        seed=1871,
        rooms={"The Loose End": room(lobes((36, 160, 13, 9)), "wool", edge=[]), "The Ball": room(lobes((86, 64, 58, 50)), "wool", edge=[]), "The Middle": room(lobes((86, 64, 17, 15)), "light", **_bare),
               **_wind("wa", 20, 104, (44, 56, 68, 80), -90, 6), **_wind("wb", 150, 8, (40, 52, 64), 84, 190)},
        links=[([(36, 160), (36, 172)], 13, "wool"), ([(40, 158), (62, 150), (88, 146), (114, 148), (134, 144), (142, 130), (134, 116), (118, 102)], 9, "wool")],
        pools=[], floors={"wool": (SK + "ae_royal_carpet", .9), "light": (SK + "ae_royal_carpet", 1.15), "dark": (SK + "ae_royal_carpet", .62)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("light", (255, 170, 150), 4.0, .2)],
        bosses=[(88, 146, "The Kitten She Was"), (86, 62, "The Knot, Pulled Tight")], final="The Knot, Pulled Tight",
        dressing=[], bits=[], chests=[(86, 22), (36, 64), (136, 70)],
    )
    # ============================================================================================ THE FOURTH LEAF
    P[LEAF] = dict(
        seed=1872,
        rooms={"The Stalk": room(lobes((84, 160, 8, 9)), "stem", edge=[]), "The Low West Leaf": room(_heart(86, 66, -1, 1), "leaf", edge=[]), "The High West Leaf": room(_heart(86, 66, -1, -1), "leaf", edge=[]), "The Low East Leaf": room(_heart(86, 66, 1, 1), "leaf", edge=[]), "The Fourth Leaf": room(_heart(86, 66, 1, -1), "gold", edge=[]), "_mid": room(lobes((86, 66, 9, 8)), "pale", **_bare),
               **_line("va", [(82, 62), (54, 38)], 2.0, "pale"), **_line("vb", [(82, 70), (54, 94)], 2.0, "pale"), **_line("vc", [(90, 70), (118, 94)], 2.0, "pale"), **_line("vd", [(90, 62), (118, 38)], 2.0, "pale")},
        links=[([(86, 66), (88, 104), (82, 130), (80, 150), (84, 172)], 13, "stem")],
        pools=[(40, 88, 3, 3, 0), (118, 96, 3, 3, 0), (62, 24, 3, 3, 0)], water=(CS + "cyan_pool", .9, CS + "cyan_pool", .7), solid_pools=0.8,
        floors={"stem": (FE + "moss", .95), "leaf": (CS + "emerald_moss", .85), "gold": (SK + "ae_gold_floor", .62), "pale": (FE + "moss", .85)}, walls={"wall": (FE + "moss_stones", .3)}, glows=[("gold", (255, 220, 110), 5.0, .3), ("leaf", (170, 255, 190), 1.6, .06)],
        bosses=[(81, 138, "The Ladybird, Counting Them"), (112, 38, "Your Luck, Running Out")], final="Your Luck, Running Out",
        dressing=[], bits=[], chests=[(46, 48), (68, 102), (126, 84)],
    )
    # ============================================================================================ THE HOOK
    P[HOOK] = dict(
        seed=1873,
        rooms={"The Eye": room(lobes((118, 13, 8, 5)), "steel", edge=[]), "The Bend": room(lobes((78, 140, 26, 15)), "steel", edge=[]), "The Barb": room(poly((40, 62), (30, 92), (36, 104), (52, 98), (60, 88)), "edge", edge=[]), "_shine": room(poly((121, 52), (124, 52), (124, 104), (121, 100)), "edge", **_bare)},
        links=[(_arc(118, 24, 15, 13, 0, 360, 24), 7, "steel"), ([(118, 13), (118, 6)], 9, "rope"), ([(118, 36), (118, 108)], 13, "steel"), (_arc(79, 108, 39, 34, 0, 180, 24), 15, "steel"), ([(40, 108), (42, 80)], 13, "steel")],
        pools=[], floors={"steel": (SK + "ab_iron_plates", .74), "edge": (CS + "blue_silver_paving", .85), "rope": (SN + "sn_rope_matting", .8)}, walls={"wall": (FE + "sea_deep", .36)}, glows=[("steel", (170, 210, 255), 3.0, .14)],
        bosses=[(118, 72, "The Angler, Who'll Tell You"), (78, 142, "The One He Nearly Had")], final="The One He Nearly Had",
        dressing=[], bits=[], chests=[(42, 76), (38, 98), (132, 26)],
    )
    # ============================================================================================ THE WINNER'S CUP
    P[CUP] = dict(
        seed=1874,
        rooms={"The Stair Foot": room(rect(66, 154, 90, 168, 2), "stone", edge=[]), "The Long Vault": room(rect(66, 62, 90, 136, 2), "stone", edge=[]), **{f"_a{s}{i}": room(rect(*((36, y - 6, 52, y + 6) if s == "w" else (104, y - 6, 120, y + 6)), 2), "sand", **_bare) for s in "we" for i, y in enumerate((74, 92, 110, 128))},
               "The Unbeaten's Hall": room(rect(42, 20, 114, 56, 6), "sand", edge=[]), "_ring": room(lobes((78, 38, 18, 12)), "blood", **_bare)},
        links=[([(78, 160), (78, 170)], 13, "stone"), ([(78, 158), (78, 130)], 13, "stone"), *[([(44, y), (72, y)], 7, "stone") for y in (74, 92, 110, 128)], *[([(84, y), (112, y)], 7, "stone") for y in (74, 92, 110, 128)], ([(78, 68), (78, 46)], 13, "stone")],
        pools=[], floors={"stone": (FE + "marble_moss", .62), "sand": (CS + "gold_sand", .62), "blood": ("mulgore/ground/mu_red_mud", .7)}, walls={"wall": (DW + "rock_wall", .36)}, glows=[("sand", (255, 205, 130), 2.0, .12)],
        bosses=[(78, 145, "The Pit-Master, Who Buried Them"), (78, 38, "Every Fight He Ever Won")], final="Every Fight He Ever Won",
        dressing=[*grid("sarcophagus", 4, (42, 114), (72, 90, 108, 126)), *each(4, ("stv_arena_weapon_rack", 50, 26), ("stv_arena_weapon_rack", 106, 26), ("stv_troll_brazier", 70, 66), ("stv_troll_brazier", 86, 66), ("stv_troll_brazier", 70, 160), ("stv_troll_brazier", 86, 160)), *each(5, ("stv_troll_column", 56, 50), ("stv_troll_column", 100, 50)), *each(6, ("stv_war_banner", 78, 23))], bits=[], chests=[(48, 92), (108, 128), (106, 32)],
    )
    # ============================================================================================ THE WHEEL
    hand = _ends(88, 72, 63, 8, skip=(0,))
    P[WHEEL] = dict(
        seed=1875,
        rooms={"The Ladder": room(rect(64, 158, 86, 170, 2), "wood", edge=[]), "The Gun Deck": room(rect(46, 100, 104, 140, 3), "wood", edge=[]), "The Larboard Berths": room(rect(24, 96, 38, 138, 2), "wood", edge=[]), "The Starboard Stores": room(rect(112, 96, 126, 138, 2), "wood", edge=[]), "The Hold": room(poly((40, 48), (110, 48), (116, 88), (34, 88)), "wet", edge=[]), "The Stern": room(poly((52, 14), (98, 14), (108, 44), (42, 44)), "deck", edge=[])},
        links=[([(75, 164), (75, 172)], 13, "wood"), ([(75, 162), (75, 132)], 11, "wood"), ([(32, 118), (52, 118)], 7, "wood"), ([(98, 118), (118, 118)], 7, "wood"), ([(75, 108), (75, 80)], 13, "wood"), ([(50, 108), (44, 92), (50, 78)], 9, "wet"), ([(100, 108), (106, 92), (100, 78)], 9, "wet"), ([(75, 54), (75, 34)], 13, "deck")],
        pools=[(56, 70, 7, 5, 0), (94, 64, 8, 5, 0)], water=(FE + "sea_deep", .7, FE + "sea_deep", .5), solid_pools=0.6,
        floors={"wood": (CS + "library_wood", .56), "wet": (CS + "library_wood", .4), "deck": (CS + "library_wood", .72)}, walls={"wall": (FE + "sea_deep", .3)}, glows=[("deck", (190, 225, 255), 2.2, .14)],
        bosses=[(75, 150, "The Boy Who Went Down With Her"), (75, 30, "Her First Captain, Still at the Helm")], final="Her First Captain, Still at the Helm",
        dressing=[*each(3, ("ip_barrel_stack", 118, 102), ("ip_crates", 120, 130), ("ip_barrel_stack", 118, 118), ("ip_trunk", 28, 102), ("ip_bench", 30, 118), ("ip_trunk", 28, 132), ("ip_crates", 52, 104), ("ip_crates", 98, 134), ("ab_chain_coil", 44, 82), ("ab_chain_coil", 106, 82)), *each(5, ("stv_anchor", 75, 64)), *each(4, ("ip_desk", 60, 20), ("ip_candelabra", 90, 20))], bits=[], chests=[(31, 104), (119, 124), (94, 38)],
    )
    # ============================================================================================ THE CROWN
    P[CROWN] = dict(
        seed=1876,
        rooms={"The Robbers' Hole": room(lobes((85, 160, 11, 9)), "ice", edge=[]), "The Antehall": room(rect(58, 112, 112, 132, 3), "stone", edge=[]), "The West Benches": room(rect(20, 58, 46, 108, 4), "stone", edge=[]), "The East Benches": room(rect(124, 58, 150, 108, 4), "stone", edge=[]), "The Court": room(rect(56, 50, 114, 96, 5), "stone", edge=[]), "_carpet": room(rect(80, 40, 90, 132, 0), "blue", **_bare), "The Dais": room(lobes((85, 28, 26, 16)), "gold", edge=[])},
        links=[([(85, 160), (85, 170)], 11, "ice"), ([(85, 158), (85, 126)], 11, "ice"), ([(62, 120), (36, 118), (34, 100)], 9, "stone"), ([(108, 120), (134, 118), (136, 100)], 9, "stone"), ([(42, 74), (62, 74)], 9, "stone"), ([(108, 74), (128, 74)], 9, "stone"), ([(85, 118), (85, 86)], 11, "stone"), ([(85, 56), (85, 34)], 13, "gold")],
        pools=[], floors={"stone": (SK + "ab_gold_black_marble", .72), "gold": (SK + "ae_gold_floor", .5), "blue": (SK + "ab_blue_carpet", .6), "ice": (CL + "river_ice", .9)}, walls={"wall": (CL + "river_ice", .24)}, glows=[("ice", (200, 230, 255), 3.0, .2), ("gold", (255, 225, 160), 2.4, .12)],
        bosses=[(85, 145, "The Thief Who Came Back for More"), (85, 30, "The King Under the Hoard")], final="The King Under the Hoard",
        dressing=[*grid("ip_bench", 2, (28, 38, 132, 142), (66, 78, 90, 102)), *each(6, ("ashx_icicle_pillar", 62, 56), ("ashx_icicle_pillar", 108, 56), ("ashx_icicle_pillar", 62, 90), ("ashx_icicle_pillar", 108, 90)), *each(5, ("dm_throne", 85, 20)), *each(4, ("mz_frozen_eggs", 104, 128), ("ip_candelabra", 68, 26), ("ip_candelabra", 102, 26))], bits=[], chests=[(26, 62), (144, 62), (66, 126)],
    )
    # ============================================================================================ THE KEYHOLE
    P[KEYHOLE] = dict(
        seed=1877,
        rooms={"The Gap": room(lobes((82, 162, 8, 9)), "stone", edge=[]), "The Seal Room": room(lobes((82, 116, 24, 15)), "seal", edge=[]), "The Listening Post": room(lobes((30, 108, 14, 11), (24, 96, 9, 9)), "stone", edge=[]), "The Scratched Wall": room(lobes((136, 104, 14, 12), (142, 92, 9, 10)), "stone", edge=[]), "The Far Side": room(lobes((82, 44, 36, 27), (58, 34, 17, 14), (108, 54, 17, 14)), "dark", edge=[]), "_mark": room(lobes((82, 44, 15, 12)), "red", **_bare)},
        links=[([(82, 162), (82, 172)], 11, "stone"), ([(82, 160), (78, 142), (84, 128)], 9, "stone"), ([(66, 114), (40, 108)], 9, "stone"), ([(98, 112), (128, 106)], 9, "stone"), ([(82, 108), (80, 88), (84, 66)], 13, "dark"), ([(26, 92), (32, 70), (52, 48)], 7, "dark"), ([(142, 86), (134, 70), (112, 58)], 7, "dark")],
        pools=[], floors={"stone": (DW + "black_rock", 1.0), "seal": (SK + "ae_bronze_floor", .5), "dark": (DW + "black_rock", .7), "red": (PL + "cathedral_runner", .42)}, walls={"wall": (DW + "rock_wall", .28)}, glows=[("red", (255, 80, 50), 5.0, .34), ("seal", (255, 190, 110), 2.0, .12)],
        bosses=[(80, 140, "The Sealwright, Who Left a Gap"), (82, 44, "What's Been Looking Back")], final="What's Been Looking Back",
        dressing=[*each(4, ("bbc_rune_pillar", 66, 108), ("bbc_rune_pillar", 98, 108), ("bbc_rune_pillar", 66, 124), ("bbc_rune_pillar", 98, 124), ("bbc_candelabra", 30, 100), ("ip_desk", 24, 110)), *each(4, ("ab_chain_coil", 54, 32), ("ab_chain_coil", 110, 50), ("ab_chain_coil", 100, 30)), *each(5, ("ashx_demon_skull_altar", 82, 24))], bits=[], chests=[(20, 98), (146, 92), (106, 34)],
    )
    # ============================================================================================ THE SPADE
    P[SPADE] = dict(
        seed=1878,
        rooms={"The Lych Path": room(lobes((40, 160, 10, 9)), "path", edge=[]), "The Lime Shed": room(rect(100, 124, 126, 144, 3), "wood", edge=[]), "The Short Rows": room(rect(20, 76, 68, 104, 5), "earth", edge=[]), "The Long Trench": room(poly((82, 70), (146, 62), (150, 80), (86, 90)), "pit", edge=[]), "The Fever Pit": room(lobes((78, 32, 34, 20), (54, 38, 16, 13)), "pit", edge=[]), "_lime": room(lobes((78, 32, 20, 11)), "lime", **_bare)},
        links=[([(40, 160), (40, 170)], 11, "path"), ([(40, 158), (46, 140), (40, 124), (46, 98)], 11, "path"), ([(46, 132), (74, 138), (106, 134)], 9, "path"), ([(62, 90), (90, 80)], 9, "path"), ([(114, 128), (120, 104), (118, 78)], 9, "path"), ([(44, 80), (50, 58), (58, 42)], 11, "earth"), ([(130, 68), (122, 50), (102, 36)], 9, "earth")],
        pools=[], floors={"path": (PL + "sorrow_gravel", .8), "earth": (FE + "loam_roots", .8), "pit": (FE + "loam_roots", .5), "lime": (KW_ + "chalk_gravel", .72), "wood": (CS + "library_wood", .6)}, walls={"wall": (FE + "loam_roots", .28)}, glows=[("lime", (200, 235, 190), 3.0, .14)],
        bosses=[(43, 128, "The Sexton, Working Nights"), (78, 32, "The One They Buried Too Soon")], final="The One They Buried Too Soon",
        dressing=[*grid("sarcophagus", 3, (28, 40, 52, 62), (82, 94)), *each(3, ("fe_bone_pile", 98, 76), ("fe_bone_pile", 136, 72), ("dw_bone_heap", 60, 28), ("dw_bone_heap", 98, 38), ("uc_coffin_stack", 106, 128), ("uc_coffin_stack", 120, 128), ("ip_barrel_stack", 120, 140)), *each(4, ("ip_statue", 48, 156))], bits=[], chests=[(122, 134), (24, 100), (142, 78)],
    )
    return P


TG, ND, FZ = "Tangle, Getting Worse", "Stitch That Was Dropped", "Fluff With a Grudge"
OL, BE, GR = "Ordinary Clover, Jealous", "Bees, Extremely Busy", "Beetle in the Dew"
WM, FR, EE = "Worm Who'd Like a Word", "Small Fry", "Eel in a Hurry"
FN, LS, CH = "Voice in the Crowd", "Champion's Second", "Roar That Never Died Down"
MK, WV, DS = "Powder Monkey, Drowned", "Hull Borer", "Deckhand Below the Waterline"
WH, GM, CO = "Whelp on the Hoard", "Hoard Mite", "Frozen Courtier"
WS, KW, IM = "Whisper Through the Gap", "Seal-Bound Warden", "Imp of the Far Side"
GH, FO, EA = "Fever Ghoul", "Grave Bramble", "Earth That Won't Settle"
TRASH = {
    WOOL: [(36, 158, (TG, FZ, ND, FZ)), (126, 146, (ND, TG, FZ, TG)), (118, 98, (FZ, FZ, ND, TG)), (54, 88, (TG, ND, ND, FZ)), (46, 44, (ND, FZ, TG, FZ)), (120, 42, (FZ, TG, ND, ND)), (86, 88, (TG, FZ, ND, TG, FZ))],
    LEAF: [(83, 158, (BE, GR, OL, BE)), (87, 102, (OL, OL, BE, GR)), (50, 84, (GR, OL, BE, OL)), (66, 98, (BE, BE, GR, OL)), (52, 48, (OL, GR, GR, BE)), (120, 88, (GR, BE, OL, GR)), (92, 50, (OL, BE, GR, OL, BE))],
    HOOK: [(104, 26, (FR, EE, FR, WM)), (118, 48, (EE, WM, FR, FR)), (118, 98, (WM, FR, EE, FR)), (112, 128, (FR, FR, WM, EE)), (48, 126, (EE, EE, FR, WM)), (42, 104, (WM, WM, EE, FR)), (98, 138, (FR, EE, WM, FR, EE))],
    CUP: [(72, 162, (FN, LS, FN, CH)), (78, 116, (CH, FN, LS, FN)), (46, 110, (LS, CH, FN, FN)), (110, 92, (FN, FN, CH, LS)), (78, 82, (CH, LS, FN, CH)), (56, 38, (LS, LS, CH, FN)), (100, 40, (FN, CH, LS, FN, CH))],
    WHEEL: [(70, 163, (DS, WV, MK, WV)), (75, 122, (MK, WV, DS, DS)), (32, 118, (WV, WV, MK, DS)), (118, 110, (DS, MK, WV, WV)), (54, 92, (MK, DS, DS, WV)), (96, 86, (WV, DS, MK, MK)), (75, 74, (DS, WV, MK, DS, WV))],
    CROWN: [(82, 160, (WH, GM, WH, CO)), (72, 122, (GM, CO, WH, GM)), (100, 120, (CO, WH, GM, WH)), (33, 84, (CO, WH, CO, GM)), (137, 84, (CO, GM, WH, CO)), (72, 72, (CO, CO, GM, WH)), (98, 72, (WH, CO, GM, WH, GM))],
    KEYHOLE: [(80, 162, (KW, IM, WS, KW)), (82, 116, (WS, WS, KW, IM)), (32, 106, (IM, KW, WS, IM)), (134, 102, (KW, WS, IM, WS)), (82, 88, (WS, IM, KW, KW)), (58, 38, (IM, IM, WS, KW)), (106, 54, (WS, KW, IM, WS, IM))],
    SPADE: [(40, 158, (GH, EA, GH, FO)), (46, 106, (EA, GH, FO, EA)), (108, 136, (FO, FO, GH, EA)), (42, 90, (GH, EA, EA, FO)), (114, 78, (EA, FO, GH, GH)), (52, 52, (FO, GH, EA, GH)), (110, 44, (GH, EA, FO, GH, EA))],
}
SHADES = {WOOL: .12, LEAF: .1, HOOK: .16, CUP: .12, WHEEL: .14, CROWN: .12, KEYHOLE: .2, SPADE: .18}
