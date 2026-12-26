"""
Hand-built: the Long Shadow's dungeon and its two caves (docs/long_shadow_brief.md, 25 Dec 2026).

THE DROVER'S BOOT (184x172), level 29-31. He was a giant, and this was his camp. It's a sandstone overhang, black with his smoke. He sat down here to get a stone out of his boot, and
that's the last that anybody knows.
    The Mouth (the way in)     The Harness Store  1 Cobb, Who's Mending the Harness     The Sitting Stone  2 The Stone From His Boot     The Echo Gallery  3 The Echo, Which Won't Stop
    The Overhang, with the ring of his fire  4 The Long Shadow, Getting Up     The Road Out (heroic only)  The Road, Which Goes On
THE DROPPED CROOK (120x132), level 25-27 ..... his other crook, the one he lost: a long way up, and round
THE COWBELL (124x124), level 28-30 ........... a bell on its strap, with the clapper hanging in it

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_long_shadow_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each
from tools.handbuilt_mythic_wings_4 import _arc

BOOT, CROOK, BELL = "The Drover's Rest", "The Lambing Cave", "The Bell Cave"
FLOORS = (BOOT, CROOK, BELL)
SHADOW, HERD = "The Long Shadow", "The Old Herd"
REGION = {BOOT: HERD, CROOK: SHADOW, BELL: HERD}
SIZE = {BOOT: (184, 172), CROOK: (120, 132), BELL: (124, 124)}
DOOR = {BOOT: (130, 171), CROOK: (76, 131), BELL: (62, 123)}
START = {BOOT: (130, 163), CROOK: (76, 123), BELL: (62, 115)}
OUTSIDE = {BOOT: (116, 40), CROOK: (128, 12), BELL: (44, 88)}
FAST = (136, 14)
DESC = {
    BOOT: "It's a cave the size of a town square, and the roof of it's black with smoke. There was a fire here, and the ring of stones round it is as wide as a barn. There's a place in the sand where somebody sat down. The rope hanging off the wall is as thick as your waist.",
    CROOK: "It's cold in here, and it smells of straw and old wool. It's where he used to bring the ewes when it snowed. There's a trough cut in the rock that you could swim in. There's a hollow in the wall, long and thin, with a hook at the end of it, where he'd always hung his crook.",
    BELL: "Your footstep goes out, and it goes round, and it comes back to you a little bit lower. Everything in here's humming. There's something hanging up in the middle, and it's swinging, and it hasn't quite touched the side.",
}
LS, SN, MU, DS = "long_shadow/", "southern_needles/materials/", "mulgore/ground/", "desolace/ground/"
_bare = dict(edge=[], bits=[])
_KOB = [("ip_crates", 3), ("sn_rope_coil", 3), ("ip_barrel_stack", 3)]



PLANS = {}
PLANS[BOOT] = dict(
    seed=3501,
    rooms={
        "The Mouth": room(lobes((130, 150, 17, 12)), "sand", edge=[("sn_boulder_red", 3), ("sn_kodo_skull", 3)]), "The Harness Store": room(poly((14, 104), (34, 94), (68, 96), (74, 116), (62, 136), (26, 138), (12, 124)), "straw", edge=_KOB),
        "The Sitting Stone": room(lobes((112, 104, 26, 20)), "rock", edge=[("sn_boulder_red", 3), ("sn_cairn", 4)]), "The Echo Gallery": room(poly((22, 34), (40, 24), (58, 32), (64, 62), (50, 78), (28, 72)), "rock", edge=[("sn_boulder_red", 3)]),
        "The Overhang": room(poly((78, 22), (100, 10), (146, 12), (158, 28), (150, 50), (116, 58), (86, 48)), "sand", edge=[("sn_boulder_red", 3), ("sn_rib_bones", 3)]), "The Road Out": room(lobes((168, 82, 11, 18)), "road", edge=[("sn_cairn", 3), ("sn_boulder_red", 3)]),
        "_ash": room(lobes((112, 34, 14, 9)), "ash", **_bare),
    },
    links=[([(130, 150), (130, 166)], 13, "sand"), ([(130, 148), (122, 128), (114, 110)], 13, "sand"), ([(98, 108), (78, 118), (58, 116)], 13, "rock"), ([(38, 104), (32, 86), (38, 66)], 13, "rock"), ([(56, 46), (72, 34), (92, 34)], 13, "rock"), ([(114, 96), (116, 70), (116, 50)], 11, "rock"), ([(134, 100), (150, 92), (164, 86)], 9, "road")], more_doors=[FAST],
    pools=[], floors={"sand": (SN + "sn_packed_path", .86), "straw": (MU + "mu_den_straw", .86), "rock": (SN + "sn_polished_shelf", .74), "ash": ("deadwind/ground/dw_black_rock", 1.0), "road": (SN + "sn_packed_path", 1.05)},
    walls={"wall": (SN + "sn_layered_stone", .36)}, glows=[("road", (255, 220, 160), 5.0, .2), ("ash", (255, 160, 90), 3.0, .16)],
    bosses=[(42, 116, "Cobb, Who's Mending the Harness"), (110, 102, "The Stone From His Boot"), (42, 48, "The Echo, Which Won't Stop"), (122, 36, "The Long Shadow, Getting Up")], heroic_bosses=[(168, 80, "The Road, Which Goes On")], final="The Long Shadow, Getting Up",
    dressing=[*each(3, ("ip_crates", 22, 112), ("ip_barrel_stack", 60, 104), ("sn_plank_stack", 26, 130), ("sn_rope_coil", 56, 130)), *each(4, ("sn_cook_fire", 34, 102), ("sn_hide_frame", 48, 132)), *each(5, ("sn_anchor_post", 92, 24), ("sn_anchor_post", 148, 26), ("sn_anchor_post", 96, 44)), *each(4, ("sn_kodo_skull", 34, 36), ("sn_toppled_column", 130, 112))], bits=[], chests=[(18, 116), (134, 98), (30, 66)],
)
PLANS[CROOK] = dict(
    seed=3502,
    rooms={"The Way In": room(lobes((76, 116, 12, 9)), "rock", edge=[("sn_boulder_red", 3)]), "The Lambing Floor": room(lobes((70, 78, 24, 16), (92, 70, 13, 11)), "den", edge=[("sn_rib_bones", 3), ("sn_boulder_red", 3)]), "The Den": room(lobes((36, 32, 22, 16), (54, 26, 12, 10)), "den", edge=[("sn_rib_bones", 3), ("sn_boulder_red", 3)]),
           "The Drip": room(lobes((98, 26, 13, 11)), "rock", edge=[("sn_boulder_red", 3)])},
    links=[([(76, 116), (76, 126)], 13, "rock"), ([(76, 110), (74, 90)], 13, "rock"), ([(56, 70), (44, 56), (40, 44)], 11, "rock"), ([(92, 64), (98, 46), (98, 34)], 9, "rock"), ([(88, 24), (64, 26)], 9, "rock")], pools=[(99, 22, 6, 4, 0)], water=("feralas/ground/fe_river_shallow", .9, "feralas/ground/fe_river_deep", .9), solid_pools=0.8,
    floors={"rock": (SN + "sn_polished_shelf", .74), "den": (MU + "mu_den_straw", .86)}, walls={"wall": (SN + "sn_layered_stone", .36)}, glows=[("den", (255, 200, 140), 3.0, .12)],
    bosses=[(36, 32, "The Wolf He Never Caught")], final="The Wolf He Never Caught", fixed_spawns=False, dressing=[*each(5, ("sn_rib_bones", 26, 24), ("ds_kodo_ribcage", 48, 22)), *each(4, ("sn_water_trough", 60, 72), ("sn_hide_frame", 84, 70))], bits=[], chests=[(24, 40), (104, 32)],
)
PLANS[BELL] = dict(
    seed=3503,
    rooms={"The Lip": room(lobes((62, 104, 20, 9)), "sand", edge=[("sn_boulder_red", 3)]), "The Bell": room(lobes((62, 54, 36, 26), (86, 44, 16, 13)), "rock", edge=[("sn_kodo_skull", 3), ("sn_cairn", 3)]), "_ring": room(lobes((62, 52, 22, 15)), "bronze", **_bare), "The Strap": room(lobes((26, 20, 14, 10)), "sand", edge=[("sn_boulder_red", 3)])},
    links=[([(62, 104), (62, 118)], 13, "sand"), ([(62, 100), (60, 78)], 13, "rock"), ([(40, 40), (32, 28)], 11, "sand")], pools=[], floors={"sand": (SN + "sn_packed_path", .84), "rock": (SN + "sn_polished_shelf", .7), "bronze": (SN + "sn_iron_banded", .74)}, walls={"wall": (SN + "sn_undercut", .5)}, glows=[("bronze", (255, 210, 140), 5.0, .22)],
    bosses=[(62, 46, "The Bellwether")], final="The Bellwether", fixed_spawns=False, dressing=[*each(12, ("sk_temple_bell", 64, 40)), *each(5, ("sn_rock_spire", 40, 62), ("sn_rock_spire", 88, 62), ("sn_layered_stack", 94, 38))], bits=[], chests=[(20, 20), (96, 50)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
KB, KT, MO, LA, GR, SC = "Harness-Black Kobold", "Kobold With a Tack", "Blanket Moth", "Rope Adder", "Bit of Grit", "Scrap of Shadow"
TRASH = {BOOT: [(130, 148, 29, (KB, KB, KT)), (118, 122, 29, (GR, GR, KB)), (80, 116, 29, (MO, MO, MO, KT)), (56, 108, 30, (KB, KT, KB, KT)), (126, 104, 30, (GR, LA, GR)), (34, 88, 30, (LA, LA, GR)), (54, 62, 30, (LA, SC, LA)), (74, 34, 30, (SC, MO, MO)), (92, 40, 30, (SC, SC, LA)), (116, 66, 31, (SC, SC, MO)), (140, 44, 31, (SC, SC, SC, LA))]}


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
