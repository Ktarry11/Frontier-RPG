"""
Hand-built THE ASCENDANT SPIRE, level 60: the second of the two dungeons in the Citadel of Ascent on the Ascendant
Bastions, and the Ascendancy's command. Its door is the citadel's north gate, the tall white gate under the keep
(tools/handbuilt_worldtree_ascendant_bastions.PORTALS (160,54)). The Gravity Foundry (56-58) is the south gate.

Kyle, 21 Nov 2026: "For the Bastion, let's have a 'Hellfire Citadel' like style. We can have a lvl 56-58 and a lvl
60 dungeon. Both into one mega structure but different entrances. Each dungeon will have around 8-9 bosss over two
floors." The Foundry is where the Ascendancy builds; the Spire is where it gives orders. Ascendant-General Maelis Ardane
isn't here (she's the Fading Firmament's): her right hand is, and he's the last fight.

Rebuilt 22 Dec 2026 on tools/cave_kit.py (it was cream floor with a chair in the corner). What you remember: downstairs, every cage in the
Inquisitorium is turned to face the one chair. Upstairs, there are two seats in the Sanctum, and the Exarch isn't sitting in the big one.

THE HALLS OF ASCENT (180x150), 60. In at the top from the north gate, out by the great stair at the bottom.
    the Muster Yard (Kaine Vorr drills his recruits) -> west down the Lancer Halls (Aris Thane rides the length of
    them) or east along the Storm Gallery, open to the sky (the Storm Choir) -> either way round into the Inquisitorium
    (Seren Vash) -> the great stair up. The Burning Archive stands in the storm-well in the middle, at the end of one bridge off the
    Inquisitorium's north door, and its Censor is optional.
        1 Drillmaster Kaine Vorr          the drill: shield wall, and he calls his recruits in
        2 Lance-Commander Aris Thane      mounted: the charge down the hall, and the lance through the front line
        3 The Storm Choir                 three callers, one voice: the storm builds while they sing
        4 Archivist-Censor Mallen Roe     (optional) burns what he's told to, and you with it
        5 High Inquisitor Seren Vash      the censer, the question, and the cell for whoever won't answer

THE COMMAND SPIRE (180x150), 60. Up the stair into the top of the keep.
    the Stair Head -> the Aegis Hall (the Aegis Engine) -> west to the War Room (Dravin Kell at the map table) or east
    along the Guard's Walk (Corvo and Lysse, the Exarch's own guard) -> either way up into the Exarch's Sanctum, under
    the open sky -> the fast exit down to the parade ground
        6 The Aegis Engine                the shield over the whole keep: drones, and a dome you fight inside
        7 Warmarshal Dravin Kell          calls the guns: bombardment, and orders for whoever's left standing
        8 The Ascendant Guard             Corvo and Lysse, one fight: shield and blade
        9 Exarch Lucan Thessaly           the general's right hand: crystal, light, and the sky itself

HARD CONTRACTS (world/portal_manager.py)
  DOOR (90,1) <-> the Bastions' north gate (160,54)
  STAIR_DOWN (90,147) on the Halls of Ascent <-> STAIR_UP (90,147) on the Command Spire
  FAST_EXIT (90,2) on the Command Spire -> the Bastions, past the Exarch
"""
import math

from tools.cave_kit import CaveKit, lobes, rect, room

NAME = "The Ascendant Spire"
HALLS, COMMAND = NAME, "The Ascendant Spire: The Command Spire"
FLOORS = (HALLS, COMMAND)
BAKED = {HALLS: "assets/tiles/sky/baked_ascendant_spire", COMMAND: "assets/tiles/sky/baked_command_spire"}
REGION = "The Ascendant Bastions"
DESC = {
    HALLS: "The halls inside the Citadel of Ascent's keep, where the Ascendancy drills its lancers, sings up its "
           "storms and questions whoever it's caught.",
    COMMAND: "The top of the keep, the Ascendancy's command, where the general's right hand gives her orders.",
}
DOOR = (90, 1)
STAIR_DOWN = (90, 147)
STAIR_UP = (90, 147)
FAST_EXIT = (90, 2)
G = "sky/ground/"
_quiet = dict(edge=[], bits=[])
#: every cage in the room's turned to face the chair
_cages = [("ab_cage", round(90 + 27 * math.cos(math.radians(d))), round(122 + 15 * math.sin(math.radians(d))), 4, "core") for d in (150, 170, 190, 210, 232, 308, 330, 350, 10, 30)]
_ranks = [("ab_training_dummy", x, y, 3, "core") for y in (11, 17) for x in (58, 64, 70, 76, 104, 110, 116, 122)] + [("ab_training_dummy", x, y, 3, "core") for y in (24, 30) for x in (58, 64, 70, 110, 116, 122)]
_AIR = dict(shade={"layer": "shade_cave_vignette", "strength": 0.18}, light={"layer": "light_crystal_cave", "strength": 0.12, "breathe": 0.25})

PLANS = {
    HALLS: dict(
        seed=561, slug="ascendant_spire", door=DOOR, start=(90, 6), more_doors=[STAIR_DOWN],
        rooms={"_under_well": room(rect(46, 36, 134, 102), "storm", **_quiet), "The Muster Yard": room(rect(50, 4, 130, 36, 3), "parade", edge=[("ab_armour_rack", 4), ("ab_standard", 5)]),
               "The Lancer Halls": room(rect(8, 18, 46, 108, 3), "paving", edge=[("ab_lance_rack", 4), ("ab_knight_statue", 6), ("ab_standard", 5)]), "_lane": room(rect(22, 24, 32, 103), "lane", **_quiet),
               "The Storm Gallery": room(rect(134, 14, 173, 108, 3), "balcony", edge=[("ab_storm_pillar", 6), ("ab_sky_window", 6)]), "_open": room(rect(163, 20, 172, 102), "storm", **_quiet),
               "The Burning Archive": room(rect(66, 46, 114, 84, 6), "boards", "shelf", edge=[("ab_plate_shelves", 5), ("ab_plate_shelves", 5), ("cs_scroll_crate", 3)]), "_burnt": room(lobes((90, 63, 14, 9)), "ash", **_quiet),
               "The Inquisitorium": room(rect(54, 102, 126, 143, 3), "slate", "black", edge=[("ab_scroll_brazier", 4), ("ab_standard", 5)]), "_c1": room(rect(48, 42, 58, 53, 1), "paving", **_quiet), "_c2": room(rect(122, 42, 132, 53, 1), "balcony", **_quiet), "_c3": room(rect(132, 124, 144, 138, 1), "slate", "black", **_quiet)},
        links=[([(54, 22), (40, 22)], 10, "parade"), ([(126, 22), (140, 22)], 10, "parade"), ([(27, 104), (27, 122), (58, 122)], 9, "paving"), ([(150, 104), (150, 122), (122, 122)], 9, "balcony"), ([(90, 106), (90, 80)], 8, "boards"), ([(90, 140), (90, 148)], 8, "slate"),
               ([(42, 47), (52, 47)], 5, "paving"), ([(138, 47), (128, 47)], 5, "balcony"), ([(122, 131), (136, 131)], 5, "slate")],
        solid_floors=("storm",), glows=[("storm", (150, 170, 255), 3.0, .34), ("slate", (90, 160, 255), 1.4, .08)],
        floors={"parade": (G + "ab_parade_flags", .82), "paving": (G + "ae_grand_paving", .80), "lane": (G + "ae_royal_carpet", .84), "balcony": (G + "ae_cracked_paving", .80), "boards": (G + "ab_archive_boards", .84), "ash": ("desolace/ground/ds_ash_cracked", .56), "slate": (G + "ab_rune_slate", 1.0), "storm": (G + "sk_cloud_storm", .72)},
        walls={"wall": (G + "ab_wall_white_gold", .62), "black": (G + "ab_wall_black_stone", .85), "shelf": (G + "ab_wall_shelves", .72)}, cfg=dict(ao=0.34, lip_col=(0.85, 0.9, 1.0), deep_dark=0.34, foam_col=(230, 240, 255)),
        bosses=[(90, 27, "Drillmaster Kaine Vorr"), (27, 90, "Lance-Commander Aris Thane"), (149, 60, "The Storm Choir"), (90, 62, "Archivist-Censor Mallen Roe"), (90, 131, "High Inquisitor Seren Vash")], final="High Inquisitor Seren Vash", chests=[(53, 46), (127, 46), (139, 130)],
        dressing=_ranks + _cages + [("ab_interrogation_chair", 90, 122, 6, "core"), *[("ab_scroll_brazier", x, y, 4, "core") for x, y in ((78, 57), (102, 57), (78, 70), (102, 70))], ("ab_lectern", 90, 55, 4, "core"), *[("cs_floating_books", x, y, 4, "wall") for x, y in ((60, 62), (120, 58), (58, 78), (122, 76))],
                                    *[("ab_storm_pillar", 160, y, 8, "core") for y in (30, 50, 70, 90)], *[("ae_winged_column", x, y, 8, "core") for x in (16, 38) for y in (34, 52, 70)], ("ab_banquet_table", 140, 98, 4, "core"), ("ae_storm_collector", 141, 34, 6, "core"), ("ae_storm_collector", 141, 80, 6, "core")],
        effects=dict(**_AIR, particles={"sprites": ["p_mote_holy", "p_dust_puff"], "count": 4, "size": 0.3, "fall": 0, "wind": 2, "sway": 6, "spin": 0}),
        packs=[
            (60, [(72, 22, "Spire Recruit"), (76, 24, "Spire Recruit"), (74, 18, "Spire Drill Sergeant")]),
            (60, [(108, 22, "Spire Recruit"), (104, 24, "Spire Recruit"), (106, 18, "Spire Drill Sergeant")]),
            (60, [(27, 30, "Spire Lancer"), (22, 34, "Spire Lancer"), (32, 34, "Mounted Spire Lancer")]),
            (60, [(27, 50, "Mounted Spire Lancer"), (22, 56, "Spire Lancer")]),
            (60, [(27, 70, "Spire Lancer"), (32, 74, "Mounted Spire Lancer"), (22, 74, "Spire Drill Sergeant")]),
            (60, [(148, 28, "Storm Chorister"), (144, 32, "Spire Warden"), (152, 32, "Storm Chorister")]),
            (60, [(146, 46, "Bound Storm"), (152, 46, "Bound Storm")]),
            (60, [(148, 78, "Storm Chorister"), (144, 84, "Bound Storm"), (152, 84, "Spire Warden")]),
            (60, [(74, 76, "Ash-Page Wisp"), (78, 80, "Ash-Page Wisp"), (72, 72, "Spire Inquisitor")]),
            (60, [(106, 76, "Ash-Page Wisp"), (102, 80, "Spire Warden"), (108, 72, "Spire Inquisitor")]),
            (60, [(76, 108, "Spire Inquisitor"), (80, 112, "Spire Warden"), (72, 112, "Spire Inquisitor")]),
            (60, [(104, 108, "Spire Inquisitor"), (100, 112, "Spire Warden"), (108, 112, "Spire Warden")]),
            (60, [(40, 120, "Spire Lancer"), (46, 120, "Spire Warden")]),
            (60, [(134, 120, "Storm Chorister"), (128, 120, "Spire Warden")]),
        ]),
    COMMAND: dict(
        seed=602, slug="command_spire", door=STAIR_UP, start=(90, 142), more_doors=[FAST_EXIT],
        rooms={"_under_sky": room(rect(20, 2, 160, 50), "sky", **_quiet), "The Stair Head": room(rect(66, 122, 114, 147, 3), "marble", edge=[("ab_knight_statue", 6), ("ab_standard", 5)]), "The Aegis Hall": room(lobes((90, 97, 29, 19)), "marble", edge=[("ab_shield_dome", 5), ("ab_test_core", 5)]), "_ward": room(lobes((90, 96, 19, 12)), "rune", **_quiet),
               "The War Room": room(rect(8, 56, 58, 107, 3), "carpet", edge=[("ab_officer_chair", 4), ("ab_standard", 5), ("ae_star_globe", 5), ("ab_plate_shelves", 5)]), "_map": room(rect(19, 68, 47, 94), "chart", **_quiet),
               "The Guard's Walk": room(rect(122, 36, 172, 107, 3), "black", edge=[("ab_knight_statue", 7), ("ab_armour_rack", 4)]), "_aisle": room(rect(142, 40, 152, 104), "aisle", **_quiet),
               "The Exarch's Sanctum": room(rect(38, 6, 142, 40, 6), "gold", edge=[]), "_dais": room(rect(70, 7, 110, 18, 2), "marble", **_quiet), "_c1": room(rect(3, 116, 16, 130, 1), "marble", **_quiet), "_c2": room(rect(163, 116, 176, 130, 1), "black", **_quiet), "_c3": room(rect(160, 5, 174, 18, 1), "marble", **_quiet)},
        links=[([(90, 126), (90, 110)], 10, "marble"), ([(66, 98), (54, 98)], 9, "marble"), ([(114, 98), (126, 98)], 9, "marble"), ([(30, 60), (30, 28), (46, 28)], 9, "marble"), ([(147, 40), (147, 28), (134, 28)], 9, "marble"), ([(90, 10), (90, 1)], 6, "marble"), ([(12, 104), (10, 120)], 5, "marble"), ([(168, 104), (170, 120)], 5, "black"), ([(138, 16), (164, 12)], 5, "marble")],
        solid_floors=("sky",), glows=[("rune", (120, 200, 255), 2.4, .22), ("sky", (190, 215, 255), 2.6, .20)],
        floors={"sky": (G + "sk_cloud_shadow", .86), "marble": (G + "ae_palace_marble", .74), "rune": (G + "ae_rune_floor", .82), "carpet": (G + "ab_blue_carpet", .78), "chart": (G + "ae_star_floor", .88), "black": (G + "ab_gold_black_marble", .92), "gold": (G + "ae_gold_floor", .66), "aisle": (G + "ae_royal_carpet", .84)},
        walls={"wall": (G + "ab_wall_blue_tile", .66)}, cfg=dict(ao=0.34, lip_col=(0.85, 0.95, 1.0), deep_dark=0.32, foam_col=(230, 245, 255)),
        bosses=[(90, 95, "The Aegis Engine"), (32, 74, "Warmarshal Dravin Kell"), (142, 58, "Ascendant Guard Corvo"), (92, 23, "Exarch Lucan Thessaly")], final="Exarch Lucan Thessaly", chests=[(9, 125), (170, 125), (168, 11)],
        dressing=[("ab_war_table", 33, 84, 7, "core"), *[("ab_officer_chair", x, y, 4, "core") for x, y in ((23, 82), (43, 82), (26, 91), (40, 91))], ("ab_banquet_table", 20, 100, 4, "core"), ("ab_banquet_table", 46, 100, 4, "core"), ("ae_nav_table", 48, 64, 5, "core"), ("ae_astrolabe", 14, 64, 5, "core"),
                  *[("ae_winged_column", x, y, 9, "core") for x in (134, 160) for y in (50, 66, 82, 98)], *[("ae_winged_column", x, y, 9, "core") for x in (52, 66, 114, 128) for y in (16, 36)], ("ae_golden_throne", 79, 14, 10, "core"), ("ab_command_seat", 101, 14, 5, "core"), ("ab_vault_door", 122, 9, 6, "core"),
                  ("ae_deck_cannon", 46, 13, 5, "core"), ("ae_great_telescope", 134, 13, 6, "core"), ("ab_storm_pillar", 44, 34, 7, "core"), ("ab_storm_pillar", 137, 36, 7, "core"), *[("ab_shield_dome", x, y, 5, "core") for x, y in ((76, 91), (104, 91), (76, 105), (104, 105))],
                  ("sk_cloud_bank", 70, 47, 8, "wall"), ("sk_cloud_bank", 108, 48, 8, "wall"), ("sk_cloud_wisp", 90, 46, 6, "wall"), ("ae_airship_war", 26, 14, 11, "wall"), ("sk_cloud_bank", 152, 24, 6, "wall")],
        effects=dict(**_AIR, particles={"sprites": ["p_mote_holy"], "count": 5, "size": 0.3, "fall": -1, "wind": 1, "sway": 6, "spin": 0}),
        packs=[
            (60, [(80, 134, "Ascendant Honour Guard"), (84, 136, "Aegis Drone"), (78, 138, "Ascendant Honour Guard")]),
            (60, [(100, 134, "Ascendant Honour Guard"), (96, 136, "Aegis Drone"), (102, 138, "Ascendant Battle-Mage")]),
            (60, [(74, 102, "Aegis Drone"), (78, 104, "Aegis Drone"), (72, 106, "Ascendant Battle-Mage")]),
            (60, [(106, 102, "Aegis Drone"), (102, 104, "Aegis Drone"), (108, 106, "Ascendant Honour Guard")]),
            (60, [(20, 92, "War-Room Strategist"), (26, 94, "Ascendant Honour Guard"), (16, 96, "War-Room Strategist")]),
            (60, [(46, 70, "War-Room Strategist"), (48, 76, "Ascendant Honour Guard")]),
            (60, [(30, 40, "Ascendant Honour Guard"), (30, 48, "Ascendant Battle-Mage")]),
            (60, [(140, 94, "Ascendant Honour Guard"), (146, 94, "Exarch's Sentinel"), (152, 94, "Ascendant Honour Guard")]),
            (60, [(140, 74, "Ascendant Battle-Mage"), (152, 74, "Exarch's Sentinel")]),
            (60, [(147, 34, "Exarch's Sentinel"), (147, 28, "Ascendant Battle-Mage")]),
            (60, [(64, 20, "Ascendant Battle-Mage"), (68, 24, "Exarch's Sentinel"), (70, 18, "Ascendant Battle-Mage")]),
            (60, [(116, 20, "Ascendant Battle-Mage"), (112, 24, "Exarch's Sentinel"), (110, 18, "Ascendant Honour Guard")]),
        ]),
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, baked=BAKED[_n], size=(180, 150), desc=DESC[_n], bits=[])
PLANS[COMMAND]["pack"] = {"Ascendant Guard Corvo": [(154, 58, "Ascendant Guard Lysse")]}
KIT = CaveKit("ascendant_spire", PLANS)
BOSSES = KIT.BOSSES
FLOOR = PLANS


def build_floor(name):
    return KIT.build(name)


def generate(name):
    zone = KIT.generate(name)
    if name == COMMAND:                                     # the Exarch's own guard: they fight as one
        zone.boss_pack = {k: list(v) for k, v in PLANS[COMMAND]["pack"].items()}
    return zone


def generate_halls():
    return generate(HALLS)


def generate_command():
    return generate(COMMAND)


def trash(name):
    """The packs as (x, y, creature, level), for the content builder."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in PLANS[name]["packs"]]


if __name__ == "__main__":
    for n in FLOORS:
        z = generate(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in KIT.E.SKIPPED if k[0] == n])
