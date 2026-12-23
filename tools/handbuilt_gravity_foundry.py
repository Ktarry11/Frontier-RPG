"""
Hand-built THE GRAVITY FOUNDRY, levels 56-58: the first of the two dungeons in the Citadel of Ascent, the Ascendancy's
fortress on the Ascendant Bastions. Its door is the citadel's south gate, the bronze foundry gate off the parade ground
(tools/handbuilt_worldtree_ascendant_bastions.PORTALS (160,124)). The Ascendant Spire (60) is the north gate.

Kyle, 21 Nov 2026: "For the Bastion, let's have a 'Hellfire Citadel' like style. We can have a lvl 56-58 and a lvl
60 dungeon. Both into one mega structure but different entrances. Each dungeon will have around 8-9 bosss over two
floors." And from before: "hallway simulators are boring and uninspired", and "aurelion is ancient, we are new". The
citadel was a scholar house's college before the Ascendancy took it, and the foundry under it was the college's
workshop. The Ascendancy kept the halls and changed what's made in them: every construct on the Bastions was poured
here, and below, in the Keelworks, they're building the engine for the first warship.

THE FOUNDRY HALLS (180x140), 56-57. In from the south gate, out by the lift behind the Foundry-Master.
    the Intake (the crystal carts come in; Brannoc Teal holds the hall) -> west to the Casting Floor (the pour, and
    the Slag Colossus that climbs out of it) or east to the Quench Halls (the Pourmasters) -> either way up into the
    Assembly Ring round the assembly pit -> the Overseer's Gallery, where Cassor Vane watches it all -> the lift down.
    The Testing Hall (Prototype Nine) is off the Quench Halls, and optional. The Casting Floor's back stair runs
    straight up to the Gallery, so the floor is two loops.
        1 Intake-Warden Brannoc Teal   the officer at the door: a construct hound, and he calls the guard
        2 The Slag Colossus            cooling slag that climbs out of the pour: burns, and slows as it cools
        3 Pourmasters Ilka and Dov     twins, one fight: she pours molten crystal, he quenches it ice-cold
        4 Prototype Nine (optional)    the construct nobody's ever switched off: throws back what's cast at it
        5 Foundry-Master Cassor Vane   the master engineer: gravity stones, and he drops the ceiling on you

THE KEELWORKS (180x150), 57-58. Down the lift into the dry-dock where the first warship's engine is being built.
    the Lift Landing -> west over the Gantry Walks (Dessa Marn on the platform over the drop) or east through the
    Gravity Chamber (Iselle Varr among the pits) -> either way down into the Core Vault (the Coreless) -> the Great
    Slip, where the warship sits on its keel and the Warheart wakes -> the fast exit out to the parade ground
        6 Gantry-Chief Dessa Marn      the bomb-crystals, and the little bomber at her shoulder
        7 Gravity-Wright Iselle Varr   lifts the floor out from under you and drops it again
        8 The Coreless                 an engine core with no ship: unstable, and it overloads
        9 The Warheart                 the first warship's heart, awake: cannons, and the engine burns hotter

Rebuilt 22 Dec 2026 on tools/cave_kit.py. What you remember: the pour. It leaves the crucible orange, runs down the middle of the hall beside
you, goes into the assembly pit, and comes out the other side blue and cold. Downstairs there's a warship.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (90,138) <-> the Bastions' south gate (160,124)
  STAIR_DOWN (90,3) on the Foundry Halls <-> STAIR_UP (90,2) on the Keelworks
  FAST_EXIT (176,136) on the Keelworks -> the Bastions, past the Warheart
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "The Gravity Foundry"
HALLS, KEEL = NAME, "The Gravity Foundry: The Keelworks"
FLOORS = (HALLS, KEEL)
SLUG = {HALLS: "gravity_foundry", KEEL: "keelworks"}
BAKED = {HALLS: "assets/tiles/sky/baked_gravity_foundry", KEEL: "assets/tiles/sky/baked_keelworks"}
REGION = "The Ascendant Bastions"
DESC = {
    HALLS: "The foundry under the Citadel of Ascent: a scholar house's old workshops, where the Ascendancy pours its "
           "constructs.",
    KEEL: "The dry-dock under the foundry, where the Ascendancy is building the engine for its first warship.",
}
DOOR = (90, 138)
STAIR_DOWN = (90, 3)
STAIR_UP = (90, 2)
FAST_EXIT = (176, 136)
EFFECTS = {f: dict(shade={"layer": "shade_cave_vignette", "strength": 0.34}, light={"layer": "light_ember_underglow", "strength": 0.14, "breathe": 0.2},
                   particles={"sprites": ["p_ember"] if f == HALLS else ["p_mote_arcane"], "count": 4, "size": 0.3, "fall": -2, "wind": 0, "sway": 5, "spin": 0})
           for f in FLOORS}
DS, CG, SK, UD, GV = "desolace/ground/ds_", "caelora/ground/cs_", "sky/ground/", "underdark/materials/ud_", "glittervein/_materials/"
_quiet = dict(edge=[], bits=[])


def _ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


_FORGE = [("ab_slag_heap", 4), ("ab_rivet_bin", 3), ("ab_casting_mould", 4), ("ab_limb_rack", 4)]
_COLD = [("ab_workbench", 4), ("ab_crystal_lathe", 4), ("ab_plate_shelves", 5), ("ab_rivet_bin", 3)]
_DOCK = [("ae_supply_crates", 5), ("ab_chain_coil", 3), ("ab_rivet_bin", 3), ("ae_ammo_rack", 4)]
PLANS = {
    HALLS: dict(
        seed=1561, size=(180, 140), door=DOOR, start=(90, 134), more_doors=[STAIR_DOWN],
        rooms={"The Intake": room(rect(62, 104, 118, 137, 5), "plates", edge=_DOCK), "The Casting Floor": room(rect(6, 66, 58, 126, 6), "slag", edge=_FORGE), "The Quench Halls": room(rect(122, 66, 156, 126, 6), "iron", edge=_COLD), "The Testing Hall": room(rect(163, 58, 177, 108, 2), "iron", edge=[]),
               "The Assembly Ring": room(lobes((90, 58, 30, 22)), "plates", edge=[("ab_limb_rack", 4), ("ab_assembly_cradle", 6), ("ae_gear_bank", 5)]), "The Overseer's Gallery": room(poly((52, 6), (60, 3), (120, 3), (128, 6), (132, 16), (124, 30), (56, 30), (48, 16)), "bronze", edge=[]),
               "_pour": room(lobes((32, 102, 14, 13)), "molten", **_quiet), "_m1": room(rect(30, 56, 34, 92, 0), "molten", **_quiet), "_m2": room(rect(30, 56, 82, 59, 0), "molten", **_quiet), "_pit": room(lobes((90, 58, 11, 8)), "molten", **_quiet), "_pitc": room(poly((91, 49), (102, 53), (102, 63), (91, 67)), "cold", **_quiet), "_k2": room(rect(98, 56, 141, 59, 0), "cold", **_quiet), "_k1": room(rect(138, 56, 141, 92, 0), "cold", **_quiet), "_quench": room(rect(130, 90, 148, 112, 3), "cold", **_quiet),
               "_br1": room(rect(64, 54, 70, 61, 0), "bronze", **_quiet), "_br2": room(rect(110, 54, 116, 61, 0), "bronze", **_quiet), "_br3": room(rect(28, 76, 36, 81, 0), "bronze", **_quiet), "_br4": room(rect(136, 76, 143, 81, 0), "bronze", **_quiet), "_rails": room(rect(80, 108, 101, 132, 0), "rail", **_quiet),
               "_c1": room(rect(4, 34, 14, 42, 1), "iron", **_quiet), "_c2": room(rect(142, 8, 153, 17, 1), "iron", **_quiet), "_c3": room(rect(66, 86, 77, 94, 1), "iron", **_quiet)},
        links=[([(90, 137), (90, 130)], 9, "plates"), ([(66, 120), (54, 120)], 11, "plates"), ([(114, 120), (126, 120)], 11, "plates"), ([(152, 84), (166, 84)], 8, "iron"), ([(32, 72), (32, 57), (70, 57)], 16, "slag"), ([(139, 72), (139, 57), (110, 57)], 16, "iron"), ([(90, 40), (90, 26)], 13, "bronze"), ([(12, 70), (12, 16), (54, 16)], 8, "iron"), ([(90, 6), (90, 3)], 8, "bronze"), ([(12, 38), (8, 38)], 6, "iron"), ([(128, 14), (146, 13)], 6, "iron"), ([(56, 98), (72, 91)], 6, "iron")],
        solid_floors=("molten", "cold"), glows=[("molten", (255, 140, 40), 4.0, .46), ("cold", (90, 180, 255), 3.4, .36)],
        floors={"plates": (SK + "ae_engine_plates", .92), "slag": (SK + "ab_slag_stone", .66), "iron": (SK + "ab_iron_plates", 1.05), "bronze": (SK + "ae_bronze_floor", .74), "rail": (SK + "ab_rail_floor", .90), "molten": (SK + "ab_molten_crystal", 1.0), "cold": (SK + "ab_quench_water", 1.0)}, walls={"wall": (SK + "ab_wall_vent_brick", .60)}, cfg=dict(ao=0.40, lip_col=(0.72, 0.58, 0.40), deep_dark=0.40, foam_col=(255, 210, 150)),
        bosses=[(90, 112, "Intake-Warden Brannoc Teal"), (18, 86, "The Slag Colossus"), (134, 70, "Pourmaster Ilka"), (170, 68, "Prototype Nine"), (90, 14, "Foundry-Master Cassor Vane")], final="Foundry-Master Cassor Vane", pack={"Pourmaster Ilka": [(146, 70, "Pourmaster Dov")]}, chests=[(8, 37), (148, 12), (71, 90)],
        dressing=[*_rows("ab_ore_cart", 4, (83, 98), (112, 128), False), ("ab_crucible", 32, 88, 10, "wall"), ("ab_furnace", 14, 72, 9, "core"), ("ab_furnace", 48, 72, 9, "core"), ("ab_crane", 50, 110, 8, "core"), ("ab_casting_mould", 50, 98, 5, "core"), ("ab_casting_mould", 14, 116, 5, "core"), *[("ab_casting_mould", x, y, 5, "core") for x, y in ((26, 120), (40, 120))],
                  *[("ab_limb_rack", x, y, 4, "wall") for x, y in ((135, 97), (143, 97), (135, 106), (143, 106))], ("ab_quench_tank", 127, 118, 5, "core"), ("ab_quench_tank", 151, 118, 5, "core"), ("ae_shield_pylon", 170, 102, 7, "core"), ("ab_broken_construct", 166, 90, 4, "core"), ("ab_broken_construct", 174, 78, 4, "core"), ("ab_broken_construct", 166, 76, 4, "core"), ("ab_training_dummy", 174, 94, 4, "core"),
                  *_ring("ab_assembly_cradle", 7, 90, 58, 20, 15, (45, 135, 225, 315)), *_rows("ae_guard_statue", 8, (62, 76, 104, 118), (24,)), ("ae_crystal_engine", 62, 11, 8, "core"), ("ae_bridge_console", 90, 8, 6, "core"), ("ab_workbench", 118, 11, 5, "core"), ("ab_standard", 80, 8, 6, "core"), ("ab_standard", 100, 8, 6, "core")]),
    KEEL: dict(
        seed=1571, size=(180, 150), door=STAIR_UP, start=(90, 7), more_doors=[FAST_EXIT],
        rooms={"The Lift Landing": room(rect(66, 4, 114, 27, 4), "plates", edge=_DOCK), "The Gantry Walks": room(rect(4, 18, 68, 86, 3), "iron", edge=[]), "The Gravity Chamber": room(rect(112, 18, 176, 86, 5), "bronze", edge=[]), "The Core Vault": room(lobes((90, 104, 32, 19)), "plates", edge=[("ab_test_core", 5), ("ae_gauge_panel", 5), ("ae_engine_pylon", 6)]), "The Great Slip": room(rect(6, 122, 172, 148, 5), "iron", edge=[]),
               "_dropw": room(rect(14, 28, 58, 76, 2), "sky", **_quiet), "_g1": room(rect(32, 26, 40, 78, 0), "iron", **_quiet), "_g2": room(rect(12, 48, 60, 55, 0), "iron", **_quiet), "_g3": room(lobes((36, 52, 10, 8)), "hazard", **_quiet),
               **{f"_p{i}": room(lobes(p), "well", **_quiet) for i, p in enumerate([(128, 34, 8, 6), (160, 34, 8, 6), (128, 70, 8, 6), (160, 70, 8, 6)])}, "_core": room(lobes((90, 106, 9, 6)), "well", **_quiet), "_slip": room(poly((46, 134), (54, 129), (120, 129), (136, 136), (120, 143), (54, 143), (46, 139)), "sky", **_quiet),
               "_c1": room(rect(4, 98, 15, 107, 1), "iron", **_quiet), "_c2": room(rect(164, 98, 175, 107, 1), "bronze", **_quiet), "_c3": room(rect(134, 106, 145, 114, 1), "iron", **_quiet)},
        links=[([(70, 14), (36, 14), (36, 24)], 10, "iron"), ([(110, 14), (144, 14), (144, 24)], 10, "bronze"), ([(36, 82), (36, 104), (66, 104)], 11, "iron"), ([(144, 82), (144, 98), (114, 102)], 11, "bronze"), ([(90, 118), (90, 126)], 15, "plates"), ([(168, 136), (176, 136)], 7, "iron"), ([(10, 82), (9, 100)], 6, "iron"), ([(170, 82), (170, 100)], 6, "bronze"), ([(140, 124), (140, 112)], 6, "iron")],
        solid_floors=("sky", "well"), glows=[("sky", (150, 190, 255), 2.6, .20), ("well", (120, 120, 255), 3.4, .36)],
        floors={"plates": (SK + "ae_engine_plates", .92), "iron": (SK + "ab_iron_plates", 1.05), "bronze": (SK + "ae_bronze_floor", .70), "hazard": (SK + "ab_hazard_bronze", .80), "sky": (SK + "sk_cloud_shadow", .86), "well": (SK + "ae_gravity_well", 1.15)}, walls={"wall": (SK + "ab_wall_gearwork", .50)}, cfg=dict(ao=0.40, lip_col=(0.70, 0.60, 0.44), deep_dark=0.40, foam_col=(180, 200, 250)),
        bosses=[(36, 52, "Gantry-Chief Dessa Marn"), (144, 52, "Gravity-Wright Iselle Varr"), (90, 94, "The Coreless"), (90, 126, "The Warheart")], final="The Warheart", chests=[(9, 102), (169, 102), (140, 109)],
        dressing=[("ae_gravity_lift", 102, 12, 9, "core"), ("ab_crane", 78, 12, 7, "core"), *_rows("ab_gantry_pillar", 9, (9, 63), (26, 80)), *_rows("ae_crystal_crates", 4, (22, 50), (22, 82)), *_rows("ae_gravity_anchor", 9, (118, 170), (24, 80)), *[(n, x, y, 6, "wall") for n, x, y in (("kh_gravity_sled", 128, 34), ("ab_ore_cart", 160, 34), ("ab_broken_construct", 128, 70), ("ae_rubble", 160, 70))], ("ae_gravity_fountain", 144, 40, 7, "core"), ("ae_engine_core", 90, 106, 9, "wall"),
                  ("ab_warship_great", 90, 143, 22, "wall"), ("ab_ship_ribs", 24, 134, 12, "core"), ("ab_ship_ribs", 152, 142, 10, "core"), ("ab_crane", 42, 128, 9, "core"), ("ab_crane", 134, 128, 9, "core"), ("ae_dock_cradle", 38, 142, 8, "core"), ("ab_furnace", 14, 128, 8, "core")]),
}
PACKS = {
    HALLS: [
            (56, [(86, 125, "Foundry Guard"), (94, 125, "Foundry Guard"), (90, 123, "Crucible Tender")]),
            (56, [(72, 126, "Intake Hound"), (76, 128, "Intake Hound"), (68, 130, "Foundry Guard")]),
            (56, [(106, 124, "Foundry Smith"), (110, 128, "Crucible Tender")]),
            (56, [(50, 104, "Foundry Smith"), (52, 99, "Slag Elemental"), (48, 109, "Foundry Smith")]),
            (57, [(13, 105, "Slag Elemental"), (15, 97, "Slag Elemental"), (13, 110, "Crucible Tender")]),
            (57, [(46, 80, "Crucible Tender"), (38, 80, "Foundry Smith")]),
            (56, [(125, 103, "Quench Hand"), (131, 103, "Quench Hand"), (128, 100, "Foundry Smith")]),
            (57, [(146, 89, "Quench Hand"), (154, 89, "Foundry Guard"), (150, 87, "Crucible Tender")]),
            (57, [(171, 94, "Proving Frame"), (169, 86, "Proving Frame")]),
            (57, [(70, 68, "Assembly Construct"), (74, 72, "Foundry Gravity-Binder"), (72, 64, "Assembly Construct")]),
            (57, [(112, 48, "Assembly Construct"), (108, 52, "Foundry Gravity-Binder"), (110, 44, "Foundry Guard")]),
            (57, [(90, 73, "Foundry Overseer"), (87, 74, "Assembly Construct"), (93, 74, "Assembly Construct")]),
            (57, [(66, 19, "Foundry Overseer"), (64, 20, "Foundry Guard"), (68, 20, "Foundry Gravity-Binder")]),
            (57, [(114, 19, "Foundry Overseer"), (116, 20, "Foundry Guard"), (112, 20, "Foundry Gravity-Binder")]),
            (57, [(9, 40, "Intake Hound"), (12, 40, "Intake Hound"), (15, 40, "Foundry Guard")]),
    ],
    KEEL: [
            (57, [(78, 20, "Keelworks Rigger"), (83, 22, "Keelworks Rigger"), (79, 18, "Hull Welder")]),
            (57, [(104, 19, "Keelworks Marine"), (100, 21, "Hull Welder")]),
            (57, [(10, 37, "Gantry Bomber"), (8, 44, "Keelworks Rigger"), (10, 51, "Gantry Bomber")]),
            (58, [(63, 55, "Keelworks Marine"), (63, 62, "Hull Welder"), (63, 69, "Keelworks Rigger")]),
            (58, [(36, 20, "Gantry Bomber"), (36, 48, "Gantry Bomber")]),
            (58, [(31, 80, "Keelworks Marine"), (41, 80, "Keelworks Marine"), (36, 81, "Hull Welder")]),
            (57, [(144, 25, "Gravity Adept"), (141, 24, "Keel Sentinel"), (147, 24, "Gravity Adept")]),
            (58, [(118, 54, "Keel Sentinel"), (120, 50, "Gravity Adept")]),
            (58, [(171, 54, "Keel Sentinel"), (169, 50, "Gravity Adept")]),
            (58, [(144, 75, "Keelworks Marine"), (141, 76, "Gravity Adept"), (147, 76, "Keel Sentinel")]),
            (58, [(67, 104, "Repair Swarm"), (71, 109, "Repair Swarm"), (66, 99, "Hull Welder")]),
            (58, [(113, 106, "Repair Swarm"), (109, 111, "Keel Sentinel"), (114, 101, "Hull Welder")]),
            (58, [(24, 142, "Keelworks Marine"), (28, 145, "Keelworks Marine"), (20, 145, "Hull Welder")]),
            (58, [(65, 126, "Keel Sentinel"), (71, 124, "Keelworks Rigger")]),
            (58, [(148, 128, "Keelworks Marine"), (144, 131, "Keel Sentinel"), (152, 131, "Hull Welder")]),
    ],
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED[_n], desc=DESC[_n], effects=EFFECTS[_n], packs=PACKS[_n])
KIT = CaveKit("gravity_foundry", PLANS)
SKIPPED = KIT.E.SKIPPED
FLOOR = PLANS
BOSSES = KIT.BOSSES

def build_floor(name):
    zone, b = KIT.build(name)
    return zone, b


def build_all():
    SKIPPED.clear()
    return {f: build_floor(f)[0] for f in FLOORS}


def generate(name):
    zone = KIT.generate(name)
    if name == HALLS:                                       # the twins: one fight
        zone.boss_pack = {k: list(v) for k, v in PLANS[HALLS]["pack"].items()}
    return zone


def generate_halls():
    return generate(HALLS)


def generate_keel():
    return generate(KEEL)


def trash(name):
    """The packs as (x, y, creature, level)."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in PLANS[name]["packs"]]


def trash_names():
    return {m for f in FLOORS for p in trash(f) for (_x, _y, m, _l) in p}


if __name__ == "__main__":
    for n in PLANS:
        z = KIT.generate(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED if k[0] == n])
