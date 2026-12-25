"""
Hand-built Auberdine (134x116), the harbour town of Darkshore (docs/darkshore_brief.md, 25 Dec 2026).

THE PLACE. It's one harbour with two towns round it. The night elves' houses are on the north side, up among the trees, with lamps. On the south side, on the bare rock, there are wooden sheds on legs with
their feet in the water, and that's Little Mercy, which was in Newfoundland until a Tuesday three years ago. There's a long pier between them, and everybody uses it. The town sits across the coast road, so it's
the way from the north half of Darkshore to the south half, and the Ratchet boat's never far off (Kyle, 25 Dec 2026).

HARD CONTRACTS (world/homebrew_zones.py): (102, 10) <-> Darkshore North   (104, 106) <-> Darkshore South   (14, 60) <-> Ratchet
"""
from tools import darkshore_kit as D
from tools.darkshore_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/darkshore/baked_town"
NAME, REGION = "Auberdine", D.REGION
W, H = 134, 116
NORTH, SOUTH = "Darkshore North", "Darkshore South"
DOORS = {(102, 10): (NORTH, (102, 17)), (104, 106): (SOUTH, (104, 98)), (14, 60): ("Ratchet", (22, 62))}
CAVES = {(102, 10): ("ent_town_nightelf_bridge", 7, 6), (104, 106): ("ent_town_nightelf_bridge", 7, 6), (14, 60): ("ent_dock_nightelf", 7, 6)}
START = (22, 62)
SHEET = D.coast()
S = Shapes(W, H, 1305)
LAND = S.poly([(150, -16), (52, -16), (48, 4), (40, 16), (42, 30), (54, 38), (66, 44), (70, 54), (68, 70), (58, 78), (46, 82), (38, 90), (42, 102), (50, 132), (150, 132)], 2.2, 5, seed=1)
PIER = S.rect(10, 56, 74, 65, 0.2, 2)
STAGES = S.many([S.rect(38, 76, 52, 84, 0.2, 3), S.rect(30, 90, 48, 98, 0.2, 4), S.rect(56, 72, 70, 78, 0.2, 5)])
SEA = S.rect(-20, -20, W + 20, H + 20) - LAND - PIER - STAGES
SQUARE = S.ell(84, 60, 15, 11, 0, 1.4, 6)
ROCKS = S.poly([(66, 72), (96, 78), (100, 96), (84, 108), (52, 106), (44, 92), (54, 82)], 1.8, 5, seed=7)
ROADS = {"main": ([(16, 60), (72, 60), (84, 60)], 2.4), "gates": ([(102, 6), (102, 20), (98, 40), (88, 56), (94, 74), (104, 88), (104, 112)], 2.4), "north": ([(84, 60), (80, 44), (70, 30), (62, 18)], 1.9), "south": ([(84, 60), (80, 76), (72, 88), (60, 96)], 1.9)}
WOODS = S.many([S.ell(116, 26, 7, 8, 0, 2.0, 10), S.ell(118, 92, 7, 9, 0, 2.0, 11), S.ell(88, 10, 6, 4, 0, 1.6, 12), S.ell(112, 58, 9, 8, 0, 1.8, 13), S.ell(84, 110, 9, 4, 0, 1.6, 16)])
MOUNT = S.poly([(150, -16), (126, -16), (124, 10), (128, 30), (122, 46), (128, 66), (122, 82), (128, 100), (120, 132), (150, 132)], 2.0, 4, seed=15)
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 102, 10, 9, 8), ("ell", 104, 106, 9, 8)], fords=[], thicket=None, chasm=None, water=SEA, water_deep=2.8, wood=WOODS, clear=SQUARE.grow(3) + PIER.grow(1) + STAGES.grow(1), rock=MOUNT)
CLEARINGS = [(22, 61, 8, 4), (102, 18, 8, 6), (104, 97, 8, 6), (84, 60, 15, 10), (64, 24, 12, 8), (72, 92, 14, 9)]
BLUEBELL_PATCHES = [(76, 26, 5, 3)]
TRODDEN = [(84, 60, 13, 8)]
LIFT, TINT = (1.04, 1.08), (0.98, 1.0, 1.04)
NPC_POSITIONS = {"dsh_innkeeper": (70, 82), "dsh_shop": (50, 80), "dsh_smith": (92, 38), "dsh_horn": (40, 58), "dsh_harbor": (66, 53), "dsh_druid": (22, 58), "dsh_nan": (78, 92), "dsh_herbs": (74, 28), "dsh_sentinel": (96, 20), "dsh_boat": (26, 63), "dsh_priest": (60, 20), "dsh_tailor": (60, 98), "dsh_oldman": (36, 94), "dsh_lamps": (86, 50), "dsh_grocer": (100, 66)}
SUBZONES = [("The Long Pier", 8, 52, 60, 16, None), ("Lampside", 46, 6, 66, 40, None), ("Little Mercy", 28, 72, 74, 36, None), ("The Square", 70, 48, 32, 24, None)]
NO_TREES = [(22, 60, 16, 8), (102, 18, 11, 12), (104, 98, 11, 12), (84, 60, 20, 15), (64, 26, 22, 16), (68, 90, 34, 18)]
CHEST_SPOTS = [(116, 74), (114, 44), (48, 14)]


def dress(L):
    # ---- Lampside
    K.put(L, [("mg_elf_inn", 62, 14, 12), ("mg_elf_house", 80, 24, 10), ("mg_elf_cottage", 108, 38, 8), ("mg_elf_cottage", 56, 30, 8), ("ash_moon_well", 70, 36, 5), ("ash_elf_forge", 90, 34, 4), ("ps_elven_lamp_post", 74, 42, 5), ("ps_elven_lamp_post", 64, 24, 5), ("ash_herb_rack", 70, 24, 3)], road_ok=True, nudge=5)
    # ---- the square and the pier
    K.put(L, [("ash_elune_statue", 84, 56, 6), ("ps_elven_lamp_post", 76, 54, 5), ("ps_elven_lamp_post", 94, 54, 5), ("ash_market_stall", 97, 65, 5), ("ip_bench", 78, 66, 3), ("ash_signal_horn", 36, 57, 5), ("fm_small_boat", 50, 68, 4), ("fm_crossing_boat", 28, 50, 8), ("stv_barrel_stack", 58, 57, 3), ("sn_rope_coil", 48, 63, 2), ("dh_street_lamp", 44, 57, 4), ("dh_street_lamp", 62, 64, 4)], nudge=4)
    # ---- Little Mercy
    K.put(L, [("bd_dock_house", 74, 80, 10), ("bd_boat_shed", 46, 78, 7), ("ek_fishery_shed", 38, 90, 7), ("bd_boat_shed", 58, 92, 7), ("cs_patched_cottage", 84, 86, 8), ("cs_patched_cottage", 76, 100, 8), ("pw_drying_net", 66, 100, 4), ("pw_lobster_pots", 50, 96, 3), ("stv_fish_net", 44, 86, 3), ("stv_rowboat", 34, 84, 4), ("ip_barrel_stack", 70, 88, 3), ("dh_street_lamp", 78, 90, 4), ("ek_signpost", 82, 72, 3)], road_ok=True, nudge=5)


dress_module(globals(), SPEC, rock_h=2.6, dark=0.0,
             ground=[("rocks", (D.FE + "fe_tide_rock.png", 0.9, 0.75, (0.97, 0.98, 1.03)), ROCKS, 3.0, 2.0, True), ("square", D.MOON, SQUARE, 6.0, 1.4, True), ("pier", D.PLANKS, PIER + STAGES, 11.0, 0.3, True)],
             glows=[(S.many([S.ell(x, y, 1, 1) for x, y in ((74, 43), (64, 25), (76, 55), (94, 55))]), (190, 210, 255), 7.0, 0.36), (S.many([S.ell(x, y, 1, 1) for x, y in ((44, 58), (62, 65), (78, 91))]), (255, 200, 130), 7.0, 0.36)])
K.install(globals(), SPEC, "There's a pier, and there's a lamp on the end of it, and then there's nothing. On the one side of the harbor they're singing something slow in Darnassian. On the other side somebody's shouting about a kettle. Everybody stops when the horn goes, and then they all start up again.", 13051, D.TREES, D.CLUTTER, spacing=6.0, grove_keep=0.6)
