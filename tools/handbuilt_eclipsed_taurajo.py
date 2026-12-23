"""
Hand-built Eclipsed Taurajo (96x80): Camp Taurajo under the eclipse, the Horde's war camp at the edge of Mulgore.

Kyle, 30 Nov 2026 (docs/mulgore_brief.md): it was first a copy of Camp T's layout, turned to face west. Kyle, 5 Dec
2026: "It's too clumped up, for some reason trainers are clumped and we don't have 'faction camps' style...like leaders
and generals". So the camp was rebuilt at 96x80 and no longer copies Camp T's footprint (Kyle picked the larger map):

  - TEN FACTION CAMPS round the council fire, each its own pocket: the leader at their tent's door, their general or
    ally beside them, two of the faction's own guards, and the faction's banners and fixtures. The five Act 2 allies
    (Grenna, Merrit, Caelith, Keiko, Sylvorin) stand in their leaders' camps once the Turn is done, and Torvah at his
    burnt tent by the wall once Hesk falls. Sasha stands out on the Quillboar Ground, so Halyna's camp keeps his crew's kit.
  - the quarters: the Horde and the tauren north round the council lodge; the Aetherians and the Sunreach east; the
    Earthborn orders along the south; the Dawn and the Forsaken by the wall and its pyres; the Emerald camp beside
    the infirmary and the spring.
  - A CRAFTERS' ROW (Kyle picked it over the clump): one lane south of the east road, each profession trainer at
    their own station (herb stall, enchanting rack, woodpile, hide rack, forge, bench, cookfire).
  - the services by the east gate, where you walk in from Camp T: the inn's fire, the bank, the mail, the
    quartermaster.

The wall is still down the west side, with the gate out to the quillboar ground in it; Act 1's defence is fought there
(a scripted fight, never a random one: towns roll no encounters).

HARD CONTRACTS (world/portal_manager.py, data/quests/quest_fights.json mq_hold_the_wall)
  portals  (94,40) -> Camp Taurajo (3,25)          arrival (92,40), inside the east gate
           (1,40)  -> The Quillboar Ground          arrival (4,40), inside the west gate

THE ECLIPSE ON THE GROUND (redrawn 23 Dec 2026). What you'd tell a friend: it's lying on the floor as well. Where the sun ought to fall on the
council fire there's a disc of dark thirty paces across that a torch won't light, with a ring of fire round it that doesn't burn. They hold the
council in it, because in there nobody can see who's frightened.
"""
import sys

import math

import numpy as np

from tools.zone_shapes import Shapes, kit_zone
from tools import town_kit as K
from tools.handbuilt_central_barrens import _wob, blob

KEY = "eclipsed_taurajo"
NAME = "Eclipsed Taurajo"
DESC = "Camp Taurajo under the eclipse: the Horde's war camp at the edge of Mulgore, its wall facing west."
REGION = "Mulgore"
W, H = 96, 80
BAKED_DIR = "assets/tiles/eclipsed_taurajo/baked"
#: Velanthe's door (77,35) links to Bloodhoof once it's lit (Act 4's end; world/zone_gates.PORTAL_NEEDS_QUEST)
PORTALS = {(94, 40): "Camp Taurajo", (1, 40): "The Quillboar Ground", (77, 35): "The Bloodhoof Approach"}
ARRIVALS = [(92, 40), (4, 40), (77, 37)]
START = (88, 40)
CX, CY = 48, 40                                   # the council fire

ROADS = {
    # the war road: in from Camp T in the east, out through the wall in the west
    "west":  ([(41, 40), (30, 40), (20, 40), (10, 40), (0, 40)], 2.2),
    "east":  ([(55, 40), (66, 40), (78, 40), (88, 40), (95, 40)], 2.2),
    # up to the council lodge
    "north": ([(48, 34), (48, 27), (48, 22)], 2.0),
    # the camp paths
    "longtread": ([(42, 35), (36, 30), (31, 26)], 1.7),
    "thrall":    ([(54, 35), (60, 30), (66, 26)], 1.7),
    "sylvanas":  ([(27, 40), (23, 35), (19, 31)], 1.6),
    "eligor":    ([(27, 40), (24, 46), (21, 52)], 1.6),
    "velanthe":  ([(68, 40), (70, 36), (70, 33)], 1.6),
    "aldren":    ([(78, 40), (79, 33), (79, 27)], 1.6),
    "south":     ([(48, 46), (48, 54), (48, 64)], 2.0),
    "sring":     ([(27, 63), (36, 65), (48, 65), (58, 65), (68, 63)], 1.8),
    # the crafters' row: a lane off the east road, the stations along its north side
    "row":       ([(52, 42), (51, 47), (54, 51), (68, 51), (82, 51)], 1.8),
}
PLAZA = (CX, CY, 8.0, 6.0)

_RS = K.RoadSet(ROADS)
road_dist = _RS.dist

GAPS = [(2, 40, 5, 5), (93, 40, 5, 5)]
POND = (10, 62, 4.5, 3.0, 0.3, 0.9)               # the spring by the infirmary


def paved(gx, gy):
    cx, cy, rx, ry = PLAZA
    r = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
    return (1 - r) * min(rx, ry)


def cliff_field(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    p = 3.4
    sq = (np.abs(gx - 47.5) / 46.0) ** p + (np.abs(gy - 39.5) / 38.0) ** p
    inside = (1.0 - sq ** (1 / p)) * 16.0
    for (cx, cy, rx, ry) in GAPS:
        d = np.sqrt(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2)
        inside = np.maximum(inside, (1 - d) * min(rx, ry))
    inside = np.maximum(inside, road_dist(gx, gy) + 2.0)
    return -inside + 1.0 * _wob(gx, gy)


def water_fields(gx, gy):
    cx, cy, rx, ry, rot, ph = POND
    s = blob(gx, gy, cx, cy, rx, ry, rot, ph)
    return s, s - 1.9


def fields(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    sh, dp = water_fields(gx, gy)
    return dict(cliff=cliff_field(gx, gy), shallow=sh, deep=dp, deck=np.full(gx.shape, -9.0))


def tile_kind(gx, gy):
    return K.kind_from_fields(fields(gx, gy), np.shape(gx))


# ---- the eclipse, lying on the ground round the council fire (paint and light)
S = Shapes(W, H, 403)
_at = lambda r, a: (CX + r * math.cos(math.radians(a)), CY + r * 0.94 * math.sin(math.radians(a)))             # noqa: E731
DARK = S.ell(CX, CY, 13.5, 12.7, 0, 0.15, seed=1)
_streams = S.many([S.poly([_at(13.6, a - w), _at(17.5 + (i * 7) % 9, a + (i % 3 - 1) * 3), _at(13.6, a + w)], 0.35, seed=3 + i % 6) for i, (a, w) in enumerate(
    [(4, 9), (33, 7), (58, 10), (95, 8), (121, 11), (158, 8), (187, 10), (216, 7), (243, 11), (281, 9), (309, 8), (337, 10)])])
CORONA = (S.ring(CX, CY, 14.4, 2.0, 0.3, seed=2, squash=0.94) + _streams) - DARK
kit_zone(globals(), sunk=[(DARK, 0.7)],
         ground=[("umbra", ("deadwind/ground/dw_root_soil.png", 0.30), DARK, 6.0, 0.3, True), ("corona", ("mulgore/ground/na_mesa_clay.png", 1.55, 1.2, (1.2, 0.9, 0.62)), CORONA, 5.0, 0.5, True)],
         glows=[(CORONA, (255, 120, 50), 3.5, 0.5)])


# ---- painter config -----------------------------------------------------------------------------------
WATER = "lake"
BASE = {"dust": 0.7, "sparse": 0.55, "bone": 0.25}
PAINT = {
    # trodden camp ground round the fire and in every camp
    "camp":  [(48, 40, 16, 11, 1.0), (48, 22, 10, 6, 0.9), (30, 23, 9, 5, 0.8), (66, 23, 9, 5, 0.8),
              (19, 30, 7, 5, 0.8), (79, 24, 8, 5, 0.8), (70, 32, 7, 4, 0.8), (21, 50, 8, 5, 0.8),
              (25, 61, 8, 5, 0.8), (38, 62, 8, 4, 0.8), (54, 62, 8, 4, 0.8), (68, 60, 7, 4, 0.8),
              (68, 48, 16, 4, 0.9), (82, 40, 8, 7, 0.9), (13, 40, 7, 9, 0.8)],
    "hard":  [(48, 40, 7.0, 5.0, 0.9)],
    "dust":  [(86, 22, 7, 6, 0.5), (36, 74, 10, 4, 0.5)],
    "bone":  [(12, 52, 5, 4, 0.6), (16, 30, 4, 3, 0.5)],
    "tall":  [(14, 66, 7, 5, 0.6), (86, 62, 8, 7, 0.5), (12, 16, 7, 6, 0.5)],
}

#: Mulgore's people (tools/build_mulgore_people.py). Every spot checked walkable and reachable from the gates
#: (tools/qa_eclipsed_taurajo.py).
NPC_POSITIONS = {
    # ---- the war council and their camps: leader, general or ally, two guards
    "et_longtread": (30, 25), "et_hakan": (22, 25), "et_guard_bh_1": (26, 26), "et_guard_bh_2": (35, 25),
    "et_thrall": (66, 25), "et_guard_org_1": (62, 26), "et_guard_org_2": (70, 26),
    "et_sylvanas": (19, 31), "et_guard_uc_1": (15, 32), "et_guard_uc_2": (23, 32),
    "et_aldren": (79, 26), "et_ottavin": (85, 28), "et_guard_ae_1": (75, 27), "et_guard_ae_2": (82, 25),
    "et_velanthe": (70, 33), "et_guard_su_1": (66, 34), "et_guard_su_2": (73, 35),
    "et_eligor": (21, 52), "et_bertrand": (15, 50), "et_guard_ad_1": (18, 54), "et_guard_ad_2": (25, 53),
    "et_aelyra": (26, 62), "et_guard_er_1": (22, 64), "et_guard_er_2": (30, 64),
    "et_halyna": (38, 64), "et_guard_lq_1": (34, 66), "et_guard_lq_2": (42, 66),
    "et_rory": (54, 64), "et_danny": (60, 63), "et_guard_pf_1": (51, 66), "et_guard_pf_2": (57, 66),
    "et_ingrid": (68, 62), "et_guard_wk_1": (64, 64), "et_guard_wk_2": (72, 63),
    # ---- Act 2 (docs/mulgore_act2_plan.md): the five new allies in their leaders' camps (arriving after the Turn), and
    # Torvah Gloomwalker alone at his burnt tent by the wall (arriving after Hesk falls)
    "et_grenna": (73, 25), "et_merrit": (27, 31), "et_caelith": (75, 36), "et_keiko": (75, 62),
    "et_sylvorin": (32, 61), "et_torvah": (13, 22),
    # ---- Act 3 (docs/mulgore_act3_plan.md): Joel by the pyres with Bertrand, if you took him out of the cave, and
    # Rizzik Coinhook's stall by the supply crates (he follows the army in whichever way that went)
    "et_joel": (17, 46), "et_rizzik": (78, 46),
    # ---- Act 4: Joel at Rizzik's stall, in Rizzik's coat, if you took him (mq4_joels_stall)
    "na_joel_coat": (78, 46),
    # ---- Act 5: the field hospital (Dr. Osei), and the refugees coming through Velanthe's door
    "et_osei": (84, 40), "et_refugee_1": (70, 36), "et_refugee_2": (74, 38), "et_refugee_3": (83, 36),
    "et_refugee_4": (66, 40), "et_refugee_5": (70, 42), "et_refugee_6": (88, 43),
    # ---- Act 6: the Conclave's quartermaster by Velanthe's camp (the hand-over path), and the market row filling up
    "et_conclave_qm": (67, 29), "et_market_1": (60, 42), "et_market_2": (62, 45), "et_market_3": (56, 44),
    # ---- the wall
    "et_gate_sergeant": (11, 37),
    # ---- the services, by the east gate
    "et_innkeeper": (81, 37), "mailbox_et_innkeeper": (84, 37), "et_banker": (87, 37),
    "et_quartermaster": (85, 45),
    # ---- the crafters' row, each at their station
    "pt_et_herbs": (56, 49), "pt_et_enchant": (60, 49), "pt_et_wood": (64, 49), "pt_et_hide": (68, 49),
    "pt_et_smith": (72, 49), "pt_et_engineer": (76, 49), "pt_et_cook": (80, 49),
}
CHESTS = []

#: the gate is the gap in the palisade at y 37 to 43
GATE_Y = (37, 43)


def _wall():
    out = []
    for y in range(24, 61, 3):
        if GATE_Y[0] <= y <= GATE_Y[1]:
            continue
        xs = [x for x in range(0, 24) if tile_kind(np.array([[float(x)]]), np.array([[float(y)]]))[0, 0] != 3]
        if xs:
            out.append((xs[0] + 1, y))
    return out


def dress(L):
    P, B, D = L.prop, L.bld, L.dp

    # ================================================================= the heart: the council fire and lodge
    D("vot_fire_pit", CX, CY, 3, solid=False, road_ok=True)
    P("br_tauren_totem", CX, 35, 8, road_ok=True)
    D("vot_war_drum", 44, 41, 3)
    D("vot_war_drum", 52, 41, 3)
    for (x, y) in [(41, 35), (55, 35), (41, 46), (55, 46)]:
        B("mw_eclipse_brazier", x, y, 4, nudge=2)
    B("taurajo_lodge", 48, 21, 10)                     # the war council's hall
    for x in (42, 54):
        D("vot_war_banner", x, 23, 5)

    # ================================================================= the north: the tauren and the Horde
    # Longtread's camp: Cairne's elder at the roundhouse, Hakan's braves beside it
    B("elders_roundhouse", 30, 23, 8)
    B("mw_braves_war_tent", 21, 23, 7, nudge=2)
    P("br_tauren_totem", 26, 19, 7)
    P("br_tauren_totem", 35, 19, 7)
    D("vot_fire_pit", 26, 28, 2, solid=False)
    # Thrall's camp: the command tent, the Horde's banners, the weapons
    B("command_war_tent", 66, 23, 7, nudge=2)
    D("vot_war_banner", 61, 23, 5)
    D("vot_war_banner", 71, 23, 5)
    D("weapon_rack", 60, 27, 3)
    D("vot_fire_pit", 68, 28, 2, solid=False)

    # ================================================================= the east: the Aetherians and the Sunreach
    # Aldren's camp: the field pavilion, the war standards, Ottavin's engine and bench
    B("ae_field_pavilion", 78, 24, 7, nudge=2)
    B("ae_war_standard", 74, 24, 4, nudge=1)
    B("ae_war_standard", 83, 22, 4, nudge=1)
    B("mw_siege_engine_frame", 86, 25, 5, nudge=2)
    B("mw_engineer_bench", 83, 29, 3, nudge=2)
    B("ae_supply_crates", 68, 35, 3, nudge=2)        # off the door's ground (it was drawn through the arch)
    # Velanthe's camp: her command tent and the door she's building, not lit in Act 1
    B("be_command_tent", 70, 31, 6, nudge=2)
    B("mw_sunreach_portal_unlit", 77, 33, 5, nudge=2)
    for lm in L.z.landmarks:                 # lit once Act 4 opens it (ui/tilemap_renderer._landmark_key)
        if lm["sprite_key"].endswith("mw_sunreach_portal_unlit.png"):
            lm["after_quest"] = "mq4_the_door_opens"
            lm["after_sprite"] = "assets/buildings/mw_sunreach_portal_lit.png"
    B("be_guard_post", 65, 31, 3, nudge=1)
    B("tl_mana_cell_rack", 70, 37, 3, nudge=2)       # by the tent, clear of the door and its waystone
    # the services by the east gate: the inn's fire, the bank and mail, the quartermaster's post
    B("tau_bonfire_pavilion", 82, 35, 6, nudge=2)
    B("tau_trading_post", 86, 44, 5, nudge=2)
    D("vot_crate_stack", 89, 45, 3)
    P("br_hitching_trough", 88, 36, 3)
    D("vot_crate_stack", 77, 44, 3)

    # ================================================================= the crafters' row (south of the east road)
    # each trainer at their own station, in the order they stand
    B("mg_herb_stall", 56, 47, 3, nudge=1)
    B("tl_mana_cell_rack", 60, 47, 3, nudge=1)
    B("mg_woodpile", 64, 47, 3, nudge=1)
    B("mg_hide_rack", 68, 47, 3, nudge=1)
    B("di_forge_anvil", 72, 47, 3, nudge=1)
    B("kh_bench", 76, 47, 3, nudge=1)
    B("mg_tauren_cookfire", 80, 47, 3, nudge=1)
    B("tau_smithy", 74, 44, 4, nudge=2)                # the forge house behind the row
    B("tau_storehouse", 62, 44, 4, nudge=2)

    # ================================================================= the south: the Earthborn orders
    # Halyna's Liquidators: their tent, sandbags, Sasha's crew's instruments
    B("mw_liquidator_tent", 38, 62, 6, nudge=2)
    B("mw_sandbag_wall", 43, 60, 3, nudge=2)
    B("mw_rift_instruments", 33, 60, 3, nudge=2)
    # Rory's Pale Flame: the tent, the weapons, Danny's bedroll and letters
    B("mw_pale_flame_tent", 54, 62, 6, nudge=2)
    D("weapon_rack", 50, 61, 3, nudge=1)
    B("mw_letter_bedroll", 60, 61, 3, nudge=2)
    # Ingrid's Wakened: the tent, their banner, the cots where the dreams get written down
    B("mw_wakened_tent", 68, 60, 6, nudge=2)
    B("mg_wakened_banner", 64, 59, 4, nudge=1)
    B("mg_dream_cot", 73, 59, 3, nudge=2)
    D("vot_fire_pit", 68, 66, 2, solid=False)

    # ================================================================= the west: the wall, its pyres, the Dawn and the dead
    # THE WALL: a palisade down the west side, the gate in the middle, towers either side of it, the fighting
    # platforms behind the palisade near it. The ring's cliff is the rest of the wall.
    B("mw_palisade_tower", 6, 35, 7, nudge=2)
    B("mw_palisade_tower", 6, 47, 7, nudge=2)
    for (x, y) in _wall():
        if y < 33 or y > 48:
            B("mw_palisade_platform" if 24 <= y <= 58 else "tau_palisade", x, y, 4, nudge=1)
    for (x, y) in [(15, 37), (15, 44)]:                    # pyres burning the dead inside the gate
        D("vot_fire_pit", x, y, 3, solid=False)
    B("mw_mourning_totem", 18, 35, 4, nudge=2)
    # Eligor's Argent camp, by the pyres: the tent, Bertrand's altar, the biers waiting their turn
    B("mw_argent_tent", 21, 45, 6, nudge=2)
    B("mw_argent_altar", 15, 48, 3, nudge=2)
    B("mw_shrouded_bier", 13, 52, 3, nudge=2)
    B("mw_shrouded_bier", 10, 49, 3, nudge=2)
    B("mw_risen_pyre", 11, 56, 4, nudge=2)                  # where the camp burns what rose again
    # Sylvanas's Forsaken: the field tent, a deathguard post, the apothecaries' cauldrons
    B("ek_forsaken_field_tent", 19, 29, 6, nudge=2)
    B("orc_deathguard_post", 13, 29, 4, nudge=2)
    B("forsaken_cauldron_yard", 27, 28, 4, nudge=2)
    # Aelyra's Emerald camp, beside the infirmary and the spring
    B("mw_emerald_tent", 26, 60, 6, nudge=2)
    B("mg_circle_banner", 22, 59, 4, nudge=1)
    B("tau_herb_hut", 17, 63, 5, nudge=2)                   # the infirmary
    B("mg_druid_altar", 31, 58, 3, nudge=2)

    # ================================================================= the soldiers' tents behind the camps
    # every faction brought more people than its leader's tent holds; they sleep in the back rows
    B("tau_tent_medium", 22, 13, 5, nudge=2)
    B("tau_tent_small", 33, 12, 4, nudge=2)
    B("generic_tent_a", 62, 13, 4, nudge=2)
    B("generic_tent_b", 70, 12, 4, nudge=2)
    B("ae_soldier_tent", 80, 15, 4, nudge=2)
    B("dw_canvas_tent", 40, 72, 4, nudge=2)
    B("tl_research_tent", 70, 71, 4, nudge=2)
    # THE UNBROKEN HORN (Act 2): Torvah's burnt tent by the wall, one fire, nobody else's banners
    B("tau_tent_burned", 12, 20, 5, nudge=1)
    D("vot_fire_pit", 17, 22, 2, solid=False)
    P("br_tauren_totem", 8, 22, 6)
    # the corral where the war kodos are kept, south-east behind the row
    B("taurajo_stables", 84, 62, 6, nudge=2)
    P("br_hitching_trough", 78, 60, 3)

    # ================================================================= what grew here is dead
    P("br_kodo_skeleton", 36, 73, 4)
    for (x, y) in [(20, 8), (86, 16), (12, 70), (90, 56), (40, 12), (58, 74)]:
        P("br_dead_tree_vulture", x, y, 7)
    for (x, y) in [(16, 14), (80, 70), (24, 72), (90, 52), (56, 13)]:
        P("br_thorn_scrub", x, y, 3)
    for (x, y) in [(86, 12), (8, 26)]:
        P("br_sandstone_boulders", x, y, 4)


#: the districts (names for the camp's parts under the eclipse)
SUBZONES = [
    ("Eclipsed Taurajo", 0, 0, 96, 80, None),
    ("The War Council", 38, 12, 20, 16, None),
    ("Longtread's Roundhouse", 14, 12, 24, 18, None),
    ("The Horde Camp", 58, 12, 18, 18, None),
    ("The Aetherian Camp", 72, 12, 24, 22, None),
    ("The Sunreach Camp", 62, 28, 18, 10, None),
    ("The Council Fire", 36, 30, 24, 18, None),
    ("The East Gate", 78, 32, 18, 16, None),
    ("The Crafters' Row", 52, 42, 32, 12, None),
    ("The West Wall", 0, 14, 12, 52, None),
    ("The Pyre Circle", 12, 34, 16, 24, None),
    ("The Forsaken Camp", 8, 22, 24, 12, None),
    ("The Infirmary", 4, 56, 30, 20, None),
    ("The Earthborn Camps", 32, 54, 46, 20, None),
]


def grade(im):
    """The eclipse over the ground: darker, drained of colour and pushed toward dried red (the bake's own grade, so the
    ground reads as Mulgore's before any light is laid over it)."""
    a = np.asarray(im).astype(np.float32) / 255.0
    lum = a @ np.array([0.30, 0.59, 0.11], np.float32)
    a = a * 0.45 + lum[..., None] * 0.55                       # drain most of the colour
    a = a * np.array([0.78, 0.42, 0.36], np.float32)            # dark, toward dried red-brown
    a = np.clip(a * 1.05, 0, 1) ** 1.12
    from PIL import Image as _I
    return _I.fromarray((a * 255).astype(np.uint8))


def build_layout():
    return K.build(sys.modules[__name__])


def generate_eclipsed_taurajo():
    L = build_layout()
    K.register_baked(L.zone, sys.modules[__name__])
    return L.zone
