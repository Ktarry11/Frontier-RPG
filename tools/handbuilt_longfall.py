"""
Hand-built LONGFALL, the third T2 raid (docs/longfall_raid.md, docs/place_standard.md).

Two maps. What you'd tell a friend about each:

  LONGFALL                 it's where everything ends up that's ever gone over the edge of the sky: half a town, upside down, with the crabs living in it. It's four miles down, and it's still coming.
  THE SHIP ON HER SIDE     there's a giants' ship lying in the mud, and somebody's made a hall of her. There's a chain coming down through the roof, and it goes all the way up.

HARD CONTRACTS (world/portal_manager.py, data/raids/raids.json "doors")
  the Lantern Trench, on the Lantern Floor (97, 131) <-> Longfall (96, 0), arrive (96, 6)
  Longfall's end (96, 169) <-> the Ship on Her Side (85, 0), arrive (85, 6) or back at (96, 163)
THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_himmelhval import _line, _many, _oval, _rings, _round, _sinew

FIELD, SHIP = "Longfall", "Longfall: The Ship on Her Side"
FLOORS = (FIELD, SHIP)
REGION = "The Lantern Trench"
LF, TH, SG, SK = "assets/tiles/thunvald/baked_longfall_", "thunvald/th_", "sea/ground/", "sky/ground/"
P = "core"
DESC = {
    FIELD: "Your feet touch the bottom. There's a street here. It's got a smithy and a market, and most of it's on its roof. Something goes by you, a chair, turning over and over, and lands without a sound among all the other chairs.",
    SHIP: "She's lying on her side, and you're walking along the inside of her. It's dark, and it's all ribs. From up ahead there's a rattle, and a long pause, and then another rattle. Somebody's pulling something in.",
}
# ------------------------------------------------------------------------------------------------- where it all comes down
P_FIELD = dict(
    region=REGION, slug="longfall_field", baked=LF + "field", seed=3101, size=(192, 170), door=(96, 0), start=(96, 6), more_doors=[(96, 169)], desc=DESC[FIELD],
    rooms={
        "_under_a": room(rect(0, 0, 191, 169), "abyss", "wall", []),
        "_under_b": room(lobes((96, 60, 88, 58), (96, 130, 62, 42)), "ooze", "wall", []),
        "The End of the Rope": room(lobes((96, 12, 16, 11)), "silt", "wall"),
        "The Street That Came Down": room(lobes((42, 46, 28, 19), (30, 62, 18, 14)), "cobble", "wall"),
        "Where the Carts Landed": room(lobes((150, 46, 28, 19), (162, 62, 18, 14)), "mud", "wall"),
        "Gholm's Hill": room(lobes((96, 62, 28, 20)), "shell", "wall"),
        "The Way Down": room(lobes((62, 98, 17, 12), (130, 98, 17, 12)), "silt", "wall"),
        "The Kitchen Light": room(lobes((96, 136, 29, 20)), "dark", "wall"), "_lit": room(lobes((96, 138, 14, 10)), "lamp", "wall", []),
    },
    links=[([(96, 6), (96, 0)], 9, "silt"), ([(90, 16), (66, 30), (48, 40)], 9, "silt"), ([(102, 16), (126, 30), (144, 40)], 9, "silt"), ([(62, 52), (78, 60)], 9, "silt"), ([(130, 52), (114, 60)], 9, "silt"), ([(36, 70), (54, 92)], 9, "silt"), ([(156, 70), (138, 92)], 9, "silt"),
           ([(96, 76), (96, 90), (74, 98)], 9, "silt"), ([(96, 90), (118, 98)], 9, "silt"), ([(66, 104), (80, 126)], 9, "dark"), ([(126, 104), (112, 126)], 9, "dark"), ([(96, 150), (96, 169)], 11, "dark")],
    floors={"abyss": (SG + "ab_trench_rock", .22), "ooze": (SG + "ab_trench_rock", .52), "silt": (SG + "ab_vent_ash", .98), "cobble": (TH + "pebble_beach", 1.0), "mud": (SG + "ab_trench_rock", 1.02), "shell": ("caverns/ground/cv_g1_18", .56), "dark": (SG + "ab_vent_ash", .62), "wood": (TH + "tarred_planks", .72),
            "rut": (SG + "ab_trench_rock", .60), "ring": (SG + "ab_glow_silt", 1.3), "lamp": ("caverns/ground/cv_g1_18", .80)},
    walls={"wall": (SG + "ab_trench_rock", .36)}, solid_floors=("abyss", "ooze"),
    floor_shapes={"drag": ("rut", _many(*[_sinew(96, 64, x, y, 1.6, 2.2, 1.0) for x, y in ((74, 52), (118, 52), (76, 74), (116, 74))])),
                  "planks": ("wood", _many(_line(30, 38, 44, 34, 1.2), _line(48, 56, 58, 48, 1.2), _line(140, 38, 154, 42, 1.2), _line(146, 58, 158, 52, 1.2), _line(24, 58, 32, 64, 1.0), _line(160, 66, 170, 60, 1.0))),
                  "poolring": ("ring", _oval(96, 138, 17, 12, .8))},
    glows=[("lamp", (255, 190, 100), 6.0, .26), ("silt", (110, 170, 255), 4.0, .05)], bosses=[(96, 62, "Gholm Shellbreaker"), (96, 137, "Moragh the Lurker")], final="Moragh the Lurker", chests=[(18, 60), (174, 60)],
    packs=[(60, [(42, 46, "Hermit in a Longboat"), (38, 43, "Hermit in a Longboat"), (46, 43, "Deckhand Who Went Over"), (42, 50, "Tower Gunner")]),
           (60, [(28, 64, "Deckhand Who Went Over"), (24, 61, "Deckhand Who Went Over"), (32, 61, "Deckhand Who Went Over"), (28, 68, "Deckhand Who Went Over")]),
           (60, [(150, 46, "Long Gulper"), (146, 43, "Hermit in a Longboat"), (154, 43, "Tower Gunner")]),
           (60, [(164, 64, "Hermit in a Longboat"), (160, 61, "Hermit in a Longboat"), (168, 61, "Tower Gunner"), (164, 68, "Tower Gunner")]),
           (60, [(62, 98, "Little Kitchen Light"), (58, 95, "Little Kitchen Light"), (66, 95, "Little Kitchen Light"), (62, 102, "Little Kitchen Light")]),
           (60, [(130, 98, "Long Gulper"), (126, 95, "Little Kitchen Light"), (134, 95, "Little Kitchen Light"), (130, 102, "Deckhand Who Went Over")])],
    edge=[("ab_glow_anemones", 3), ("ab_sea_pen", 4), ("sea_barnacle_rock", 3), ("ab_glass_sponge", 4), ("dc_black_coral_tree", 5)], bits=[],
    dressing=[("lf_tower_hill", 96, 58, 13, P), *_round(96, 63, 13, 9, [("sea_barnacle_rock", 4), ("lf_fallen_cart", 5), ("ab_bones_helmet", 4), ("lf_fallen_table", 4), ("sea_barnacle_rock", 4), ("ab_tube_worms", 5)], (90, 180, 270)),
              ("lf_fallen_house", 96, 133, 13, P), *_round(96, 138, 13.5, 9.4, [("dc_black_coral_tree", 6), ("ab_dead_veil", 5), ("ab_glass_sponge", 5), ("ab_glass_sponge", 5), ("ab_dead_veil", 5), ("dc_black_coral_tree", 6)], (130, 180, 230)),
              ("lf_fallen_smithy", 32, 40, 10, P), ("lf_fallen_longship", 58, 40, 8, P), ("lf_fallen_table", 46, 54, 4, P), ("lf_fallen_bell", 22, 56, 6, P), ("th_barrel_and_mug", 36, 52, 3, P), ("th_watchtower", 18, 74, 10, False), ("bs_barrel_cluster", 52, 46, 4, P), ("ab_glow_fan", 26, 74, 5, P),
              ("lf_fallen_cart", 140, 52, 5, P), ("lf_fallen_cart", 158, 40, 6, P), ("lf_fallen_longship", 168, 52, 8, P), ("lf_fallen_bell", 134, 42, 6, P), ("bs_crate_stack", 150, 56, 4, P), ("th_great_anchor", 172, 70, 6, P), ("ab_glow_fan", 154, 72, 5, P),
              ("kf_mooring_post", 88, 8, 5, P), ("bs_rope_coil", 104, 10, 3, P), ("ab_sea_pen", 84, 16, 5, P), ("ab_sea_pen", 108, 18, 5, P), ("ab_figurehead", 74, 26, 5, P), ("bs_sail_bundle", 118, 28, 3, P), ("ab_glass_sponge", 54, 104, 5, P), ("ab_glow_anemones", 70, 92, 4, P), ("ab_glass_sponge", 140, 104, 5, P),
              ("ab_glow_anemones", 122, 92, 4, P), ("ab_whispering_crack", 96, 94, 5, P), ("ab_fallen_lightpost", 84, 156, 4, P), ("ab_dark_lightpost", 108, 158, 6, P), ("dw_floating_rock", 12, 20, 7, False), ("th_wind_pine", 178, 18, 8, False)])

# ------------------------------------------------------------------------------------------------- the ship on her side
P_SHIP = dict(
    region=REGION, slug="longfall_ship", baked=LF + "ship", seed=3111, size=(170, 156), door=(85, 0), start=(85, 6), desc=DESC[SHIP],
    rooms={
        "_under_a": room(rect(0, 0, 169, 155), "abyss", "wall", []),
        "_under_hull": room(poly((60, 6), (110, 6), (138, 28), (150, 70), (140, 116), (112, 146), (85, 153), (58, 146), (30, 116), (20, 70), (32, 28)), "rib", "wall", []),
        "The Hole in Her": room(lobes((85, 12, 15, 11)), "mud", "wall"),
        "The Low Side": room(poly((34, 34), (52, 34), (52, 100), (38, 104), (28, 88), (28, 48)), "deck", "wall"),
        "The High Side": room(poly((136, 34), (118, 34), (118, 100), (132, 104), (142, 88), (142, 48)), "deck", "wall"),
        "Where She Plays": room(lobes((85, 58, 26, 19)), "pearl", "wall"),
        "The Hauling Floor": room(poly((60, 104), (110, 104), (122, 116), (120, 134), (104, 146), (66, 146), (50, 134), (48, 116)), "board", "wall"),
    },
    links=[([(85, 6), (85, 0)], 9, "mud"), ([(85, 18), (85, 44)], 11, "deck"), ([(78, 16), (56, 28), (44, 38)], 9, "deck"), ([(92, 16), (114, 28), (126, 38)], 9, "deck"), ([(46, 62), (66, 60)], 9, "deck"), ([(124, 62), (104, 60)], 9, "deck"), ([(42, 96), (60, 116)], 9, "deck"), ([(128, 96), (110, 116)], 9, "deck"), ([(85, 74), (85, 112)], 11, "deck")],
    floors={"abyss": (SG + "ab_trench_rock", .20), "rib": (TH + "tarred_planks", .34), "mud": (SG + "ab_vent_ash", .92), "deck": ("caverns/ground/cv_g1_01", .56), "pearl": ("caverns/ground/cv_g1_04", .62), "board": ("caverns/ground/cv_g1_02", .92), "beam": (TH + "tarred_planks", .62), "ring": (SG + "ab_glow_silt", 1.3), "weed": (TH + "root_moss", .42)},
    walls={"wall": (TH + "log_wall", .34)}, solid_floors=("abyss", "rib"),
    floor_shapes={"ribs": ("beam", _many(*[_line(85 - w, y, 85 + w, y, .8) for y, w in zip(range(26, 140, 14), (50, 56, 61, 64, 63, 59, 53, 44, 30))])), "strings": ("ring", _many(*[_line(85 + 3.2 * k, 46 + abs(k) * 1.2, 85 + 4.6 * k, 72 - abs(k) * 1.2, .35) for k in range(-4, 5)])), "stage": ("beam", _oval(85, 58, 22, 16, .8)), "crown": ("beam", _rings(85, 124, 24, 17, 7, 2, .8)),
                  "weeds": ("weed", _many(_oval(40, 92, 6, 4), _oval(130, 44, 6, 4), _oval(104, 140, 7, 4)))},
    glows=[("pearl", (120, 200, 255), 5.0, .10)], bosses=[(85, 58, "Velissa Blacktide"), (85, 124, "Uthgar, King of the Deep")], final="Uthgar, King of the Deep", chests=[(34, 40), (136, 40)],
    packs=[(60, [(85, 28, "Somebody's Lost Voice"), (81, 25, "Somebody's Lost Voice"), (89, 25, "Somebody's Lost Voice"), (85, 32, "Loose Undertow")]),
           (60, [(42, 52, "Drowned Huscarl"), (38, 49, "Drowned Huscarl"), (46, 49, "Drowned Huscarl"), (42, 56, "Drowned Huscarl")]),
           (60, [(128, 52, "Velissa's Understudy"), (124, 49, "Somebody's Lost Voice"), (132, 49, "Somebody's Lost Voice")]),
           (60, [(42, 84, "Loose Undertow"), (38, 81, "Loose Undertow"), (46, 81, "Drowned Huscarl")]),
           (60, [(128, 84, "Drowned Huscarl"), (124, 81, "Drowned Huscarl"), (132, 81, "Loose Undertow"), (128, 88, "Somebody's Lost Voice")]),
           (60, [(85, 92, "Velissa's Understudy"), (81, 89, "Drowned Huscarl"), (89, 89, "Drowned Huscarl"), (85, 96, "Loose Undertow")])],
    edge=[("ab_glow_anemones", 3), ("ab_tube_worms", 4), ("sea_barnacle_rock", 3)], bits=[],
    dressing=[("lf_harp_stage", 85, 54, 13, P), *_round(85, 59, 13.5, 9.2, [("dc_giant_clam", 5), ("ab_glass_sponge", 5), ("ab_glow_anemones", 4), ("ab_glow_anemones", 4), ("ab_glass_sponge", 5), ("dc_giant_clam", 5)], (90, 180, 270)),
              ("lf_keel", 85, 120, 14, P), *_round(85, 125, 14, 9.6, [("lf_bench", 5), ("lf_bench", 5), ("dc_weapon_rack", 5), ("lf_bench", 5), ("lf_bench", 5)], (0, 120, 240)),
              *[("lf_bench", x, y, 5, P) for x in (36, 48) for y in (46, 62, 78, 94)], *[("lf_bench", x, y, 5, P) for x in (122, 134) for y in (46, 62, 78, 94)],
              ("ab_dark_lightpost", 74, 20, 6, P), ("ab_dark_lightpost", 96, 20, 6, P), ("ab_glass_sponge", 77, 40, 4, P), ("ab_glass_sponge", 94, 40, 4, P), ("ab_glow_fan", 66, 72, 5, P), ("ab_glow_fan", 104, 72, 5, P), ("ab_deep_clam", 76, 82, 4, P), ("ab_deep_clam", 95, 82, 4, P), ("th_great_anchor", 58, 138, 6, P), ("th_great_anchor", 112, 138, 6, P)])

PLANS = {FIELD: P_FIELD, SHIP: P_SHIP}
KIT = CaveKit("longfall", PLANS)
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
#: the packs as the sims fight them (tools/fit_raids.py)
PACKS = {n: [spots for _lvl, spots in p["packs"]] for n, p in PLANS.items()}
build, generate = KIT.build, KIT.generate


def build_floor(name):
    return KIT.build(name)


def generate_floor(name):
    return KIT.generate(name)
