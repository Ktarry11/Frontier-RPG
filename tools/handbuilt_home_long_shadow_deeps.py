"""
Hand-built: the Long Shadow's dungeon and its two caves (docs/long_shadow_brief.md, 25 Dec 2026).

THE DROVER'S BOOT (184x172), level 29-31. He sat down, and he took off his left boot to get a stone out of it. That's the last that anybody knows. It's a boot, and it's as big as a hill, and it's
from the side, with the toe out to the west, and there are laces up the front.
    The Heel (the way in, there's a hole worn in it)     The Insole     The Toe  1 Cobb, Who Lives in the Toe     The Instep  2 The Stone in the Shoe     The Tongue  3 The Tongue, Which Won't Stop
    The Ankle     The Cuff (the top)  4 The Long Shadow, Getting Up     The Way He'd Come (heroic only, through a burst seam)  The Road, Which Goes On
THE DROPPED CROOK (120x132), level 25-27 ..... his other crook, the one he lost: a long way up, and round
THE COWBELL (124x124), level 28-30 ........... a bell on its strap, with the clapper hanging in it

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_long_shadow_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each
from tools.handbuilt_mythic_wings_4 import _arc

BOOT, CROOK, BELL = "The Drover's Boot", "The Dropped Crook", "The Cowbell"
FLOORS = (BOOT, CROOK, BELL)
SHADOW, HERD = "The Long Shadow", "The Old Herd"
REGION = {BOOT: HERD, CROOK: SHADOW, BELL: HERD}
SIZE = {BOOT: (184, 172), CROOK: (120, 132), BELL: (124, 124)}
DOOR = {BOOT: (130, 171), CROOK: (76, 131), BELL: (62, 123)}
START = {BOOT: (130, 163), CROOK: (76, 123), BELL: (62, 115)}
OUTSIDE = {BOOT: (116, 40), CROOK: (128, 12), BELL: (44, 88)}
FAST = (136, 14)
DESC = {
    BOOT: "It smells of feet. It smells of a very long road, and wool, and polish, and feet. The floor gives a bit when you walk on it. There's light coming in, high up, through a row of holes, and there's a rope going in and out of them as thick as your waist.",
    CROOK: "It's cold, and it goes straight up into the hill, and it's as round and as smooth as a pipe. Something long was lying here, and the rock grew over it. Then somebody pulled it out.",
    BELL: "Your footstep goes out, and it goes round, and it comes back to you a little bit lower. Everything in here's humming. There's something hanging up in the middle, and it's swinging, and it hasn't quite touched the side.",
}
LS, SN, MU, DS = "long_shadow/", "southern_needles/materials/", "mulgore/ground/", "desolace/ground/"
_bare = dict(edge=[], bits=[])
_KOB = [("ip_crates", 3), ("sn_rope_coil", 3), ("ip_barrel_stack", 3)]


def _lace(x0, y0, x1, y1, w=1.6):
    return room(poly((x0, y0 - w), (x1, y1 - w), (x1, y1 + w), (x0, y0 + w)), "lace", **_bare)


PLANS = {}
PLANS[BOOT] = dict(
    seed=3501,
    rooms={
        "The Heel": room(rect(110, 136, 152, 158, 3), "sole", edge=_KOB), "The Insole": room(rect(56, 116, 138, 140, 3), "lining", edge=[("sn_rope_coil", 3)]), "The Toe": room(lobes((38, 118, 27, 22)), "leather", edge=_KOB),
        "The Instep": room(poly((60, 108), (74, 92), (96, 80), (112, 80), (112, 118), (60, 120)), "leather", edge=[("sn_rope_coil", 3)]), "The Ankle": room(rect(96, 58, 148, 104, 3), "leather", edge=[("sn_rope_coil", 3)]),
        "The Tongue": room(poly((66, 18), (86, 12), (96, 30), (98, 70), (84, 74), (72, 54)), "red", edge=[]), "The Cuff": room(rect(96, 14, 152, 48, 3), "fur", edge=[("sn_anchor_post", 4)]),
        "The Way He'd Come": room(lobes((166, 82, 11, 18)), "road", edge=[("sn_cairn", 3), ("sn_boulder_red", 3)]),
        "_shaft": room(rect(98, 40, 148, 66, 2), "leather", **_bare), "_band": room(rect(96, 44, 152, 49, 1), "dark", **_bare), "_stitch": room(rect(110, 134, 152, 138, 1), "dark", **_bare),
        **{f"_l{i}": _lace(98, y, 116, y + (7 if i % 2 else -7)) for i, y in enumerate((60, 70, 80, 90))}, "_cap": room(poly((58, 98), (62, 98), (64, 138), (59, 138)), "dark", **_bare),
    },
    links=[([(130, 150), (130, 166)], 13, "sole"), ([(110, 100), (108, 118)], 15, "leather"), ([(94, 48), (102, 52)], 11, "leather"), ([(146, 82), (158, 82)], 9, "road")], more_doors=[FAST],
    pools=[], floors={"sole": (LS + "leather_dark", .92), "lining": ("frontier_town/interiors/floor_fur_carpet", .72), "leather": (LS + "leather", .9), "dark": (LS + "leather_dark", .78), "red": (LS + "leather_red", .86), "fur": ("frontier_town/interiors/floor_fur_carpet", .84), "road": (SN + "sn_packed_path", .9), "lace": (SN + "sn_straw", 1.0)},
    walls={"wall": (LS + "leather_dark", .42)}, glows=[("road", (255, 220, 160), 5.0, .2), ("fur", (255, 236, 190), 4.0, .14)],
    bosses=[(34, 116, "Cobb, Who Lives in the Toe"), (92, 104, "The Stone in the Shoe"), (82, 34, "The Tongue, Which Won't Stop"), (124, 28, "The Long Shadow, Getting Up")], heroic_bosses=[(167, 80, "The Road, Which Goes On")], final="The Long Shadow, Getting Up",
    dressing=[*each(3, ("ip_crates", 28, 126), ("ip_barrel_stack", 46, 128), ("sn_plank_stack", 24, 110)), *each(4, ("sn_cook_fire", 40, 106), ("sn_scaffold", 52, 108)), *each(4, ("sn_anchor_post", 108, 24), ("sn_anchor_post", 142, 24), ("sn_anchor_post", 108, 40), ("sn_anchor_post", 142, 40))], bits=[], chests=[(22, 120), (144, 98), (80, 18)],
)
PLANS[CROOK] = dict(
    seed=3502,
    rooms={"The Way In": room(rect(67, 112, 85, 126, 3), "rock", edge=[("sn_boulder_red", 3)]), "The Den": room(lobes((31, 66, 15, 13)), "den", edge=[("sn_rib_bones", 3), ("sn_boulder_red", 3)]), "The Knot": room(lobes((78, 84, 10, 8)), "rock", edge=[("sn_boulder_red", 3)])},
    links=[([(76, 118), (76, 84), (82, 46)], 13, "rock"), (_arc(56, 42, 26, 24, 350, 180, 24), 13, "rock"), ([(30, 42), (30, 64)], 13, "rock")], pools=[], floors={"rock": (SN + "sn_polished_shelf", .74), "den": (MU + "mu_den_straw", .9)}, walls={"wall": (SN + "sn_layered_stone", .36)}, glows=[("den", (255, 200, 140), 3.0, .1)],
    bosses=[(31, 64, "The Wolf He Never Caught")], final="The Wolf He Never Caught", fixed_spawns=False, dressing=[], bits=[], chests=[(24, 74), (56, 17)],
)
PLANS[BELL] = dict(
    seed=3503,
    rooms={"The Lip": room(rect(14, 90, 110, 104, 3), "bronze", edge=[("sn_boulder_red", 3)]), "The Bell": room(poly((44, 26), (80, 26), (88, 40), (94, 66), (104, 96), (20, 96), (30, 66), (36, 40)), "bronze", edge=[("sn_kodo_skull", 3), ("sn_cairn", 3)]), "_clap": room(lobes((62, 78, 10, 9)), "iron", **_bare), "_rod": room(rect(60, 30, 64, 74, 1), "iron", **_bare), "The Strap": room(rect(50, 10, 74, 22, 3), "leather", edge=[])},
    links=[([(62, 100), (62, 118)], 13, "bronze"), ([(62, 18), (62, 30)], 11, "leather")], pools=[], floors={"bronze": ("sky/ground/ae_bronze_floor", .74), "iron": (SN + "sn_iron_banded", .7), "leather": (LS + "leather", .86)}, walls={"wall": (SN + "sn_undercut", .5)}, glows=[("iron", (255, 210, 140), 3.0, .16)],
    bosses=[(62, 46, "The Bellwether")], final="The Bellwether", fixed_spawns=False, dressing=[], bits=[], chests=[(56, 14), (22, 98)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
KB, KT, MO, LA, GR, SC = "Bootblack Kobold", "Kobold With a Tack", "Lining Moth", "Lace Adder", "Bit of Grit", "Scrap of Shadow"
TRASH = {BOOT: [(130, 146, 29, (KB, KB, KT)), (106, 128, 29, (GR, GR, KB)), (78, 130, 29, (MO, MO, MO, KT)), (60, 118, 30, (KB, KT, KB, KT)), (106, 92, 30, (LA, LA, GR)), (134, 94, 30, (LA, SC, LA)), (108, 66, 30, (LA, KT, MO, MO)), (138, 66, 30, (SC, SC, MO)), (84, 60, 30, (MO, MO, LA)), (122, 48, 31, (SC, SC, SC, LA))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_mote_arcane"], "count": 7, "size": 0.3, "fall": -3, "wind": 3, "sway": 6, "spin": 0}
_SLUG = {BOOT: "boot", CROOK: "crook", BELL: "bell"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="longshadow_" + _s, baked=f"assets/tiles/long_shadow/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .14}, particles=_DUST))
KIT = CaveKit("longshadow_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
