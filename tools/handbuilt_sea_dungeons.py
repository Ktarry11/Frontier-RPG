"""
Hand-built: the sea's five dungeons, heroic only at item level 69 (world/heroic.HEROIC_ONLY). One floor each, seven or
eight bosses, off the sea's own maps. Nothing here is a WoW dungeon.

Kyle, 9 Dec 2026: "Two dungeons, heroic only" (the Coral Throne and the Drowned Lantern), "Item level 69, no set";
10 Dec 2026: "Let's aim for 5 unique Dungeons each with 7+ bosses (or more) so we get variety of loot for all
classes/spec". Each one has a shape of its own:

THE DROWNED FLEET (200x150), shallows: in from the Outer Reef's Brass Graveyard. A graveyard of hulls, branching like
    a wrecked fleet: the Grave Gate -> the Bosun's Deck (west) and the Bow Garden (east) -> the Gun Deck (Old Grindtooth
    at its far end) -> the Salvage Yard, the Drowned Chapel and the Whalers' Hold -> the Counting Room -> the Admiral's
    Cabin.
THE TIDE-SPIRE (180x170), kelp: in from the Holdfasts' Tide-Spire Outpost. A ring of chambers round the old spire, climbing
    clockwise: the Root Gate -> the Barracks Ring (Nethiss) -> the Brood Pools (Hisska) -> the Holdfast Hall (the
    Colossus) -> the Singing Gallery (Lyssara) -> the Net Loft (Vashaal) -> the Spire Heart (the Column-Warden, in the
    middle) -> up to the Queen's Hand's Audience (Iskarra).
THE CORAL THRONE (170x190), coral: in from the Brine Marches' Throne Door. A processional: the Gate Hall (Zhaal) -> the
    Avenue of Coral with its courts either side, the Eel Pits (Ssorvek), the Song Court (Nyssa), the Executioner's
    Yard and the Pearl Library (Ilvaree) -> down under the palace into the Older City (the First Sentinel) -> the
    Prince's Court (Thalassar) -> the Throne Room (Sythara).
THE BLACK CHIMNEYS (200x160), abyss: in from the Glow Plains' Vent Fields. Chambers strung along channels of vent-fire,
    no straight lines: the Smoke Door -> the Brood Vents (Chimney-Mother) -> the Smoker Stacks (Smoulderheart) -> the
    Lost Camp (Sefa Tuilagi) -> the Gulper's Drop and the Drift (the Long Chain) -> the Glass Field (the Deepglass
    Warden) -> the Kettle (Kettleheart).
THE DROWNED LANTERN (190x190), abyss: in from the Lantern Floor's sealed door. Rings round a well: the Sealed Door (the
    Door-Warden) -> the Lamp Streets, round the outer ring (the Lamplighter, the Chorister, the Archivist) -> the Inner
    Ring (the Keeper Who Stayed, the Thrall-Mother) -> the Council Steps (the Elder of the Unlit Light) -> the Lantern
    Well (the First Lantern).

Every boss but the last can be walked past (Kyle: "if people want to skip bosses they can"). Each has a fast exit past its
last boss. HARD CONTRACTS (world/portal_manager.py): each DOOR <-> its sea map's door, each FAST_EXIT -> the same map.
"""
import random
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder

SEA = "assets/tiles/sea/props/"

FLEET, SPIRE, THRONE, CHIMNEYS, LANTERN = ("The Drowned Fleet", "The Tide-Spire", "The Coral Throne",
                                           "The Black Chimneys", "The Drowned Lantern")
FLOORS = (FLEET, SPIRE, THRONE, CHIMNEYS, LANTERN)
#: the sea map each one opens off, its door there, and where you come back out
OUTSIDE = {FLEET: ("The Outer Reef", (24, 100), (24, 97)),
           SPIRE: ("The Holdfasts", (126, 34), (126, 31)),
           THRONE: ("The Brine Marches", (80, 116), (80, 112)),
           CHIMNEYS: ("The Glow Plains", (158, 22), (158, 19)),
           LANTERN: ("The Lantern Trench", (70, 148), (70, 145))}
TIER = {FLEET: "shallows", SPIRE: "kelp", THRONE: "coral", CHIMNEYS: "abyss", LANTERN: "abyss"}
SLUG = {FLEET: "drowned_fleet", SPIRE: "tide_spire", THRONE: "coral_throne", CHIMNEYS: "black_chimneys",
        LANTERN: "drowned_lantern"}
BAKED = {f: f"assets/tiles/sea/baked_{SLUG[f]}" for f in FLOORS}
DESC = {
    FLEET: "Hulls from every sea there ever was, piled on one reef and rotting into each other. Something in the holds "
           "keeps count, and the drowned crews still keep their stations.",
    SPIRE: "The naga's outpost in a ruin far older than they are: a ring of halls round a spire of pale stone carved in "
           "spirals nobody living can read. The kelp's grown in through every window.",
    THRONE: "Sythara's palace, grown from living coral over a city that was here before the Court. The avenue's lined "
            "with her courts, and the throne room sits on top of the old city's heart.",
    CHIMNEYS: "A field of black smokers on the deep floor, roofed over by their own mineral. The water's hot enough to "
              "cook in, and the things that live here like it that way.",
    LANTERN: "The Oaren's sealed city, shut from the inside a very long time ago. The light-posts still stand in the "
             "streets, and none of them shine the way they should.",
}

DOOR = {f: None for f in FLOORS}
FAST_EXIT = {}

FLOOR = {
    FLEET: dict(
        size=(200, 150), start=(100, 145), door=(100, 148), exit=(186, 8),
        rooms={
            "The Grave Gate":       ("rect", 86, 128, 114, 145, 3),
            "The Bosun's Deck":     ("lobes", [(52, 118, 18, 10), (30, 110, 9, 7)]),
            "The Bow Garden":       ("lobes", [(148, 118, 18, 10), (170, 110, 9, 7)]),
            "The Gun Deck":         ("rect", 40, 80, 160, 94, 2),
            "The Salvage Yard":     ("lobes", [(40, 54, 16, 11), (20, 44, 9, 7)]),
            "The Drowned Chapel":   ("lobes", [(100, 58, 14, 9), (100, 46, 6, 5)]),
            "The Whalers' Hold":    ("lobes", [(160, 54, 16, 11), (180, 44, 9, 7)]),
            "The Counting Room":    ("lobes", [(64, 20, 14, 9), (46, 14, 7, 6)]),
            "The Admiral's Cabin":  ("lobes", [(140, 20, 20, 12), (166, 12, 8, 6)]),
        },
        passages=[([(100, 149), (100, 140)], 2),
                  ([(88, 132), (72, 124), (62, 120)], 2), ([(112, 132), (128, 124), (138, 120)], 2),
                  ([(50, 108), (52, 94)], 2), ([(150, 108), (148, 94)], 2),
                  ([(56, 80), (48, 64)], 2), ([(100, 80), (100, 67)], 2), ([(144, 80), (152, 64)], 2),
                  ([(44, 43), (54, 28)], 2), ([(100, 41), (88, 26), (78, 22)], 2),
                  ([(78, 18), (120, 18)], 2), ([(166, 43), (152, 30)], 2), ([(170, 10), (186, 8)], 2)],
        cells=[(2, 74, 12, 84), (188, 74, 198, 84), (92, 2, 104, 10)],
        cell_links=[([(12, 79), (40, 86)], 1), ([(188, 79), (160, 86)], 1), ([(98, 10), (98, 18)], 1)],
        deep=[],
        bosses=[(30, 110, "Bosun Corrigan, the Barnacle-Bound"), (170, 110, "The Weeping Figurehead"),
                (154, 87, "Old Grindtooth"), (20, 44, "Number Nine"), (100, 46, "The Drowned Chaplain"),
                (180, 44, "Ezra Vane, the Whaler's Ghost"), (46, 14, "The Tallyman"),
                (140, 16, "Admiral Halloway Grey")],
        final="Admiral Halloway Grey",
        dressing=[
            ("stv_wreck_hull", 76, 136, 7), ("az_wreck_prow", 122, 136, 6), ("ab_figurehead", 160, 114, 5),
            ("stv_chain_heap", 36, 118, 2), ("stv_broken_mast", 64, 112, 4), ("stv_wreck_bow", 140, 112, 5),
            ("stv_chain_heap", 80, 88, 2), ("pw_brass_heap", 118, 88, 3), ("stv_strongbox", 58, 86, 2),
            ("pw_brass_heap", 30, 56, 3), ("kf_air_pump", 50, 50, 4), ("ab_bones_helmet", 92, 60, 2),
            ("pw_drying_net", 168, 58, 3), ("ab_bones_helmet", 150, 50, 2), ("stv_strongbox", 70, 16, 2),
            ("stv_wreck_hull", 128, 26, 7), ("sea_barnacle_rock", 152, 14, 3)],
    ),
    SPIRE: dict(
        size=(180, 170), start=(90, 164), door=(90, 168), exit=(174, 152),
        rooms={
            "The Root Gate":                ("rect", 76, 148, 104, 165, 3),
            "The Barracks Ring":            ("lobes", [(44, 138, 18, 11), (24, 130, 8, 6)]),
            "The Brood Pools":              ("lobes", [(24, 92, 15, 18), (14, 74, 7, 6)]),
            "The Holdfast Hall":            ("lobes", [(40, 40, 20, 14), (26, 26, 8, 6)]),
            "The Singing Gallery":          ("lobes", [(90, 26, 18, 10)]),
            "The Net Loft":                 ("lobes", [(142, 40, 20, 14), (156, 26, 8, 6)]),
            "The Spire Heart":              ("lobes", [(90, 88, 24, 20)]),
            "The Queen's Hand's Audience":  ("lobes", [(156, 104, 16, 22), (164, 128, 8, 7)]),
        },
        passages=[([(90, 169), (90, 160)], 2),
                  ([(78, 154), (60, 146), (52, 142)], 2), ([(30, 130), (24, 104)], 2), ([(24, 80), (34, 50)], 2),
                  ([(58, 34), (74, 28)], 2), ([(106, 28), (124, 34)], 2),
                  ([(100, 80), (114, 70), (142, 54)], 2), ([(156, 86), (156, 70), (142, 50)], 2),
                  ([(164, 132), (174, 152)], 2)],
        cells=[(76, 132, 86, 140), (4, 150, 14, 160), (166, 4, 176, 14)],
        cell_links=[([(82, 140), (82, 148)], 1), ([(14, 155), (26, 140)], 1), ([(166, 10), (160, 26)], 1)],
        deep=[(90, 88, 6, 4)],
        pillars=[(78, 78), (100, 78), (78, 98), (100, 98)],
        bosses=[(24, 130, "Spire-Captain Nethiss"), (14, 74, "Hisska the Brood-Tender"),
                (26, 26, "The Holdfast Colossus"), (90, 22, "Siren Lyssara"), (156, 26, "Tidehunter Vashaal"),
                (90, 104, "The Column-Warden"), (164, 128, "Lady Iskarra, the Queen's Hand")],
        final="Lady Iskarra, the Queen's Hand",
        dressing=[
            ("kf_ancient_column", 80, 152, 7), ("kf_ancient_column", 100, 152, 7), ("kf_court_banner", 90, 150, 5),
            ("kf_naga_war_tent", 50, 134, 6), ("dc_weapon_rack", 36, 142, 3), ("kf_coilspawn_nest", 22, 96, 4),
            ("kf_coilspawn_nest", 30, 86, 4), ("kf_holdfast", 46, 36, 7), ("kf_kelp_stalk", 34, 48, 7),
            ("kf_gas_bladders", 54, 46, 3), ("kf_naga_shrine", 82, 22, 6), ("dc_anemone_garden", 100, 30, 3),
            ("pw_drying_net", 138, 36, 3), ("kf_naga_war_tent", 148, 48, 6), ("kf_ancient_column", 72, 88, 8),
            ("kf_ancient_column", 108, 88, 8), ("dc_sythara_statue", 150, 100, 6), ("kf_court_banner", 160, 116, 5)],
    ),
    THRONE: dict(
        size=(170, 190), start=(85, 185), door=(85, 188), exit=(85, 2),
        rooms={
            "The Gate Hall":            ("rect", 66, 160, 104, 184, 3),
            "The Avenue of Coral":      ("rect", 76, 96, 94, 158, 1),
            "The Eel Pits":             ("lobes", [(40, 140, 18, 12), (22, 132, 7, 6)]),
            "The Song Court":           ("lobes", [(130, 140, 18, 12), (148, 132, 7, 6)]),
            "The Executioner's Yard":   ("lobes", [(40, 104, 16, 12), (24, 96, 7, 6)]),
            "The Pearl Library":        ("lobes", [(130, 104, 16, 12), (146, 96, 7, 6)]),
            "The Older City":           ("lobes", [(85, 70, 30, 14), (50, 66, 8, 7), (120, 66, 8, 7)]),
            "The Prince's Court":       ("lobes", [(85, 42, 18, 9)]),
            "The Throne Room":          ("lobes", [(85, 16, 26, 11), (60, 10, 6, 5), (110, 10, 6, 5)]),
        },
        passages=[([(85, 189), (85, 180)], 3), ([(85, 164), (85, 152)], 3),
                  ([(76, 140), (58, 140)], 2), ([(94, 140), (112, 140)], 2),
                  ([(76, 104), (56, 104)], 2), ([(94, 104), (114, 104)], 2),
                  ([(85, 96), (85, 84)], 3), ([(85, 56), (85, 51)], 2), ([(85, 33), (85, 27)], 2),
                  ([(85, 5), (85, 2)], 2)],
        cells=[(4, 160, 14, 170), (156, 160, 166, 170), (4, 40, 14, 50)],
        cell_links=[([(14, 165), (30, 148)], 1), ([(156, 165), (140, 148)], 1), ([(14, 45), (50, 60)], 1)],
        deep=[(40, 140, 6, 3)],
        pillars=[(78, 112), (90, 112), (78, 128), (90, 128), (78, 144), (90, 144)],
        bosses=[(85, 166, "Gate-Captain Zhaal"), (22, 132, "Eelmaster Ssorvek"), (148, 132, "Tidecaller Nyssa"),
                (24, 96, "The Coral Executioner"), (146, 96, "Court Sorceress Ilvaree"),
                (85, 66, "The First Sentinel"), (85, 40, "Prince Thalassar"), (85, 12, "Queen Sythara")],
        final="Queen Sythara",
        dressing=[
            ("dc_guard_post", 72, 176, 5), ("dc_guard_post", 98, 176, 5), ("kf_court_banner", 76, 164, 5),
            ("kf_court_banner", 94, 164, 5), ("dc_spawning_pen", 46, 146, 5), ("kf_coilspawn_nest", 32, 136, 4),
            ("dc_brain_coral_ring", 130, 146, 4), ("dc_anemone_garden", 140, 136, 3), ("dc_weapon_rack", 44, 110, 3),
            ("dc_giant_clam", 126, 110, 4), ("dc_trained_fan", 136, 100, 4), ("dc_oaren_lightpost", 66, 72, 5),
            ("dc_oaren_lightpost", 104, 72, 5), ("kf_ancient_column", 58, 64, 7), ("kf_ancient_column", 112, 64, 7),
            ("dc_pillar_coral", 74, 42, 5), ("dc_pillar_coral", 96, 42, 5), ("dc_sythara_statue", 70, 16, 6),
            ("dc_sythara_statue", 100, 16, 6), ("kf_court_banner", 85, 26, 5)],
    ),
    CHIMNEYS: dict(
        size=(200, 160), start=(20, 154), door=(20, 158), exit=(186, 8),
        rooms={
            "The Smoke Door":        ("lobes", [(22, 146, 12, 9)]),
            "The Brood Vents":       ("lobes", [(60, 132, 16, 11), (76, 144, 7, 6)]),
            "The Smoker Stacks":     ("lobes", [(36, 96, 18, 12), (20, 84, 8, 7)]),
            "The Lost Camp":         ("lobes", [(86, 92, 14, 10), (98, 80, 6, 5)]),
            "The Gulper's Drop":     ("lobes", [(140, 118, 18, 12), (160, 128, 8, 7)]),
            "The Drift":             ("lobes", [(150, 72, 20, 14), (172, 64, 7, 6)]),
            "The Glass Field":       ("lobes", [(70, 40, 20, 13), (50, 30, 7, 6)]),
            "The Kettle":            ("lobes", [(150, 26, 22, 14), (176, 18, 7, 6)]),
        },
        passages=[([(20, 159), (20, 152)], 2),
                  ([(32, 142), (44, 136)], 2), ([(56, 121), (46, 108)], 2), ([(54, 96), (72, 92)], 2),
                  ([(76, 136), (104, 128), (122, 120)], 2), ([(140, 106), (146, 86)], 2),
                  ([(100, 88), (126, 78), (130, 74)], 2), ([(80, 82), (74, 53)], 2), ([(90, 40), (128, 30)], 2),
                  ([(150, 58), (150, 40)], 2), ([(176, 14), (186, 8)], 2)],
        cells=[(4, 120, 14, 130), (186, 100, 196, 110), (104, 4, 116, 12)],
        cell_links=[([(14, 125), (30, 100)], 1), ([(186, 105), (150, 118)], 1), ([(110, 12), (128, 26)], 1)],
        deep=[(60, 132, 5, 3), (36, 96, 6, 3), (140, 118, 5, 3), (70, 40, 6, 3), (150, 26, 7, 4)],
        bosses=[(76, 144, "Chimney-Mother"), (20, 84, "Smoulderheart"), (98, 80, "Expedition Leader Sefa Tuilagi"),
                (160, 128, "The Gulper King"), (172, 64, "The Long Chain"), (50, 30, "The Deepglass Warden"),
                (150, 18, "Kettleheart, the Vent's Core")],
        final="Kettleheart, the Vent's Core",
        dressing=[
            ("ab_black_smoker", 12, 140, 6), ("ab_vent_rock", 32, 150, 3), ("ab_vent_cluster", 52, 126, 5),
            ("ab_tube_worms", 68, 138, 3), ("ab_black_smoker", 26, 100, 7), ("ab_black_smoker", 46, 90, 6),
            ("ab_bones_helmet", 82, 96, 2), ("kf_air_pump", 92, 98, 4), ("ab_glass_sponge", 132, 124, 4),
            ("ab_dead_veil", 148, 112, 4), ("ab_glow_anemones", 142, 78, 3), ("ab_sea_pen", 160, 70, 4),
            ("ab_ore_vent", 62, 46, 4), ("ab_glass_sponge", 80, 34, 4), ("ab_black_smoker", 138, 22, 7),
            ("ab_vent_cluster", 162, 32, 5)],
    ),
    LANTERN: dict(
        size=(190, 190), start=(95, 184), door=(95, 188), exit=(95, 70),
        rooms={
            "The Sealed Door":        ("rect", 82, 166, 108, 185, 3),
            "The Lamp Streets West":  ("lobes", [(36, 130, 18, 14), (22, 112, 8, 6)]),
            "The Lamp Streets North": ("lobes", [(60, 36, 22, 12), (40, 26, 8, 6)]),
            "The Lamp Streets East":  ("lobes", [(156, 130, 18, 14), (170, 112, 8, 6)]),
            "The Archive Ring":       ("lobes", [(142, 40, 20, 12), (160, 26, 8, 6)]),
            "The Inner Ring":         ("lobes", [(95, 128, 24, 12), (70, 118, 7, 6), (120, 118, 7, 6)]),
            "The Council Steps":      ("lobes", [(95, 100, 16, 8)]),
            "The Lantern Well":       ("lobes", [(95, 76, 20, 12)]),
        },
        passages=[([(95, 189), (95, 180)], 3),
                  ([(82, 172), (52, 156), (40, 144)], 2), ([(108, 172), (138, 156), (152, 144)], 2),
                  ([(30, 116), (30, 60), (40, 40)], 2), ([(166, 116), (166, 60), (156, 50)], 2),
                  ([(82, 36), (122, 38)], 2), ([(95, 168), (95, 136)], 2), ([(95, 118), (95, 106)], 2),
                  ([(95, 92), (95, 88)], 2)],
        cells=[(4, 170, 14, 180), (176, 170, 186, 180), (88, 4, 102, 14)],
        cell_links=[([(14, 175), (30, 140)], 1), ([(176, 175), (162, 140)], 1), ([(95, 14), (95, 37)], 1)],
        deep=[(95, 76, 6, 3)],
        pillars=[(80, 70), (108, 70), (80, 82), (108, 82)],
        bosses=[(95, 168, "The Door-Warden Who Waited"), (22, 112, "The Last Lamplighter"),
                (40, 26, "The Dimmed Chorister"), (160, 26, "The Hollow Archivist"),
                (70, 118, "The Keeper Who Stayed"), (120, 118, "The Thrall-Mother"),
                (95, 98, "The Elder of the Unlit Light"), (95, 72, "The First Lantern")],
        final="The First Lantern",
        dressing=[
            ("ab_lantern_door", 95, 176, 9), ("ab_dark_lightpost", 86, 180, 5), ("ab_dark_lightpost", 104, 180, 5),
            ("ab_fallen_lightpost", 44, 136, 4), ("ab_dark_lightpost", 26, 124, 5), ("ab_oaren_ring", 60, 42, 4),
            ("ab_dark_lightpost", 72, 30, 5), ("ab_fallen_lightpost", 150, 136, 4), ("ab_dark_lightpost", 168, 124, 5),
            ("ab_oaren_shrine", 140, 34, 6), ("ab_whispering_crack", 132, 46, 3), ("ab_dark_lightpost", 82, 124, 5),
            ("ab_dark_lightpost", 108, 124, 5), ("ab_oaren_shrine", 95, 96, 5), ("ab_whispering_crack", 86, 84, 3),
            ("ab_bones_helmet", 112, 132, 2)],
    ),
}
#: props not in the sea's own sheet: the Outer Reef's wrecks (Stranglethorn's and Azshara's)
PROP_DIRS = {"stv_": "assets/tiles/stranglethorn/props/", "az_": "assets/tiles/azshara/props/"}

BOSSES = {}


def _prop_path(name):
    for pre, d in PROP_DIRS.items():
        if name.startswith(pre):
            return d + name + ".png"
    return SEA + name + ".png"


def _shape(b, spec, base=None):
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        b.rect(x0, y0, x1, y1, chamfer=(spec[5] if len(spec) > 5 else 0), base=base)
    else:
        b.lobes(spec[1], base=base)
        hub = spec[1][0][:2]
        for lobe in spec[1][1:]:
            b.corridor([hub, lobe[:2]], width=2)


def _reach(zone, start):
    seen, q = {start}, deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n not in seen and 0 <= n[0] < zone.width and 0 <= n[1] < zone.height and zone.is_walkable(*n):
                seen.add(n)
                q.append(n)
    return seen


def _seal(zone, start):
    seen = _reach(zone, start)
    for y in range(zone.height):
        for x in range(zone.width):
            if (x, y) not in seen and zone.is_walkable(x, y):
                zone.collision_layer[y][x] = "rock"


def _dress(b, spec):
    z = b.zone
    taken = {(x, y) for (x, y, _n) in spec["bosses"]}
    for (name, x, y, h) in spec["dressing"]:
        spot = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-3, 4) for dx in range(-3, 4)
                    if z.is_walkable(x + dx, y + dy)
                    and all(abs(x + dx - bx) > 2 or abs(y + dy - by) > 2 for (bx, by) in taken)), default=None)
        if spot is None:
            raise AssertionError((z.name, "prop with no floor within reach", name, x, y))
        b.prop(_prop_path(name), spot[1], spot[2], h, solid=False, fraction=0.3)


def build_floor(name):
    spec = FLOOR[name]
    W, H = spec["size"]
    zone = Tilemap(name, W, H, DESC[name])
    zone.is_cave = True
    zone.region = OUTSIDE[name][0]
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for r in spec["rooms"].values():
        _shape(b, r)
    for (x0, y0, x1, y1) in spec["cells"]:
        b.rect(x0, y0, x1, y1, chamfer=1)
    for pts, wdt in spec["passages"] + spec["cell_links"]:
        b.corridor(pts, width=wdt)
    for d in spec["deep"]:
        b.lobes([d], base="lava")
    for (x, y) in spec.get("pillars", []):
        for yy in range(y, y + 2):
            for xx in range(x, x + 2):
                zone.collision_layer[yy][xx] = "rock"
    for (dx, dy) in (spec["door"], spec["exit"]):
        for yy in (dy - 1, dy, dy + 1):
            if 0 <= yy < H:
                zone.collision_layer[yy][dx] = None
                if zone.base_layer[yy][dx] == "lava":
                    zone.set_tile(dx, yy, "stone", "base")
    _seal(zone, spec["start"])
    _dress(b, spec)
    _seal(zone, spec["start"])
    fixed = []
    for (x, y, n) in spec["bosses"]:
        if not zone.is_walkable(x, y) and not getattr(build_floor, "lenient", False):
            raise AssertionError((name, "boss standing in rock or the deep", n, x, y))
        fixed.append((x, y, n))
    BOSSES[name] = {n: (x, y) for (x, y, n) in fixed}
    final = next(f for f in fixed if f[2] == spec["final"])
    zone.boss_position = final[:2]
    zone.boss_positions = list(fixed)
    zone.chest_spots = [((x0 + x1) // 2, (y0 + y1) // 2) for (x0, y0, x1, y1) in spec["cells"]]
    seen = _reach(zone, spec["start"])
    missing = [t for t in fixed + [(x, y, "chest") for (x, y) in zone.chest_spots]
               + [(d[0], d[1], "door") for d in (spec["door"], spec["exit"])] if (t[0], t[1]) not in seen]
    if missing and not getattr(build_floor, "lenient", False):
        raise AssertionError((name, "unreachable", missing))
    zone.add_subzone(name, 0, 0, W, H)
    for rname, r in spec["rooms"].items():
        if r[0] == "rect":
            zone.add_subzone(rname, r[1], r[2], r[3] - r[1] + 1, r[4] - r[2] + 1)
        else:
            lb = r[1]
            x0 = min(cx - rx for (cx, cy, rx, ry) in lb)
            y0 = min(cy - ry for (cx, cy, rx, ry) in lb)
            x1 = max(cx + rx for (cx, cy, rx, ry) in lb)
            y1 = max(cy + ry for (cx, cy, rx, ry) in lb)
            zone.add_subzone(rname, x0, y0, x1 - x0 + 1, y1 - y0 + 1)
    return zone, b


def _baked(name):
    def f():
        return build_floor(name)[0], None
    return f


BUILD = {f: _baked(f) for f in FLOORS}



def _trash(name, zone):
    """Two or three to a pack (world/dungeon_packs pads them to the level-60 size), two packs a room that has a boss,
    three in a room that doesn't, none on the boss or by the doors. Seeded, so the map's the same every time."""
    from tools.sea_dungeons_data import TRASH
    rng = random.Random(f"sea-dungeon:{name}")
    spec = FLOOR[name]
    kinds = sorted(TRASH[name])
    bosses = [(x, y) for (x, y, _n) in spec["bosses"]]
    keep_off = bosses + [spec["door"], spec["exit"]]
    packs = []
    for rname, r in spec["rooms"].items():
        if r[0] == "rect":
            cx, cy = (r[1] + r[3]) // 2, (r[2] + r[4]) // 2
            rx, ry = (r[3] - r[1]) // 2, (r[4] - r[2]) // 2
        else:
            cx, cy, rx, ry = r[1][0]
        has_boss = any(abs(bx - cx) <= rx + 8 and abs(by - cy) <= ry + 8 for (bx, by) in bosses)
        for _i in range(2 if has_boss else 3):
            for _try in range(40):
                x = cx + rng.randint(-max(1, rx - 3), max(1, rx - 3))
                y = cy + rng.randint(-max(1, ry - 2), max(1, ry - 2))
                if zone.is_walkable(x, y) and all(abs(x - a) + abs(y - b) > 7 for (a, b) in keep_off):
                    n = rng.randint(2, 3)
                    picks = [rng.choice(kinds) for _ in range(n)]
                    packs.append([(x + dx, y, m) for dx, m in zip((0, 2, -2), picks)])
                    break
    return packs


def _snap(zone, spots, rad=6):
    out = []
    for (x, y, m) in spots:
        if zone.is_walkable(x, y):
            out.append((x, y, m, 60))
            continue
        best = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-rad, rad + 1) for dx in range(-rad, rad + 1)
                    if 0 <= x + dx < zone.width and 0 <= y + dy < zone.height and zone.is_walkable(x + dx, y + dy)),
                   default=None)
        if best is not None:
            out.append((best[1], best[2], m, 60))
    return out


def generate_floor(name):
    zone, _b = build_floor(name)
    from world.dungeon_packs import attach_packs
    spec = FLOOR[name]
    avoid = [spec["door"], spec["exit"]] + [tuple(b[:2]) for b in zone.boss_positions]
    attach_packs(zone, [p for p in (_snap(zone, p) for p in _trash(name, zone)) if p], avoid=avoid)
    from tools.handbuilt_vot_caves import register_baked
    import os
    if os.path.isdir(BAKED[name]):
        register_baked(zone, BAKED[name])
    for (x, y) in zone.chest_spots:
        if zone.get_tile(x, y, "interaction") is None:
            zone.set_tile(x, y, "chest", "interaction")
    from world import underwater_effects as UW
    UW.apply(zone, TIER[name])
    return zone


if __name__ == "__main__":
    import sys
    only = [f for f in FLOORS if SLUG[f] in sys.argv[1:]] or FLOORS
    for n in only:
        z, _b = build_floor(n)
        walk = sum(z.is_walkable(x, y) for y in range(z.height) for x in range(z.width))
        print(n, z.width, "x", z.height, "| walkable", walk, "| bosses", len(z.boss_positions))
        for y in range(0, z.height, 3):
            print(''.join('B' if any(abs(x - bx) < 2 and abs(y - by) < 3 for bx, by, _n in z.boss_positions)
                          else ('~' if z.base_layer[y][x] == "lava" else ('.' if z.is_walkable(x, y) else ' '))
                          for x in range(0, z.width, 2)))
