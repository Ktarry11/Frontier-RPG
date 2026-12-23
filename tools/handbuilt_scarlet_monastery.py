"""
Hand-built the Scarlet Monastery: its grounds and FOUR WINGS, each its own dungeon (docs/plaguelands_design.md).

Kyle, 16 Nov 2026: "So can you also make SM with the 4 different dungeons? The layout etc." The levels are his
(Plan A): Graveyard 28-32, Library 32-36, Armory 35-39, Cathedral 38-42. Scarlet kills inside pay the Order of the
Pale Flame, capped at Honored ("YES" to the cap). No keys: every wing is open.

THE GROUNDS (64x52) is the walled close inside the barred gate in Eastern Tirisfal. No monsters: four doors and the
way back out. The Graveyard is down through the crypt chapel in the cemetery on the west side; the Library, the
Armory and the Cathedral are three houses against the north wall, left to right: a chapel, a gatehouse and the
Cathedral's own front.

    gate (32,50) <-> Eastern Tirisfal (70,32)
    Graveyard door (12,34) . Library door (14,13) . Armory door (32,13) . Cathedral door (50,13)

THE WINGS FOLLOW WOW'S (Kyle, 16 Nov 2026: "cathedral has a courtyard THEN cathedral!" and "Look up authentic-style
WoW dungeons for this bro"). Each wing walks in the same order as the classic one and its rooms carry the classic
names (warcraft.wiki.gg's subzone lists; the classic guides for who stands where). One wing in each has an OPEN-AIR
part, painted as ground rather than floor (`open_air`): the Graveyard's burial ground, the Library's kennel cloister,
the Armory's training yard and the Cathedral's gardens. Every boss asks one thing of the party (kits in
tools/build_scarlet_monastery_content.py). FIVE ENCOUNTERS A WING (Kyle: "Lets aim for about 4-6 bosses per
dungeon"), classic's own where it has them and new ones where it doesn't; trash is fixed, in packs of four or five.

Rebuilt 22 Dec 2026 on tools/cave_kit.py, the four wings bigger and furnished; the same rooms in the same order, bosses, fights and
loot. What you remember of each: the Graveyard's front row has an empty grave with its headstone already up. There's a pyre stacked ready
in the middle of the Library. Every training dummy in the Armory's yard is wearing the Crusade's own tabard. And in the Cathedral there are two
tombs either side of the altar, both empty and both already carved.

THE GRAVEYARD (130x112), 28-32: the halls, the torture room, the burial ground, the tomb.
    door (south) -> the Penitents' Hall -> the Chamber of Atonement (west) -> the Forlorn Cloister (open air, north)
    -> Honor's Tomb (east)
        the Chamber of Atonement             1 Interrogator Maelis           burns and breaks: cleanse, heal through
        the Forlorn Cloister, west (opt.)    2 Ironspine                     a giant of bone: poison, armour of bone
        the Forlorn Cloister                 3 Azshir the Sleepless          a wraith among the graves: spread out
        behind the mausoleum (opt.)          4 the Fallen Champion           hits harder as it falls
        Honor's Tomb                         5 Bloodmage Thalnos             spells feed his ward: hit him with steel

THE LIBRARY (140x122), 32-36: long halls that keep turning, the kennels, the gallery, the Athenaeum.
    door -> the Scriptorium -> the west hall -> the north hall -> Huntsman's Cloister (open air) -> the Gallery of
    Treasures -> the Athenaeum
        the Hall of Judgement                1 Inquisitor Vellan Rook        marks a heretic: heal the mark
        Huntsman's Cloister                  2 Houndmaster Loksey            his hounds first, or they mend him
        the Closed Stacks, off the north hall (opt.)
                                             3 Archivist Dana Mercer         a transplant who catalogued the Crusade's
                                                                             sins and kept them: silences casters
        the Gallery of Treasures             4 Curator Halbrecht             calls the gallery's monks: kill them first
        the Athenaeum                        5 Arcanist Doan                 detonates: get away from him at the brink

THE ARMORY (142x118), 35-39: the yard, the two armouries, the hall the Crusade keeps for its champions.
    door -> the Gate Hall -> the Training Grounds (open air) -> the Footman's Armory -> the Crusader's Armory -> the
    Hall of Champions
        the Training Grounds                 1 Sergeant Major Cole Brennan   a transplant drill instructor: his recruits
                                                                             come in waves
        the Footman's Armory                 2 Quartermaster Bram Ellison    armour you have to cut through
        the Crusader's Armory                3 Master-at-Arms Dorran Pike    parries steel back: casters carry it
        the Armory Forge, north (opt.)       4 Smithmaster Corra Bellweather burns that spread, plate she tempers
        the Hall of Champions                5 Herod                         whirlwinds and enrages: the party moves

THE CATHEDRAL (150x142), 38-42: the gardens first, then the chapel.
    door -> the Chapel Gardens (open air, a fountain at the centre) -> up the steps -> the Crusader's Chapel -> the
    Chancel
        the Chapel Gardens, by the fountain  1 Brother Garrick Thorne        the gardener: thorns and roots
        the top of the steps                 2 Captain Elric Stane           the chapel's doors: his guard first
        the Inquisitor's Cell, off the chapel (opt.)
                                             3 High Inquisitor Aldric        a corpse that will not stay dead
        the Crusader's Chapel                4 Brother Corwin Ashe           a transplant who preaches: his sermon
                                                                             shields the faithful
        the Chancel                          5 High Inquisitor Whitemane and Scarlet Commander Mograine, one fight:
                                               he holds the front and gets back up once; she mends herself. Three drops.
"""
from tools.cave_kit import CaveKit, poly, rect, room
from tools.dungeon_builder import Builder
from world.tilemap import Tilemap

from pathlib import Path

GROUNDS, GRAVEYARD, LIBRARY, ARMORY, CATHEDRAL = (
    "Scarlet Monastery Grounds", "Scarlet Monastery: Graveyard", "Scarlet Monastery: Library",
    "Scarlet Monastery: Armory", "Scarlet Monastery: Cathedral")
WINGS = (GRAVEYARD, LIBRARY, ARMORY, CATHEDRAL)
BAKED = {GROUNDS: "assets/tiles/scarlet_monastery/baked_grounds",
         GRAVEYARD: "assets/tiles/scarlet_monastery/baked_graveyard",
         LIBRARY: "assets/tiles/scarlet_monastery/baked_library",
         ARMORY: "assets/tiles/scarlet_monastery/baked_armory",
         CATHEDRAL: "assets/tiles/scarlet_monastery/baked_cathedral"}

DP = "assets/tiles/dungeon_props/"
EK = "assets/tiles/eastern_kingdoms/props/"
UF = "assets/tiles/undead_farmland/props/"
PL = "assets/tiles/plaguelands/props/"
BLD = "assets/buildings/"
ROOT_PL = Path(__file__).resolve().parents[1] / PL

#: the door in from each wing's grounds side, and where it lands in the grounds
GROUNDS_DOORS = {GRAVEYARD: (12, 34), LIBRARY: (14, 13), ARMORY: (32, 13), CATHEDRAL: (50, 13)}
GROUNDS_GATE = (32, 50)

PG, DC, TF, DG = "plaguelands/ground/", "durotar_caves/materials/", "tirisfal/materials/", "plaguelands/dungeon_ground/"
_quiet = dict(edge=[], bits=[])
_WALL = {"wall": (DG + "sm_wall", .46), "crypt_w": (DC + "tf_crypt_wall_dim55", 1.0)}


def _p(level, x, y, *who):
    """A pull: whoever's in it, in a loose knot round the spot"""
    return (level, [(x + dx, y + dy, n) for n, (dx, dy) in zip(who, ((0, 0), (4, 1), (-4, 1), (1, -3), (-1, 3)))])


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


_BANNER, _CANDLE = "ek_scarlet_banner", "sm_candelabra"
_graves = [(("gravestone_cluster", "ek_cross_crows", "dw_gravestone", "gravestone_cluster", "ek_grave_hand")[(x * 3 + y) % 5], x, y, 4, "core") for y in (18, 26, 42, 50) for x in (18, 25, 32, 39, 64, 71, 78, 85) if (x, y) != (64, 50)]

#: NO REPEATING MOTIFS on a floor (Kyle on the first Cathedral: "having a repeating pattern like that looks weird"): plain stone, boards and one runner
PLANS = {
    GRAVEYARD: dict(
        seed=812, slug="graveyard", size=(130, 112), door=(64, 111), start=(64, 105),
        desc="The crypts under the Scarlet Monastery's burial ground, where the Crusade questions its prisoners and its dead won't stay down.",
        rooms={"The Penitents' Hall": room(rect(50, 78, 80, 109, 2), "flag", edge=[(_BANNER, 5), (_CANDLE, 3), ("sm_saint_statue", 5)]), "The Chamber of Atonement": room(rect(8, 72, 42, 100, 3), "crypt", "crypt_w", edge=[("rf_prison_cage", 4), ("rf_shackle_frame", 4), ("rf_tool_rack", 4), ("dg_wall_torch", 3)]),
               "The Forlorn Cloister": room(rect(10, 8, 94, 60, 5), "grass", edge=[("sm_stone_column", 6), ("ek_cemetery_fence", 3), ("ek_dead_oak", 7), ("ek_cemetery_fence", 3)]), "_walk1": room(rect(12, 32, 92, 37), "gravel", **_quiet), "_walk2": room(rect(49, 30, 55, 58), "gravel", **_quiet), "_round": room(rect(41, 20, 63, 38, 4), "gravel", **_quiet),
               "Honor's Tomb": room(rect(98, 8, 126, 62, 3), "marble", "crypt_w", edge=[("sm_sarcophagus", 4), ("sm_saint_statue", 5), ("sm_sarcophagus", 4), ("bbc_candelabra", 4)]), "_c1": room(rect(44, 64, 56, 72, 1), "crypt", "crypt_w", **_quiet), "_c2": room(rect(108, 70, 122, 80, 1), "marble", "crypt_w", **_quiet), "_c3": room(rect(2, 103, 16, 111, 1), "crypt", "crypt_w", **_quiet)},
        links=[([(54, 90), (38, 90)], 8, "crypt"), ([(24, 74), (24, 56)], 8, "crypt"), ([(90, 34), (102, 34)], 8, "gravel"), ([(38, 76), (48, 68)], 5, "crypt"), ([(114, 58), (114, 74)], 6, "marble"), ([(12, 97), (9, 106)], 5, "crypt")],
        floors={"flag": (DC + "pl_mossy_flag_sl", .86), "crypt": (DC + "pl_scourge_cracked_sl", .96), "grass": (TF + "tf_dead_grass", .84), "gravel": (TF + "tf_grave_gravel", .86), "marble": (TF + "tf_mausoleum_marble", .80)}, walls=_WALL, cfg=dict(ao=0.42, lip_col=(0.62, 0.58, 0.54), deep_dark=0.40, foam_col=(180, 170, 160)),
        bosses=[(25, 88, "Interrogator Maelis"), (28, 34, "Ironspine"), (78, 34, "Azshir the Sleepless"), (52, 15, "The Fallen Champion"), (112, 18, "Bloodmage Thalnos")], final="Bloodmage Thalnos", chests=[(50, 68), (116, 76), (8, 107)],
        dressing=_graves + [("dw_great_crypt", 52, 30, 13, "core"), ("ek_open_grave", 64, 50, 4, False), ("dw_gravestone", 64, 47, 4, "core"), ("ek_angel_statue", 42, 40, 6, "core"), ("ek_angel_statue", 62, 40, 6, "core"), ("ek_cemetery_gate", 52, 57, 6, False), ("sm_interrogation_chair", 25, 81, 5, "core"), ("rf_sacrificial_altar", 25, 97, 4, "core"), ("scholo_golem_table", 14, 88, 4, "core"), ("scholo_golem_table", 36, 97, 4, "core"),
                            *_rows("sm_pew", 3, (58, 71), (88, 93, 98)), ("sm_altar", 65, 82, 4, "core"), *_rows("sm_stone_column", 7, (104, 120), (24, 34, 44, 54)), ("twilight_altar", 112, 12, 5, "core"), ("bbc_candelabra", 107, 13, 4, "core"), ("bbc_candelabra", 117, 13, 4, "core"), ("uc_coffin_stack", 101, 58, 4, "core")],
        bits=[("den_rock_rubble", 1)],
        packs=[_p(28, 64, 98, "Scarlet Torturer", "Scarlet Scryer", "Scarlet Torturer"), _p(28, 62, 85, "Scarlet Scryer", "Scarlet Torturer"), _p(29, 38, 90, "Scarlet Torturer", "Scarlet Scryer"), _p(29, 14, 94, "Scarlet Scryer", "Scarlet Torturer"), _p(30, 24, 52, "Anguished Dead", "Haunting Phantasm"),
               _p(30, 22, 20, "Unfettered Spirit", "Anguished Dead"), _p(30, 74, 53, "Haunting Phantasm", "Anguished Dead"), _p(31, 76, 18, "Unfettered Spirit", "Haunting Phantasm"), _p(31, 112, 46, "Haunting Phantasm", "Unfettered Spirit", "Anguished Dead"), _p(31, 112, 32, "Unfettered Spirit", "Haunting Phantasm")]),
    LIBRARY: dict(
        seed=813, slug="library", size=(140, 122), door=(70, 121), start=(70, 115),
        desc="The Crusade's archive: every book it has ever burned a copy of, and the kennels of the hounds it hunts heretics with.",
        rooms={"The Scriptorium": room(rect(56, 98, 86, 119, 2), "parquet", edge=[("sm_bookshelf", 5), ("sm_lectern", 4), (_CANDLE, 3)]), "The Hall of Judgement": room(rect(6, 96, 34, 118, 2), "stone", edge=[(_BANNER, 5), ("sm_pew", 3), (_CANDLE, 3)]),
               "Huntsman's Cloister": room(rect(5, 38, 45, 80, 3), "stone", edge=[("hg_kennel", 4), ("hg_kennel", 4), ("sm_stone_column", 6)]), "_lawn": room(rect(13, 46, 37, 71, 2), "grass", **_quiet), "The Closed Stacks": room(rect(52, 72, 82, 92, 2), "parquet", edge=[("sm_bookshelf", 5), ("sm_bookshelf", 5), ("cs_scroll_crate", 3)]),
               "Gallery of Treasures": room(rect(52, 45, 135, 64, 2), "stone", edge=[("cs_specimen_case", 4), ("sm_glass_window", 5), ("gz_guardian_statue", 5), ("bs_globe_stand", 4)]), "_runner": room(rect(54, 52, 133, 57), "red", **_quiet),
               "The Athenaeum": room(rect(56, 5, 135, 38, 5), "mosaic", edge=[("sm_bookshelf", 6), ("sm_bookshelf", 6), ("sm_glass_window", 6)]), "_pyre": room(poly((88, 14), (104, 14), (110, 20), (110, 26), (104, 32), (88, 32), (82, 26), (82, 20)), "stone", **_quiet),
               "_c1": room(rect(92, 72, 104, 82, 1), "parquet", **_quiet), "_c2": room(rect(116, 72, 128, 82, 1), "stone", **_quiet), "_c3": room(rect(38, 16, 50, 27, 1), "parquet", **_quiet)},
        links=[([(60, 108), (30, 108)], 9, "stone"), ([(20, 100), (20, 76)], 9, "stone"), ([(20, 88), (56, 86)], 7, "stone"), ([(42, 54), (56, 54)], 9, "stone"), ([(122, 48), (122, 34)], 9, "red"), ([(98, 60), (98, 76)], 6, "parquet"), ([(122, 60), (122, 76)], 6, "stone"), ([(58, 22), (44, 22)], 6, "parquet")],
        floors={"stone": (DC + "pl_lightshope_stone_sl", .74), "parquet": (DG + "sm_parquet", .92), "grass": (TF + "tf_dead_grass", .86), "red": ("frontier_town/interiors/floor_carpet_red", .66), "mosaic": (DC + "pl_keep_floor_sl", .92)}, walls=_WALL, cfg=dict(ao=0.38, lip_col=(0.66, 0.58, 0.50), deep_dark=0.40, foam_col=(180, 170, 160)),
        bosses=[(18, 106, "Inquisitor Vellan Rook"), (25, 58, "Houndmaster Loksey"), (66, 81, "Archivist Dana Mercer"), (106, 54, "Curator Halbrecht"), (96, 28, "Arcanist Doan")], final="Arcanist Doan", chests=[(98, 78), (122, 78), (43, 21)],
        dressing=[("dw_pyre_unlit", 96, 21, 7, "core"), *[("cs_scroll_crate", x, y, 3, "core") for x, y in ((87, 19), (105, 19), (86, 27), (106, 27))], *_rows("sm_bookshelf", 6, (66, 74), (17, 28)), *_rows("sm_bookshelf", 6, (118, 126), (17, 28)), ("hg_organ", 96, 9, 7, "core"), ("sm_lectern", 96, 34, 4, "core"), *[("sm_candelabra", x, y, 4, "core") for x, y in ((84, 14), (108, 14), (84, 35), (108, 35))],
                  *_rows("sm_bookshelf", 5, (60, 67, 74), (77, 87)), ("scholo_desk", 78, 82, 4, "core"), *_rows("dm_reading_desk", 4, (63, 78), (105, 111)), ("hg_throne", 18, 100, 6, "core"), (_BANNER, 13, 100, 6, "core"), (_BANNER, 23, 100, 6, "core"), ("ek_pillory", 11, 112, 4, "core"), ("ek_dead_oak", 16, 49, 6, "core"), ("ek_thorn_bush", 34, 50, 3, "core"), ("ek_thorn_bush", 16, 68, 3, "core"), ("ek_farm_well", 34, 67, 4, "core"),
                  ("hg_reliquary", 70, 50, 5, "core"), ("sm_saint_statue", 86, 50, 6, "core"), ("hg_reliquary", 118, 50, 5, "core"), ("dm_harp", 78, 61, 4, "core"), ("dm_orrery", 92, 61, 4, "core"), ("bs_treasure_open", 110, 61, 3, "core")],
        bits=[],
        packs=[_p(32, 70, 108, "Scarlet Adept", "Scarlet Gallant", "Scarlet Adept"), _p(33, 46, 108, "Scarlet Gallant", "Scarlet Monk"), _p(33, 20, 90, "Scarlet Adept", "Scarlet Gallant"), _p(33, 14, 60, "Scarlet Beastmaster", "Scarlet Tracking Hound", "Scarlet Tracking Hound"), _p(34, 37, 46, "Scarlet Gallant", "Scarlet Monk"),
               _p(34, 57, 89, "Scarlet Adept", "Scarlet Monk"), _p(34, 60, 55, "Scarlet Monk", "Scarlet Adept", "Scarlet Gallant"), _p(35, 84, 55, "Scarlet Gallant", "Scarlet Monk", "Scarlet Adept"), _p(35, 127, 55, "Scarlet Beastmaster", "Scarlet Tracking Hound"), _p(35, 122, 33, "Scarlet Adept", "Scarlet Gallant"), _p(35, 78, 23, "Scarlet Monk", "Scarlet Adept")]),
    ARMORY: dict(
        seed=814, slug="armory", size=(142, 118), door=(70, 117), start=(70, 111),
        desc="The Crusade's training yard and armouries, and the hall it keeps for its champions.",
        rooms={"The Gate Hall": room(rect(58, 101, 82, 115, 2), "iron", edge=[(_BANNER, 5), ("dg_wall_torch", 3)]), "Training Grounds": room(rect(18, 64, 122, 101, 5), "yard", edge=[("vot_archery_target", 4), (_BANNER, 5), ("sm_weapon_rack", 4), ("ek_haystack", 3)]), "_ring": room(poly((60, 72), (80, 72), (90, 78), (90, 88), (80, 94), (60, 94), (50, 88), (50, 78)), "cobble", **_quiet),
               "Footman's Armory": room(rect(5, 24, 46, 57, 3), "plank", edge=[("sm_weapon_rack", 4), ("sm_supply_crates", 4), ("cs_armour_pile", 3), ("ek_scarlet_crates", 4)]), "Crusader's Armory": room(rect(54, 25, 90, 55, 3), "iron", edge=[("sm_weapon_rack", 5), ("gz_guardian_statue", 5), (_BANNER, 5)]),
               "The Armory Forge": room(rect(56, 3, 88, 18, 2), "plank", edge=[("rf_tool_rack", 4), ("rf_ore_cart", 3), ("sm_supply_crates", 3)]), "Hall of Champions": room(rect(98, 5, 137, 58, 3), "square", edge=[(_BANNER, 6), (_CANDLE, 4)]), "_aisle": room(rect(113, 12, 123, 56), "red", **_quiet),
               "_c1": room(rect(127, 72, 139, 82, 1), "yard", **_quiet), "_c2": room(rect(2, 70, 13, 80, 1), "plank", **_quiet), "_c3": room(rect(48, 58, 60, 62), "iron", **_quiet)},
        links=[([(70, 104), (70, 96)], 10, "yard"), ([(26, 70), (24, 52)], 9, "yard"), ([(42, 40), (58, 40)], 9, "plank"), ([(86, 40), (102, 40)], 9, "iron"), ([(72, 28), (72, 14)], 7, "plank"), ([(118, 78), (132, 77)], 6, "yard"), ([(22, 78), (8, 75)], 6, "yard"), ([(62, 52), (55, 60)], 5, "iron")],
        floors={"iron": (DG + "sm_armory", 1.0), "yard": (DC + "pl_dirt_road_sl", .86), "cobble": (DC + "hg_cobble_dgsl", .66), "plank": (DC + "hg_barracks_dgsl", .86), "square": (DC + "mh_flag_dgsl", .92), "red": ("frontier_town/interiors/floor_carpet_red", .66)}, walls=_WALL, cfg=dict(ao=0.38, lip_col=(0.66, 0.58, 0.50), deep_dark=0.40, foam_col=(180, 170, 160)),
        bosses=[(70, 83, "Sergeant Major Cole Brennan"), (25, 40, "Quartermaster Bram Ellison"), (72, 38, "Master-at-Arms Dorran Pike"), (72, 10, "Smithmaster Corra Bellweather"), (118, 18, "Herod")], final="Herod", chests=[(134, 77), (6, 75), (54, 60)],
        dressing=[*_rows("sm_training_dummy", 4, (28, 34, 40), (74, 80, 86, 92)), *_rows("sm_training_dummy", 4, (98, 104, 110), (74, 86, 92)), ("ek_scarlet_tent", 32, 100, 6, "core"), ("pf_training_yard", 108, 100, 7, "core"), ("bs_water_barrel", 48, 72, 3, "core"), ("bs_cannon_deck", 92, 72, 4, "core"), ("bs_cannon_deck", 92, 95, 4, "core"),
                  *_rows("sm_supply_crates", 4, (15, 36), (34, 48)), ("hg_war_table", 25, 32, 4, "core"), ("cs_cadet_armour", 60, 32, 5, "core"), ("cs_cadet_armour", 84, 32, 5, "core"), ("cs_cadet_armour", 60, 50, 5, "core"), ("cs_cadet_armour", 84, 50, 5, "core"), ("ek_smithy_forge", 62, 11, 7, "core"), ("di_forge_anvil", 82, 12, 4, "core"), ("di_bellows", 67, 8, 4, "core"),
                  *_rows("pl_knight_statue", 7, (106, 130), (20, 30, 40, 50)), *_rows("sm_stone_column", 8, (109, 127), (14, 25, 35, 45)), ("hg_throne", 118, 11, 6, "core")],
        bits=[],
        packs=[_p(35, 70, 107, "Scarlet Trainee", "Scarlet Trainee"), _p(35, 104, 80, "Scarlet Trainee", "Scarlet Soldier", "Scarlet Trainee"), _p(35, 88, 92, "Scarlet Soldier", "Scarlet Trainee"), _p(36, 46, 82, "Scarlet Soldier", "Scarlet Trainee"), _p(36, 24, 52, "Scarlet Defender", "Scarlet Soldier", "Scarlet Evoker"), _p(37, 14, 40, "Scarlet Myrmidon", "Scarlet Defender"),
               _p(37, 62, 41, "Scarlet Myrmidon", "Scarlet Defender", "Scarlet Evoker"), _p(37, 80, 46, "Scarlet Myrmidon", "Scarlet Evoker"), _p(37, 72, 17, "Scarlet Soldier", "Scarlet Evoker"), _p(38, 118, 50, "Scarlet Defender", "Scarlet Myrmidon", "Scarlet Evoker"), _p(38, 118, 33, "Scarlet Myrmidon", "Scarlet Defender")]),
    CATHEDRAL: dict(
        seed=815, slug="cathedral", size=(150, 142), door=(75, 141), start=(75, 135),
        desc="The Scarlet Cathedral: the courtyard, the nave, and the chancel where the Crusade's leaders keep court.",
        rooms={"Chapel Gardens": room(rect(14, 82, 136, 139, 8), "grass", edge=[("ek_pine_tall", 8), ("ek_cemetery_fence", 3), ("ek_willow", 7), ("ek_cemetery_fence", 3), ("ek_thorn_bush", 3)]), "_p1": room(rect(71, 82, 79, 139), "cobble", **_quiet), "_p2": room(rect(16, 106, 134, 113), "cobble", **_quiet), "_p3": room(poly((66, 96), (84, 96), (94, 104), (94, 115), (84, 123), (66, 123), (56, 115), (56, 104)), "cobble", **_quiet),
               "Crusader's Chapel": room(rect(46, 22, 104, 74, 2), "chapel", edge=[("sm_glass_window", 6), (_BANNER, 6)]), "_nave": room(rect(70, 20, 80, 80), "nave", **_quiet), "The Chancel": room(rect(40, 3, 110, 24, 3), "square", edge=[(_CANDLE, 4), (_BANNER, 6)]), "_dais": room(rect(60, 4, 90, 14, 2), "chapel", **_quiet),
               "The Inquisitor's Cell": room(rect(114, 32, 142, 58, 2), "crypt", "crypt_w", edge=[("rf_prison_cage", 4), ("rf_shackle_frame", 4), ("sm_sarcophagus", 4)]), "_c1": room(rect(2, 90, 12, 101, 1), "cobble", **_quiet), "_c2": room(rect(138, 90, 148, 101, 1), "cobble", **_quiet), "_c3": room(rect(114, 62, 126, 72, 1), "chapel", **_quiet)},
        links=[([(75, 86), (75, 70)], 14, "nave"), ([(100, 45), (118, 45)], 7, "chapel"), ([(18, 96), (8, 96)], 6, "cobble"), ([(132, 96), (142, 96)], 6, "cobble"), ([(100, 67), (118, 67)], 6, "chapel")],
        floors={"grass": (TF + "tf_dead_grass", .86), "cobble": (TF + "tf_old_cobble", .84), "chapel": (DC + "pl_andorhal_paving_sl", .92), "nave": ("frontier_town/interiors/floor_carpet_red", .66), "square": (DC + "pl_lightshope_stone_sl", .80), "crypt": (DC + "pl_scourge_cracked_sl", .96)}, walls=_WALL, cfg=dict(ao=0.38, lip_col=(0.66, 0.58, 0.50), deep_dark=0.40, foam_col=(180, 170, 160)),
        bosses=[(75, 93, "Brother Garrick Thorne"), (75, 66, "Captain Elric Stane"), (127, 44, "High Inquisitor Aldric"), (75, 36, "Brother Corwin Ashe"), (74, 15, "High Inquisitor Whitemane")], final="High Inquisitor Whitemane", chests=[(6, 95), (144, 95), (120, 67)],
        dressing=[("ek_dry_fountain", 75, 113, 9, "core"), *[("ek_angel_statue", x, y, 6, "core") for x, y in ((60, 101), (90, 101), (60, 120), (90, 120))], *_rows("ql_lantern_post", 5, (68, 82), (90, 100, 124, 133)), *_rows("dm_planter_r", 3, (34, 44, 106, 116), (103, 117)), ("ek_wayshrine", 26, 101, 5, "core"), ("ek_wayshrine", 124, 101, 5, "core"), ("ek_cross_crows", 32, 126, 5, "core"), ("ek_cross_crows", 118, 126, 5, "core"),
                  ("ek_stable_block", 44, 132, 7, "core"), ("ek_scarlet_tent", 106, 132, 7, "core"), (_BANNER, 66, 84, 6, "core"), (_BANNER, 84, 84, 6, "core"), *_rows("sm_pew", 4, (56, 64, 86, 94), (42, 48, 54, 60)), *_rows("sm_stone_column", 9, (51, 99), (32, 42, 52, 62)), ("sm_lectern", 75, 30, 4, "core"), *_rows("dg_chandelier", 5, (75,), (50,), "wall"),
                  ("sm_altar", 75, 9, 5, "core"), ("sm_sarcophagus", 61, 11, 5, "core"), ("sm_sarcophagus", 89, 11, 5, "core"), ("hg_organ", 48, 12, 7, "core"), ("hg_reliquary", 101, 12, 6, "core"), ("hg_choir_stall", 52, 20, 4, "core"), ("hg_choir_stall", 98, 20, 4, "core"), ("sm_candelabra", 68, 9, 5, "core"), ("sm_candelabra", 82, 9, 5, "core"), ("sm_interrogation_chair", 127, 38, 5, "core")],
        bits=[],
        packs=[_p(38, 75, 127, "Scarlet Centurion", "Scarlet Sorcerer", "Scarlet Centurion"), _p(38, 36, 110, "Scarlet Champion", "Scarlet Monk", "Scarlet Wizard"), _p(39, 114, 110, "Scarlet Centurion", "Scarlet Abbot", "Scarlet Sorcerer"), _p(39, 58, 92, "Scarlet Champion", "Scarlet Wizard"), _p(39, 94, 92, "Scarlet Monk", "Scarlet Centurion"),
               _p(40, 75, 54, "Scarlet Champion", "Scarlet Abbot", "Scarlet Monk"), _p(40, 60, 34, "Scarlet Sorcerer", "Scarlet Wizard"), _p(40, 120, 52, "Scarlet Centurion", "Scarlet Wizard"), _p(41, 90, 33, "Scarlet Champion", "Scarlet Champion", "Scarlet Abbot"), _p(41, 50, 17, "Scarlet Wizard", "Scarlet Sorcerer")]),
}
for _n, _q in PLANS.items():
    _q.update(region="Eastern Tirisfal", baked=BAKED[_n])
KIT = CaveKit("scarlet_monastery", PLANS)
#: Mograine stands with Whitemane: one fight, one hoard
PACK = {CATHEDRAL: {"High Inquisitor Whitemane": [(80, 17, "Scarlet Commander Mograine")]}}
#: what the content builder and the QA ask of a wing
WING = {n: dict(size=p["size"], door=p["door"], final=p["final"], pack=PACK.get(n, {}), bosses=[(*b, True) for b in p["bosses"]],
                trash=[[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in p["packs"]]) for n, p in PLANS.items()}


def build_wing(name):
    zone, b = KIT.build(name)
    zone.boss_pack = dict(PACK.get(name, {}))
    return zone, b


def generate_wing(name):
    zone = KIT.generate(name)
    zone.boss_pack = dict(PACK.get(name, {}))
    return zone


#: THE LIGHT (redrawn 23 Dec 2026). What you'd tell a friend: the Cathedral's big window's lying on the grass. The light comes through it and falls right
#: across the lawn in colours, noon or midnight, it makes no odds. And there's somebody standing in it with
#: their hands up. You look at the window, and there isn't.
from tools.zone_shapes import Shapes  # noqa: E402

GS = Shapes(64, 52, 811)
LAND = GS.poly([(3, 9), (24, 9), (40, 8), (60, 9), (62, 20), (59, 28), (62, 38), (58, 48), (46, 50), (36, 48), (32, 51), (28, 48), (14, 50), (4, 46), (2, 34), (5, 24), (2, 15)], 0.7, seed=2)


def _pane(u0, v0, u1, v1):
    """A pane of the window where it lies on the grass: u across it (-1 to 1), v from the Cathedral's step (0) to the point of the arch (1)."""
    at = lambda u, v: (49.5 - 8.5 * v + u * (6.0 + 2.6 * v), 17.5 + 28.5 * v)                                      # noqa: E731
    return GS.poly([at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)], 0.06, smooth=False, seed=3)


_at = lambda u, v: (49.5 - 8.5 * v + u * (6.0 + 2.6 * v), 17.5 + 28.5 * v)                                         # noqa: E731
WINDOW = GS.poly([_at(-1, 0), _at(1, 0), _at(1, 0.62), _at(0.8, 0.79), _at(0.45, 0.92), _at(0, 1.02), _at(-0.45, 0.92), _at(-0.8, 0.79), _at(-1, 0.62)], 0.1, smooth=False, seed=4)
_us, _vs = (-1.0, -0.36, 0.36, 1.0), (0.0, 0.17, 0.34, 0.51, 0.68, 0.85, 1.05)
_COL = ("red", "blue", "gold", "blue", "red", "green", "gold", "blue", "red", "red", "green", "blue", "blue", "red", "gold", "green", "blue", "red")
_who = GS.many([GS.ell(*_at(0.0, 0.255), 1.25, 1.35, 0, 0.08, seed=5), GS.poly([_at(-0.07, 0.29), _at(0.07, 0.29), _at(0.27, 0.335), _at(0.17, 0.47), _at(0.36, 0.76), _at(-0.36, 0.76), _at(-0.17, 0.47), _at(-0.27, 0.335)], 0.08, smooth=False, seed=6),
    *[GS.stroke([_at(q * 0.20, 0.345), _at(q * 0.52, 0.33), _at(q * 0.58, 0.215)], [0.75, 0.6, 0.55], 0.06, smooth=False, seed=7) for q in (-1, 1)]])
PANES = {c: (GS.many([_pane(_us[k % 3] + 0.035, _vs[k // 3] + 0.010, _us[k % 3 + 1] - 0.035, _vs[k // 3 + 1] - 0.010) for k in range(18) if _COL[k] == c]) & WINDOW.grow(-0.35)) - _who.grow(0.3) for c in ("red", "blue", "gold", "green")}
WALKS = GS.many([GS.stroke(p, w, 0.35, seed=1 + i) for i, (p, w) in enumerate([([(32, 51), (32, 32)], 2.2), ([(32, 32), (32, 14)], 2.2), ([(32, 30), (24, 22), (14, 15)], 1.7), ([(32, 30), (42, 19), (50, 15)], 1.7), ([(32, 33), (22, 36), (12, 35.5)], 1.7)])]) + GS.ell(32, 30, 5.6, 4.6, 0, 0.4, seed=4)
STEPS = GS.many([GS.ell(x, 13.5, 6, 3, 0, 0.4, seed=5) for x in (14, 32, 50)])
EARTH = GS.poly([(4, 20), (16, 18), (24, 26), (22, 36), (24, 44), (12, 48), (4, 44)], 0.8, seed=6)


def build_grounds():
    W, H = 64, 52
    zone = Tilemap(GROUNDS, W, H, "The walled close inside the Scarlet Monastery's gate: the burial ground to the "
                                  "west and the monastery's three doors to the north.")
    zone.is_cave = False
    zone.region = "Eastern Tirisfal"
    b = Builder(zone, wall_id="wall", floor_id="stone")
    from tools.zone_shapes import carve
    carve(zone, LAND, "stone")                            # the close
    gx, gy = GROUNDS_GATE
    zone.collision_layer[gy][gx] = None
    zone.collision_layer[gy - 1][gx] = None
    # THE THREE HOUSES stand against the north wall, each over its own door: the Library's chapel, the Armory's
    # gatehouse and the Cathedral's front. The Graveyard's way down is the crypt chapel in the cemetery.
    for path, wing, h in ((BLD + "bd_seized_chapel.png", LIBRARY, 10), (BLD + "hearthglen_keep_gate.png", ARMORY, 10),
                          (BLD + "sm_facade.png", CATHEDRAL, 12), (BLD + "crypt_chapel.png", GRAVEYARD, 8)):
        x, y = GROUNDS_DOORS[wing]
        b.prop(path, x, y - 1, h, solid=True)
    for (x, y) in GROUNDS_DOORS.values():
        zone.collision_layer[y][x] = None
    # the burial ground, in no kind of order
    for i, (x, y) in enumerate([(7, 22), (17, 21), (21, 27), (5, 28), (19, 32), (6, 40), (10, 45), (17, 41), (21, 39), (15, 46)]):
        b.prop(UF + "gravestone_cluster.png" if i % 3 else PL + "dw_gravestone.png" if (ROOT_PL / "dw_gravestone.png").exists() else UF + "gravestone_cluster.png", x, y, 3, solid=False)
    b.prop(EK + "ek_cemetery_fence.png", 12, 19, 3, solid=False)
    b.prop(EK + "ek_angel_statue.png", 23, 17, 5, solid="core")
    b.prop(EK + "ek_angel_statue.png", 41, 17, 5, solid="core")
    b.prop(EK + "ek_dry_fountain.png", 32, 32, 7, solid="core")            # the close's centre
    for (name, x, y, h) in [("ek_dead_oak", 25, 45, 7), ("ek_dead_oak", 7, 34, 7), ("ek_pine_tall", 59, 20, 7), ("ek_pine_tall", 60, 45, 7), ("ek_pine_tall", 56, 49, 6), ("ek_dead_oak", 23, 24, 6), ("ek_willow", 58, 34, 6)]:
        b.prop(EK + name + ".png", x, y, h, solid="core")
    for (x, y) in [(28, 46), (36, 46), (28, 18), (36, 18)]:                # the Crusade's banners, along the walk
        b.prop(EK + "ek_scarlet_banner.png", x, y, 4, solid=False)
    b.prop(PL + "sc_war_tent.png", 56, 28, 5, solid="core")
    b.prop(EK + "ek_scarlet_crates.png", 58, 40, 3, solid="core")
    b.verify((gx, gy - 2), [(x, y, n) for n, (x, y) in GROUNDS_DOORS.items()])
    zone.add_subzone(GROUNDS, 0, 0, W, H)
    return zone, b


def build_grounds_baked():
    return build_grounds()


def generate_grounds():
    zone, _b = build_grounds()
    from tools.handbuilt_vot_caves import register_baked
    register_baked(zone, BAKED[GROUNDS])
    return zone


if __name__ == "__main__":
    for n in WINGS:
        z = generate_wing(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in KIT.E.SKIPPED if k[0] == n])
    z, b = build_grounds()
    print(GROUNDS, z.width, "x", z.height, "| reachable", len(b.reachable((GROUNDS_GATE[0], GROUNDS_GATE[1] - 2))))
