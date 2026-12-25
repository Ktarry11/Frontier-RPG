"""
Hand-built: the Hush's dungeon, on two floors, and its cave (docs/hush_brief.md, 25 Dec 2026).

THE LAST LAMP (208x184), level 42-43 .... an old dwarven hall, built for three hundred people with lamps. It's one great corridor bent around three sides of a square, because the Watch had to walk it, with the living rooms off it.
    The Porch    The Ringing Room  1 Door-Warden Baird    The Long Watch  2 The Unlit Watch    The Bunks    The Lamp Room, where he smashed them    the stair down
UNDER THE OIL (196x188), level 43-44 .... barrels, down and down, in rows either side of one ramp that zigzags to the bottom, and then nothing on either side at all
    The Tally Office    The Cooperage  3 What Learned Its Name    The Little Room  4 Lampwright Orrin, Who Kept It    The Edge of the Black  5 The Mouth    Behind the Glass (heroic only)  The Last Lamp, Still Lit
THE MOONMILK (128x120), level 41-43 ..... a soft white cave with the cheese in it

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_hush_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each

LAMP, OIL, MILK = "The Last Lamp", "The Last Lamp: Under the Oil", "The Moonmilk"
FLOORS = (LAMP, OIL, MILK)
FOLD, BELLS = "The White Fold", "The Far Bells"
REGION = {LAMP: BELLS, OIL: BELLS, MILK: FOLD}
SIZE = {LAMP: (208, 184), OIL: (196, 188), MILK: (128, 120)}
DOOR = {LAMP: (104, 183), OIL: (36, 187), MILK: (64, 119)}
START = {LAMP: (104, 175), OIL: (36, 178), MILK: (64, 111)}
OUTSIDE = {LAMP: (40, 40), MILK: (182, 158)}
#: a floor under a floor: {it: (the one above, the hole in that one's floor, where you stand when you come back up)}
BELOW = {OIL: (LAMP, (178, 118), (178, 125))}
FAST = (36, 60)
DESC = {
    LAMP: "There's a handrail on both sides. It's been worn so thin that you can feel the pins through it. The floor's got patterns cut into it, and they tell your feet where they are. There are hooks along the wall, hundreds of them, at the height of a lamp. Something heavy goes past the end of the corridor, and then it comes back.",
    OIL: "It smells like every winter that you've ever come in from. There are barrels on both sides, stacked higher than you could reach, and somebody's chalked a number on each one, and then rubbed it out. It's getting warmer. Around the corner, somebody says your name.",
    MILK: "It's soft underfoot, and it gives a bit. It's white, and it shines, and it's dripping. There are shelves cut into it, and there's a row of cheeses, and every one's got a name pressed into it with a thumb.",
}
GR = "tallows/ground/"
_HALL = [("kw_dead_lamp", 5), ("kw_stone_rail", 3)]
_BARREL = [("kw_oil_barrels", 4)]
_SOFT = [("kw_white_stalagmite", 5), ("kw_white_mushring", 3)]

PLANS = {}
PLANS[LAMP] = dict(
    seed=5401,
    rooms={
        "The Porch": room(rect(84, 152, 124, 180, 2), "flag", edge=[("kw_lamp_statue", 6)]), "The Ringing Room": room(poly((80, 108), (128, 108), (136, 118), (128, 134), (80, 134), (72, 118)), "tile", edge=[("kw_bell_post", 5), ("kw_dead_lamp", 5)]),
        "The Bunks": room(rect(12, 108, 48, 150, 2), "flag", edge=[("kw_trough", 3), ("kw_lamp_pile", 3)]), "The Long Watch": room(rect(12, 14, 40, 88, 2), "tile", edge=_HALL), "The Turn": room(rect(66, 14, 142, 36, 2), "tile", edge=_HALL),
        "The Lamp Room": room(poly((166, 20), (188, 16), (200, 30), (198, 66), (184, 76), (166, 68)), "glass", edge=[("kw_lamp_pile", 4), ("kw_lamp_lens", 4)]), "The Oil Stair": room(rect(160, 108, 196, 146, 2), "oil", edge=_BARREL),
    },
    links=[([(104, 154), (104, 130)], 13, "flag"), ([(78, 120), (44, 124)], 11, "flag"), ([(28, 112), (26, 84)], 13, "tile"), ([(36, 26), (70, 25)], 13, "tile"), ([(138, 25), (170, 34)], 11, "tile"), ([(184, 72), (180, 112)], 11, "oil"), ([(104, 112), (104, 32)], 9, "tile")],
    pools=[], floors={"flag": (GR + "kw_flagstones", .72), "tile": (GR + "kw_touch_tiles", .8), "glass": (GR + "kw_glass_dust", .78), "oil": (GR + "kw_oil_stone", .95)}, walls={"wall": (GR + "kw_hall_wall", .4)},
    glows=[("glass", (150, 196, 255), 4.0, .16), ("oil", (255, 176, 90), 5.0, .2), ("tile", (150, 180, 230), 3.0, .08)],
    bosses=[(104, 118, "Door-Warden Baird"), (26, 40, "The Unlit Watch")], final="The Unlit Watch",
    dressing=[*each(6, ("kw_lamp_statue", 92, 158), ("kw_lamp_statue", 116, 158)), *each(5, ("kw_great_bell", 104, 112), ("kw_dead_lamp", 26, 20), ("kw_dead_lamp", 26, 78), ("kw_dead_lamp", 104, 20)), *each(4, ("kw_lamp_pile", 182, 44), ("kw_lamp_pile", 176, 56))], bits=[], chests=[(18, 144), (196, 60), (138, 18)],
)
PLANS[OIL] = dict(
    seed=5402,
    rooms={
        "The Tally Office": room(rect(18, 156, 56, 182, 2), "flag", edge=_BARREL), "The Cooperage": room(poly((112, 160), (156, 164), (172, 152), (168, 128), (118, 124), (106, 142)), "oil", edge=_BARREL), "The Low Racks": room(rect(24, 100, 76, 126, 2), "oil", edge=_BARREL),
        "The Little Room": room(lobes((142, 92, 15, 12)), "plate", edge=[("kw_oil_barrels", 4), ("kw_cheese_shelf", 3)]), "The Edge of the Black": room(poly((30, 58), (56, 68), (100, 64), (118, 48), (112, 20), (78, 10), (40, 16), (24, 36)), "rock", edge=[("kw_glow_stalks", 4)]), "Behind the Glass": room(lobes((166, 36, 15, 13)), "bright", edge=[("kw_lamp_lens", 5)]),
    },
    links=[([(54, 166), (84, 154), (112, 146)], 13, "oil"), ([(116, 130), (92, 122), (72, 114)], 13, "oil"), ([(72, 106), (100, 98), (130, 92)], 13, "plate"), ([(40, 102), (46, 82), (54, 62)], 13, "rock"), ([(142, 84), (152, 66), (162, 46)], 9, "bright"), ([(132, 86), (118, 66), (106, 54)], 11, "rock")],
    pools=[(40, 40, 8, 8, 0), (100, 28, 8, 6, 0)], water=(GR + "kw_black_water", .8, GR + "kw_black_water", .5), solid_pools=0.6,
    floors={"flag": (GR + "kw_flagstones", .62), "oil": (GR + "kw_oil_stone", .95), "plate": (GR + "kw_bronze_plates", .8), "rock": (GR + "kw_blue_rock", .8), "bright": (GR + "kw_flowstone", 1.0)}, walls={"wall": (GR + "kw_blue_rock", .42)},
    glows=[("plate", (255, 190, 100), 7.0, .34), ("bright", (255, 232, 180), 7.0, .4), ("oil", (255, 170, 90), 3.0, .1), ("rock", (120, 170, 255), 4.0, .12)],
    bosses=[(140, 146, "What Learned Its Name"), (144, 94, "Lampwright Orrin, Who Kept It"), (70, 36, "The Mouth"), (166, 36, "The Last Lamp, Still Lit")], final="The Mouth",
    dressing=[*each(5, ("kw_oil_barrels", 38, 120), ("kw_oil_barrels", 60, 120), ("kw_oil_barrels", 126, 156), ("kw_oil_barrels", 150, 156)), *each(6, ("kw_lamp_lens", 166, 44))], bits=[], chests=[(24, 176), (72, 122), (110, 42), (150, 100)],
)
PLANS[MILK] = dict(
    seed=5403,
    rooms={"The Cheese Shelves": room(poly((48, 88), (80, 86), (86, 100), (80, 114), (48, 114), (42, 100)), "soft", edge=[("kw_cheese_shelf", 3)]), "The Drip": room(lobes((28, 62, 16, 14), (40, 50, 9, 7)), "white", edge=_SOFT), "The Skin": room(lobes((98, 60, 17, 14)), "white", edge=_SOFT), "The Churn": room(poly((44, 12), (78, 10), (92, 22), (86, 38), (58, 42), (40, 30)), "soft", edge=_SOFT)},
    links=[([(52, 92), (34, 72)], 10, "white"), ([(76, 92), (94, 70)], 10, "white"), ([(38, 50), (56, 36)], 10, "white"), ([(92, 50), (78, 34)], 10, "white")],
    pools=[(26, 66, 5, 3, 0), (104, 62, 6, 4, 0)], water=(GR + "kw_milk_water", .85, GR + "kw_milk_water", .7), solid_pools=0.6, floors={"soft": (GR + "kw_flowstone", .82), "white": (GR + "kw_limestone", .8)}, walls={"wall": (GR + "kw_chalk_cliff", .5)}, glows=[("white", (170, 210, 255), 4.0, .16), ("soft", (220, 230, 255), 4.0, .16)],
    bosses=[(66, 24, "The Milk That Got Up")], final="The Milk That Got Up", fixed_spawns=False, dressing=[*each(3, ("kw_cheese_shelf", 56, 96), ("kw_cheese_shelf", 72, 96))], bits=[], chests=[(20, 56), (108, 52)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
MN, LG, DH, OM, SV, BC = "Miner With No Light", "Lamp Golem", "Door Hound", "Oil-Soaked Miner", "Something in Your Voice", "Barrel Crab"
TRASH = {LAMP: [(104, 144, 42, (MN, MN, DH)), (60, 122, 42, (DH, DH, DH)), (30, 138, 42, (MN, MN, MN, MN)), (30, 114, 42, (MN, DH, MN)), (26, 74, 42, (LG, MN, MN)), (56, 25, 43, (LG, MN, LG)), (92, 25, 43, (MN, MN, MN, DH)), (126, 25, 43, (LG, MN, MN)), (104, 70, 43, (MN, LG, MN)), (176, 30, 43, (MN, MN, MN, MN)), (182, 90, 43, (LG, DH, DH)), (178, 128, 43, (MN, LG, MN))],
         OIL: [(46, 164, 43, (OM, OM, BC)), (84, 154, 43, (OM, SV, OM)), (120, 138, 43, (SV, SV, OM)), (92, 122, 43, (BC, OM, BC)), (62, 112, 43, (BC, BC, BC)), (36, 112, 44, (OM, OM, SV, OM)), (100, 98, 44, (OM, SV, OM, OM)), (46, 82, 44, (SV, BC, SV)), (120, 70, 44, (BC, SV, BC))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 5, "size": 0.3, "fall": -2, "wind": 1, "sway": 6, "spin": 0}
_SLUG = {LAMP: "last_lamp", OIL: "under_oil", MILK: "moonmilk"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="hush_" + _s, baked=f"assets/tiles/tallows/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .2}, particles=_DUST))
KIT = CaveKit("hush_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
