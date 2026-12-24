"""
Hand-built The Long Burning (210x180), level 60: what's under the Night Before (docs/caverns_of_time_brief.md, 23 Dec 2026).

THE SAME GARDENS. In this history the sea never came. The Legion won that night, and it's been here for a thousand years, long enough
to have a tax office. It's the Lantern Provinces again and you can tell: there's the lake dug like a crescent moon, and there's the
hedge, and there's the green where they danced. The lake's on fire. The hedges are iron. The canals dried up, and
somebody's put a road down the middle of everything, dead straight, with a toll on it.

    The Outer Gate ....... the east (206,70), where you walked out of it last time
    The King's Highway ... north to south at x=150 and east to west at y=92: iron, broad and swept
    The Moon ............. the lake, burning green (62..100, 52..132)
    The Parade Ground .... the festival green (118,92): it's where they count people
    The Academy .......... the Terraces (60..160, 2..44): three great halls
    The Fields ........... the south: nothing's grown there for nine hundred years, and people are still sent to dig it
    The Glasshouse ....... south-east (176,140): the last green thing in the world, one copper to look
    The Old Quarter ...... the west: where the people who live here live

HARD CONTRACTS (world/portal_manager.py)
  (206, 70) <-> The Moon Road (214,104)
  (4, 96) <-> The Red Court (later)          (142, 10) <-> The Ninth Generation (later)
"""
from tools import caverns_kit as K
from tools import handbuilt_caverns_lantern as LN
from tools.zone_shapes import ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/caverns/baked_burning"
NAME = "The Long Burning"
W, H = LN.W, LN.H
DOORS = {(206, 70): ("The Moon Road", (201, 70)), (4, 96): ("The Red Court", (10, 95)), (142, 10): ("The Ninth Generation", (142, 15))}
#: a dungeon's front stands on its door (tools/handbuilt_caverns_deeps.py)
CAVES = {(142, 10): ('fw_jaedenar_gatehouse', 12, 11)}
START = (201, 70)
_D, _P, _U, _S = "deadwind/ground/", "plaguelands/ground/", "underforge/ground/", "sky/ground/"
EMBER = (1.10, 0.92, 0.82)
SHEET = K.sheet(
    forest_floor=("caverns/ground/cv_g2_14.png", 0.66, 1.0, (1.08, 0.98, 0.93)), forest_grass=("caverns/ground/cv_g2_17.png", 0.95, 1.0, (1.07, 0.98, 0.94)), fern_floor=("caverns/ground/cv_g2_15.png", 1.20, 1.0, (1.08, 0.95, 0.95)), root_earth=(_D + "dw_ash_floor.png", 0.96, 0.8, EMBER),
    needle_mulch=("caverns/ground/cv_g2_14.png", 0.61, 1.0, (1.08, 0.98, 0.93)), bluebell=(_D + "dw_glow_ash.png", 1.05, 0.9, (1, 1, 0.9)), road_centre=(_D + "dw_ash_floor.png", 1.2, 0.6, EMBER), road_edge=(_P + "pl_ash_soil.png", 1.2, 0.8, EMBER),
    elven_paving=(_P + "pl_scorched_stone.png", 1.0, 0.8, EMBER), mossy_cobble=(_P + "pl_scorched_stone.png", 1.0, 0.8, EMBER), plaza_stone=(_P + "pl_scorched_stone.png", 1.05, 0.7, EMBER),
    lake_shallow=(_D + "dw_toxic_water.png", 1.15, 1.0, (0.62, 1.2, 0.5)), lake_deep=(_D + "dw_toxic_water.png", 1.5, 1.1, (0.55, 1.3, 0.5)), moon_water=(_D + "dw_toxic_water.png", 1.3, 1.0, (0.6, 1.25, 0.5)),
    stream_bed=(_D + "dw_cracked_earth.png", 0.8, 0.7, EMBER), beach=("caverns/ground/cv_g2_18.png", 1.25, 1.0, (1.01, 1.17, 0.78)), wet_sand=("caverns/ground/cv_g2_18.png", 1.09, 1.0, (1.01, 1.17, 0.78)),
    rocky_ground=("caverns/ground/cv_g2_15.png", 1.22, 1.0, (1.08, 0.95, 0.95)), cliff_a=("caverns/ground/cv_g2_24.png", 1.70, 1.0, (1.00, 1.03, 0.97)), cliff_b=("caverns/ground/cv_g2_24.png", 1.64, 1.0, (1.00, 1.03, 0.97)), satyr_earth=(_D + "dw_ash_floor.png", 0.9, 0.7, EMBER))
S = LN.S
CX, CY = LN.CX, LN.CY
#: the road that somebody ruled straight across the lot
HIGHWAY = S.many([S.rect(-4, 89, 214, 96), S.rect(147, -4, 154, 184)])
KERB = HIGHWAY.grow(1.2) - HIGHWAY
CROSS = S.rect(140, 82, 161, 103)
ROADS = {
    "ew": ([(2, 93), (60, 93), (118, 93), (150, 93), (208, 93)], 3.6), "ns": ([(150, 4), (150, 60), (150, 93), (150, 140), (150, 176)], 3.6), "gate": ([(208, 70), (190, 70), (172, 80), (162, 92)], 3.0),
    "ringn": LN.ROADS["ringn"], "rings": LN.ROADS["rings"], "terrace": ([(96, 28), (96, 12)], 2.2), "glass": ([(150, 140), (164, 142), (176, 146)], 2.2), "farm": LN.ROADS["farm"], "farm2": LN.ROADS["farm2"], "west": LN.ROADS["west"],
}
#: the canals, dry: cuts you can walk along the bottom of
DITCH = (LN.RAYS + LN.ARC) - HIGHWAY.grow(2)
LAKE = (LN.MOON - LN.ISLE) - HIGHWAY.grow(0.6)
#: the hedge's lines, in iron, and three academy halls with yards between
IRON = (LN.HEDGE - HIGHWAY.grow(1.5)) + S.many([S.rect(*r) for r in ((58, 2, 76, 5), (106, 2, 122, 5), (162, 38, 180, 41), (186, 92 + 8, 188.4, 124), (30, 128, 33, 150), (8, 60, 11, 80))]) - S.rect(136, 4, 148, 16)
PARADE = S.ell(118, 92, 24, 21, 0, 0.3, 230) - HIGHWAY
SQUARES = S.many([S.rect(x, y, x + 4.4, y + 4.4) for x in (102, 110, 118, 126) for y in (76, 82, 100, 106)]) & S.ell(118, 92, 22, 19)
DUG = S.many(LN.FIELDS[:3])
#: the last green thing in the world, and the rope round it
GREEN = S.ell(176, 142, 12, 9, 0, 0.6, 231)
#: ash that's blown up against things and stayed there
DRIFT = S.many([S.ell(x, y, rx, ry, rot, 3.0, 240 + i) for i, (x, y, rx, ry, rot) in enumerate(((34, 30, 22, 9, 20), (186, 30, 16, 12, 0), (180, 112, 14, 8, 30), (24, 140, 18, 8, -20), (128, 134, 20, 7, 10), (90, 14, 26, 6, 0), (190, 168, 16, 8, 0), (40, 118, 14, 6, 0)))])
SCAR = S.many([S.stroke([(40, 30), (52, 40), (50, 56), (60, 66)], [1, 2, 1.6, 0.6], 0.8, seed=232), S.stroke([(170, 160), (184, 156), (196, 164)], [0.8, 1.8, 0.6], 0.8, seed=233), S.stroke([(20, 110), (32, 118), (30, 132)], [0.6, 1.6, 0.6], 0.8, seed=234),
               S.stroke([(172, 110), (180, 118), (176, 126)], [0.6, 1.4, 0.4], 0.8, seed=235)])

SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={"north": 4, "south": 4, "east": 4, "west": 4},
                gaps=[("ell", 206, 70, 9, 8), ("ell", 4, 96, 9, 9), ("ell", 142, 10, 6, 6)], fords=[], thicket=None, rock=IRON, water=LAKE, water_deep=1.5)
CLEARINGS = [(118, 92, 26, 22), (200, 70, 9, 8), (176, 140, 13, 10), (10, 96, 8, 7)]
TRODDEN = [(118, 92, 18, 14)]
LIFT, TINT = (1.02, 1.2), (1.05, 0.96, 0.9)
NPC_POSITIONS = {"cvb_door_hunter": (196, 66), "cvb_clerk": (158, 86), "cvb_keeper": (170, 146), "cvb_digger": (88, 162), "cvb_teacher": (92, 20), "cvb_grandfather": (30, 88), "cvb_lampman": (54, 86), "cvb_student": (110, 16)}
SUBZONES = [
    ("The Outer Gate", 166, 50, 44, 34, None), ("The Crossing", 138, 80, 26, 26, None), ("The Parade Ground", 92, 68, 46, 48, None), ("The Burning Moon", 58, 50, 34, 86, None), ("The Academy", 60, 2, 86, 42, None),
    ("The Fields", 28, 142, 118, 36, None), ("The Glasshouse", 160, 126, 42, 40, None), ("The Old Quarter", 4, 60, 54, 60, None), ("The Iron Hedge", 4, 4, 54, 54, None),
]
NO_TREES = [(118, 92, 46, 30), (176, 142, 18, 16), (150, 90, 8, 90), (105, 93, 105, 8), (75, 92, 26, 44), (30, 92, 30, 24), (104, 24, 46, 22)]
CHEST_SPOTS = [(34, 26), (76, 16), (120, 40), (166, 46), (196, 112), (188, 160), (112, 140), (44, 134), (14, 152), (60, 118)]
TREES = {"big": [("assets/tiles/ashenvale_corruption/props/ashx_corrupt_ancient_tree.png", 10)], "mid": [("assets/tiles/deadwind/props/dw_dead_tree.png", 8)], "small": [], "woods": [("assets/tiles/deadwind/props/dw_dead_tree.png", 8)]}
CLUTTER = [(0.008, 14, "fw_fel_mushrooms", 3, K.T + "felwood/props/"), (0.012, 12, "dw_bone_heap", 3, K.T + "deadwind/props/")]


def dress(L):
    # ---- the highway: a toll at each way on to the crossing, and a lamp every so often
    K.put(L, [("cv_burn_lamp", x, y, 6) for (x, y) in ((144, 60), (157, 60), (144, 126), (157, 126), (172, 86), (172, 99), (136, 86), (136, 99), (30, 86), (30, 99), (144, 26), (157, 26), (190, 62), (190, 78))], nudge=3)
    K.put(L, [("fw_fel_obelisk", 142, 82, 8), ("fw_fel_obelisk", 159, 104, 8), ("cv_burn_toll_gate", 166, 72, 6), ("cv_burn_counter", 164, 84, 5)], nudge=4)
    # ---- the Parade Ground
    K.put(L, [("fw_summoning_dais", 118, 78, 8), ("fw_fel_obelisk", 98, 80, 7), ("fw_fel_obelisk", 138, 80, 7), ("cv_burn_statue", 118, 108, 9)], nudge=4)
    # ---- the Academy's three halls
    K.put(L, [("orc_warlock_tower", 78, 24, 14), ("cv_demon_town_hall", 104, 26, 15), ("orc_warlock_tower", 128, 30, 13), ("fw_demon_portal", 112, 10, 8), ("fw_fel_crystals", 88, 12, 4), ("cv_burn_desks", 90, 38, 5), ("cv_burn_blackboard", 68, 38, 5)], nudge=4)
    # ---- the Old Quarter: it's what they were left, and they keep it nice
    K.put(L, [("cs_cottage_ruin", 24, 78, 8), ("cs_cottage_ruin", 44, 74, 8), ("cursed_village_hut", 36, 106, 7), ("cs_cottage_ruin", 18, 106, 8), ("dw_scrub_station", 32, 82, 3), ("stv_cookfire_orc", 28, 90, 3), ("dw_iron_lamp", 50, 86, 5), ("cs_cottage_ruin", 34, 68, 8), ("cursed_village_hut", 14, 82, 7),
              ("cs_cottage_ruin", 50, 108, 8), ("dw_iron_lamp", 24, 98, 5), ("orc_town_well", 38, 98, 4), ("ek_ruin_wall", 54, 64, 5), ("cb_board_wreck", 42, 86, 4), ("cs_collapsed_leanto", 12, 112, 6)], nudge=5)
    # ---- barracks along the highway's east side, and the tax office
    K.put(L, [("cv_demon_terrace", 180, 108, 12), ("cv_burn_sentry_box", 163, 106, 6), ("cv_burn_sentry_box", 192, 84, 6), ("cv_demon_terrace", 182, 60, 11), ("orc_watch_tower", 160, 46, 10), ("cv_demon_town_hall", 190, 40, 14),
              ("cv_burn_coal_cart", 172, 44, 5), ("cv_burn_bench", 196, 98, 6), ("orc_stockade_section", 104, 158, 5), ("orc_stockade_section", 62, 156, 5), ("cv_burn_fountain", 38, 136, 7)], nudge=6)
    # ---- the Fields and the Glasshouse
    K.put(L, [("tl_war_tent", 110, 164, 6), ("tl_war_tent", 76, 170, 6), ("ashx_demon_ribcage", 46, 164, 8), ("fw_demon_bones", 130, 152, 5), ("dm_glasshouse_w", 176, 136, 13), ("dw_quarantine_fence", 166, 150, 4), ("dw_quarantine_fence", 184, 150, 4), ("ek_ruin_wall", 196, 134, 6), ("cv_burn_seedling", 184, 144, 4)], nudge=4)
    K.put(L, [("ash_elune_statue", 74, 100, 7), ("cv_burn_old_arms", 58, 36, 5), ("burned_house_ruin", 180, 26, 9), ("burned_house_ruin", 166, 20, 8), ("ashx_burned_treehouse", 24, 40, 11)], nudge=5)


dress_module(globals(), SPEC, rock_h=2.4, sunk=[(DITCH, 1.6)],
             ground=[("drift", (_P + "pl_ash_soil.png", 1.75, 0.25, (1.0, 0.97, 0.95)), DRIFT, 2.4, 6.0), ("ditch", (_D + "dw_cracked_earth.png", 0.72, 0.7, EMBER), DITCH, 7.0, 0.8, True), ("scar", (_D + "dw_glow_ash.png", 1.1, 1.0, (0.9, 1.15, 0.7)), S.ell(80, 92, 40, 48, 0, 4, 236) - LAKE, 2.2, 6.0),
                     ("parade", ("caverns/ground/cv_g2_19.png", 0.66, 1.0, (1.12, 0.97, 0.89)), PARADE, 9.0, 0.6), ("square", ("caverns/ground/cv_g2_16.png", 0.96, 1.0, (0.93, 1.03, 1.08)), SQUARES, 16.0, 0.15, True),
                     ("furrow", ("silverpine/materials/sp_farm_field.png", 0.72, 0.4, EMBER), DUG, 6.0, 0.4), ("lawn", ("dire_maul/ground/dm_lawn.png", 1.3, 1.1, (1, 1, 1)), GREEN, 20.0, 0.5, True),
                     ("kerb", (_S + "ab_iron_plates.png", 0.8, 0.6, (1, .95, .9)), KERB, 16.0, 0.2, True), ("iron", ("caverns/ground/cv_g2_13.png", 1.39, 1.0, (1.02, 1.01, 0.97)), HIGHWAY + CROSS, 18.0, 0.15, True),
                     ("crack", (_D + "dw_toxic_water.png", 1.5, 1.1, (0.6, 1.3, 0.5)), SCAR, 30.0, 0.2, True)],
             glows=[(LAKE, (120, 255, 90), 9.0, 0.40), (SCAR, (120, 255, 90), 4.0, 0.45), (GREEN, (255, 240, 170), 5.0, 0.22)])
K.install(globals(), SPEC, "The same gardens, a thousand years after the wrong side won. The lake's on fire, and there's a toll on the road.", 9351, TREES, CLUTTER, spacing=10, grove_keep=0.3)
