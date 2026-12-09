"""
Hand-built The Black Ordu, the Burning Steppes' home-brew dungeon (55-58), two floors, eleven bosses, off the West
Steppes' black grass (docs/burning_steppes_build_log.md).

Kyle, 9 Dec 2026: "One frontier zone and one home brew for it as well. Maybe one to help nine banner rep", then a
home-brew dungeon at 55-58, "11 boss 2 floor dungeon". Nothing here is a WoW dungeon. The Nine Banners used to be
ten. When the black dragonflight came down on the steppe, one clan made a bargain: ride for the dragons and keep
your herds. That clan is the Tenth Banner, in black felt and black horsehair, and the burners always know where the
herders' camps are because the Tenth Banner tells them. Their ordu, a khan's moving camp that stopped moving, stands
in a burned hollow in the black grass. Under it the dragons dug a kiln, and that's where the riders are remade.

THE BLACK ORDU (190x140, 55-57), in at the bottom from the West Steppes' black grass
    the Ash Gate -> west, the Horse Lines (Ongar the Herd-Burner) and east, the Felt Press (Mother Saran) -> both
    climb to the Archery Field (Arslan the Black Bow at its far end) -> north-west, the Eagle Mews (Burnfeather) and
    north-east, the Shaman's Ring (Tulga the Black Drum) -> both join the Khan's Great Ger (Khan Temir) -> the way
    down behind it
THE BLACK ORDU: THE KILN BELOW (170x140, 57-58)
    the Smoke Shaft -> the Branding Pens (Pyrestoker Vaegrim) -> east, the Brood Cells (Ashmaw the Broodguard) or
    south, the Remaking Kiln (the Remade) -> south-west, the Witch's Hollow (Altani, the Dragon's Voice) -> the
    Bargain Hall (Ghazrath the Patient) -> the fast exit up to the West Steppes

Nothing is forced: every boss but each floor's way down can be walked past (Kyle: "if people want to skip bosses they
can").

HARD CONTRACTS (world/portal_manager.py)
  The Ordu (95,138) <-> the West Steppes (100,164); its STAIR_DOWN <-> the Kiln's STAIR_UP; the Kiln's FAST_EXIT ->
  the West Steppes.
"""
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder

DP = "assets/tiles/dungeon_props/"
SN = "assets/tiles/southern_needles/props/"
BLD = "assets/buildings/"
NB = "assets/tiles/burning_steppes/props/"
CL = "assets/tiles/cave_landmarks/"
MU = "assets/tiles/mulgore/props/"

ORDU = "The Black Ordu"
KILN = "The Black Ordu: The Kiln Below"
FLOORS = (ORDU, KILN)
REGION = "The West Steppes"
BAKED = {ORDU: "assets/tiles/burning_steppes/baked_black_ordu", KILN: "assets/tiles/burning_steppes/baked_kiln_below"}
DESC = {
    ORDU: "A khan's camp in a burned hollow, every ger in it black felt and every standard black horsehair. It was a "
          "moving camp once. It hasn't moved since the dragons came, and the ash round it is ankle-deep.",
    KILN: "Under the ordu the black dragonflight dug down into the old burned plain, and the heat never leaves. There are "
          "pens down here, and cells full of eggs, and a kiln where riders go in and come out as something else.",
}

DOOR = {ORDU: (95, 138)}
STAIR_DOWN = {ORDU: (118, 4)}
STAIR_UP = {KILN: (20, 2)}
FAST_EXIT = {KILN: (166, 126)}

FLOOR = {
    ORDU: dict(
        size=(190, 140), start=(95, 134),
        rooms={
            "The Ash Gate":           ("rect", 80, 118, 110, 136, 3),
            "The Horse Lines":        ("lobes", [(44, 110, 18, 10), (24, 100, 8, 7), (56, 96, 7, 5)]),
            "The Felt Press":         ("lobes", [(146, 110, 18, 10), (166, 100, 8, 7), (134, 96, 7, 5)]),
            "The Archery Field":      ("rect", 40, 66, 150, 80, 2),
            "The Eagle Mews":         ("lobes", [(36, 36, 16, 11), (18, 26, 8, 7), (50, 24, 6, 5)]),
            "The Shaman's Ring":      ("lobes", [(154, 36, 16, 11), (172, 26, 8, 7), (140, 24, 6, 5)]),
            "The Khan's Great Ger":   ("lobes", [(95, 24, 22, 13), (72, 14, 7, 6), (118, 14, 7, 6)]),
        },
        deep=[],
        passages=[([(95, 139), (95, 132)], 2),
                  ([(82, 124), (70, 120), (60, 116)], 2), ([(108, 124), (120, 120), (130, 116)], 2),
                  ([(38, 100), (36, 88), (44, 80)], 2), ([(152, 100), (154, 88), (146, 80)], 2),
                  ([(46, 66), (42, 56), (38, 47)], 2), ([(144, 66), (148, 56), (152, 47)], 2),
                  ([(52, 32), (62, 28), (74, 26)], 2), ([(138, 32), (128, 28), (116, 26)], 2),
                  ([(118, 9), (118, 4)], 1)],
        cells=[(2, 60, 12, 70), (178, 60, 188, 70), (88, 48, 102, 56)],
        cell_links=[([(12, 65), (40, 72)], 1), ([(178, 65), (150, 72)], 1), ([(95, 56), (95, 66)], 1)],
        pillars=[],
        bosses=[(24, 100, "Ongar the Herd-Burner"), (166, 100, "Mother Saran, the Felt-Presser"),
                (142, 73, "Arslan the Black Bow"), (18, 26, "Burnfeather"), (172, 26, "Tulga the Black Drum"),
                (95, 20, "Khan Temir of the Tenth Banner")],
        final="Khan Temir of the Tenth Banner",
        doors=[DOOR[ORDU], STAIR_DOWN[ORDU]],
        dressing=[
            # the Ash Gate: two black standards and a burned cart
            (NB + "tb_black_standard", 84, 122, 6, False), (NB + "tb_black_standard", 106, 122, 6, False),
            (NB + "tb_cart_charred", 102, 132, 4, False),
            # the Horse Lines: the corral where the steeds are branded
            (NB + "nb_corral", 44, 112, 5, False), (NB + "tb_ger_black_small", 58, 104, 5, False),
            (SN + "sn_cook_fire", 32, 104, 2, False), (NB + "tb_black_standard", 22, 94, 5, False),
            # the Felt Press: the felt racks and the presser's ger
            (NB + "nb_felt_rack", 140, 112, 4, False), (NB + "nb_felt_rack", 154, 106, 4, False),
            (NB + "tb_ger_black", 166, 94, 7, False), (NB + "tb_cart_charred", 130, 104, 4, False),
            # the Archery Field: targets of stacked felt down one side, standards along the other
            (DP + "bbc_weapon_rack", 52, 70, 3, False), (DP + "bbc_weapon_rack", 74, 70, 3, False),
            (NB + "tb_black_standard", 64, 78, 5, False), (NB + "tb_black_standard", 110, 78, 5, False),
            (DP + "bbc_skull_pile", 128, 70, 2, False), (NB + "tb_ger_black_small", 148, 68, 5, False),
            # the Eagle Mews: the perches, and what the eagle brings home
            (NB + "nb_eagle_perch", 28, 32, 5, False), (NB + "nb_eagle_perch", 44, 30, 5, False),
            (SN + "sn_rib_bones", 20, 34, 3, False), (SN + "sn_kodo_skull", 50, 40, 3, False),
            # the Shaman's Ring: the black ovoo and the fires round it
            (NB + "nb_ovoo", 156, 30, 6, False), (SN + "sn_cook_fire", 146, 40, 2, False),
            (SN + "sn_cook_fire", 166, 40, 2, False), (NB + "tb_black_standard", 172, 20, 5, False),
            # the Khan's Great Ger: the ger itself behind him, his standards either side
            (NB + "tb_ger_black", 95, 12, 10, False), (NB + "tb_black_standard", 80, 20, 6, False),
            (NB + "tb_black_standard", 110, 20, 6, False), (BLD + "di_brazier", 86, 30, 3, False),
            (BLD + "di_brazier", 104, 30, 3, False)],
    ),
    KILN: dict(
        size=(170, 140), start=(20, 6),
        rooms={
            "The Smoke Shaft":       ("rect", 8, 4, 34, 22, 2),
            "The Branding Pens":     ("rect", 14, 40, 74, 58, 2),
            "The Brood Cells":       ("lobes", [(116, 42, 13, 9), (136, 30, 8, 6), (138, 54, 8, 6), (154, 42, 8, 7)]),
            "The Remaking Kiln":     ("lobes", [(86, 86, 22, 13), (64, 84, 6, 5), (108, 80, 6, 5)]),
            "The Witch's Hollow":    ("lobes", [(32, 106, 14, 10), (16, 116, 7, 6)]),
            "The Bargain Hall":      ("lobes", [(132, 110, 24, 15), (158, 112, 7, 6), (110, 100, 6, 5)]),
        },
        # the kiln's lava, and the two pools in the Bargain Hall; the walkways go round them
        deep=[(86, 92, 8, 3), (120, 120, 5, 2), (146, 100, 4, 2)],
        passages=[([(20, 2), (20, 8)], 2), ([(22, 22), (22, 40)], 2),
                  ([(74, 48), (90, 44), (103, 42)], 2), ([(50, 58), (60, 70), (66, 80)], 2),
                  ([(120, 51), (112, 66), (104, 76)], 2), ([(66, 90), (52, 98), (44, 102)], 2),
                  ([(106, 94), (110, 100)], 2), ([(44, 112), (76, 118), (110, 114)], 2),
                  ([(156, 118), (166, 126)], 2)],
        cells=[(150, 6, 160, 16), (4, 70, 14, 80), (64, 124, 76, 134)],
        cell_links=[([(154, 35), (155, 16)], 1), ([(14, 75), (24, 58)], 1), ([(70, 112), (70, 125)], 1)],
        pillars=[],
        bosses=[(66, 50, "Pyrestoker Vaegrim"), (154, 42, "Ashmaw the Broodguard"), (86, 78, "The Remade"),
                (18, 114, "Altani, the Dragon's Voice"), (134, 106, "Ghazrath the Patient")],
        final="Ghazrath the Patient",
        doors=[STAIR_UP[KILN], FAST_EXIT[KILN]],
        dressing=[
            # the Smoke Shaft: the way down, and the ash that falls through it
            (DP + "rf_supply_crates", 30, 10, 3, False), (NB + "tb_black_standard", 12, 8, 5, False),
            # the Branding Pens: the irons, and the riders' kit piled where they left it
            (BLD + "di_forge_anvil", 20, 56, 3, False), (BLD + "di_brazier", 30, 56, 3, False),
            (BLD + "di_brazier", 60, 56, 3, False), (NB + "tb_cart_charred", 70, 42, 4, False),
            (DP + "bbc_weapon_rack", 40, 56, 3, False), (NB + "nb_corral", 30, 46, 5, False),
            (NB + "nb_corral", 48, 46, 5, False),
            # the Brood Cells: eggs in every cell
            (MU + "mu_qb_egg_nest", 136, 28, 4, False), (MU + "mu_qb_egg_nest", 138, 52, 4, False),
            (MU + "mu_qb_egg_nest", 156, 38, 4, False), (DP + "den_eggshell_pile", 112, 46, 3, False),
            # the Remaking Kiln: the riders' armour, emptied, round the fire
            (DP + "bbc_skull_pile", 72, 82, 2, False), (DP + "rf_summoning_circle", 86, 80, 3, False),
            (NB + "tb_black_standard", 70, 92, 5, False), (NB + "tb_black_standard", 102, 92, 5, False),
            # the Witch's Hollow: Altani's ger, the last of the felt down here
            (NB + "tb_ger_black_small", 30, 100, 5, False), (NB + "nb_felt_rack", 40, 110, 4, False),
            (BLD + "di_brazier", 22, 108, 3, False),
            # the Bargain Hall: what the dragon was paid in
            (CL + "dragon_bones", 150, 116, 6, False), (DP + "bbc_skull_pile", 116, 108, 2, False),
            (NB + "tb_black_standard", 124, 98, 6, False), (NB + "tb_black_standard", 144, 120, 6, False)],
    ),
}

BOSSES = {}


def _shape(b, spec, base=None):
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        b.rect(x0, y0, x1, y1, chamfer=(spec[5] if len(spec) > 5 else 0), base=base)
    elif spec[0] == "lobes":
        b.lobes(spec[1], base=base)
        hub = spec[1][0][:2]
        for lobe in spec[1][1:]:                # each side lobe opens off the main one
            b.corridor([hub, lobe[:2]], width=2)
    else:
        b.lobes([spec], base=base)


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
    for (path, x, y, h, solid) in spec["dressing"]:
        spot = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-3, 4) for dx in range(-3, 4)
                    if z.is_walkable(x + dx, y + dy)), default=None)
        if spot is None:
            raise AssertionError((z.name, "prop with no floor within reach", path, x, y))
        b.prop(f"{path}.png", spot[1], spot[2], h, solid=solid, fraction=0.3)


def build_floor(name):
    spec = FLOOR[name]
    W, H = spec["size"]
    zone = Tilemap(name, W, H, DESC[name])
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for r in spec["rooms"].values():
        _shape(b, r)
    for (x0, y0, x1, y1) in spec["cells"]:
        b.rect(x0, y0, x1, y1, chamfer=1)
    for pts, wdt in spec["passages"] + spec["cell_links"]:
        b.corridor(pts, width=wdt)
    for d in spec["deep"]:
        _shape(b, d, base="lava")
    for (x, y) in spec.get("pillars", []):
        for yy in range(y, y + 2):
            for xx in range(x, x + 2):
                zone.collision_layer[yy][xx] = "rock"
    for (dx, dy) in spec["doors"]:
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
        if not zone.is_walkable(x, y):
            raise AssertionError((name, "boss standing in rock or lava", n, x, y))
        fixed.append((x, y, n))
    BOSSES[name] = {n: (x, y) for (x, y, n) in fixed}
    final = next(f for f in fixed if f[2] == spec["final"])
    zone.boss_position = final[:2]
    zone.boss_positions = list(fixed)
    zone.chest_spots = [((x0 + x1) // 2, (y0 + y1) // 2) for (x0, y0, x1, y1) in spec["cells"]]
    seen = _reach(zone, spec["start"])
    missing = [t for t in fixed + [(x, y, "chest") for (x, y) in zone.chest_spots]
               + [(d[0], d[1], "door") for d in spec["doors"]] if (t[0], t[1]) not in seen]
    if missing:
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


build_ordu_baked, build_kiln_baked = _baked(ORDU), _baked(KILN)


def _trash(name):
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    R, BW, FB, ST, HD = ("Tenth Banner Rider", "Tenth Banner Bowman", "Tenth Banner Felt-Burner",
                         "Black-Branded Steed", "Ordu Ash Hound")
    if name == ORDU:
        # the gate
        pack(55, (88, 128, R), (102, 128, R), (95, 124, FB))
        pack(55, (90, 120, BW), (100, 120, HD), (95, 118, HD))
        # the Horse Lines
        pack(55, (64, 116, ST), (68, 120, ST), (60, 120, R))
        pack(55, (46, 112, ST), (40, 116, R), (50, 106, HD))
        pack(56, (32, 108, ST), (28, 104, FB))
        # the Felt Press
        pack(55, (126, 116, FB), (122, 120, R), (130, 120, BW))
        pack(55, (144, 112, FB), (150, 116, FB), (140, 106, HD))
        pack(56, (158, 106, R), (160, 110, FB))
        # the Archery Field
        pack(56, (50, 74, BW), (54, 70, BW), (46, 76, R))
        pack(56, (74, 74, BW), (78, 70, HD), (70, 70, R))
        pack(56, (100, 74, BW), (104, 70, BW), (96, 76, FB))
        pack(56, (124, 74, R), (126, 70, BW), (120, 70, HD))
        # the Eagle Mews
        pack(56, (40, 52, HD), (36, 48, R))
        pack(57, (40, 38, BW), (32, 40, FB), (44, 34, HD))
        # the Shaman's Ring
        pack(56, (150, 52, FB), (154, 48, R))
        pack(57, (150, 40, FB), (158, 40, FB), (154, 44, R))
        # the Khan's Great Ger
        pack(57, (80, 30, R), (84, 28, R), (78, 26, BW))
        pack(57, (108, 30, R), (106, 26, FB), (112, 28, BW))
        pack(57, (95, 34, R), (90, 32, HD), (100, 32, HD))
    else:
        RR, KS, FC, KW, CD = ("Half-Remade Rider", "Kiln Dragonspawn", "Brood Flamecaller", "Kiln Whelp", "Clutch Drake")
        pack(57, (14, 14, RR), (28, 14, RR), (20, 18, KW))
        pack(57, (22, 30, KW), (20, 34, KW), (24, 34, RR))
        # the Branding Pens
        pack(57, (28, 48, RR), (32, 50, KS))
        pack(57, (48, 48, KS), (50, 54, RR), (42, 56, KW))
        pack(57, (60, 48, FC), (58, 54, KS))
        # the Brood Cells
        pack(57, (96, 44, KW), (100, 42, KW), (94, 46, FC))
        pack(58, (112, 42, CD), (118, 46, KW), (120, 38, FC))
        pack(58, (136, 32, KW), (134, 28, KW), (138, 30, FC))
        pack(58, (138, 54, CD), (136, 56, KW))
        # the Remaking Kiln
        pack(58, (66, 84, RR), (70, 80, KS), (64, 88, RR))
        pack(58, (100, 82, KS), (104, 80, FC), (98, 86, RR))
        pack(58, (80, 96, RR), (92, 96, RR), (86, 98, KS))
        # the Witch's Hollow
        pack(58, (40, 104, FC), (36, 108, RR))
        pack(58, (28, 110, KS), (24, 104, FC))
        # the south road and the Bargain Hall
        pack(58, (70, 118, KS), (76, 116, RR))
        pack(58, (114, 102, CD), (112, 106, FC))
        pack(58, (126, 114, KS), (128, 110, CD), (122, 108, FC))
        pack(58, (142, 112, CD), (146, 116, KS), (140, 118, RR))
    return T


def _snap(zone, spots, rad=8):
    out = []
    for (x, y, m, lvl) in spots:
        if zone.is_walkable(x, y):
            out.append((x, y, m, lvl))
            continue
        best = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-rad, rad + 1) for dx in range(-rad, rad + 1)
                    if 0 <= x + dx < zone.width and 0 <= y + dy < zone.height and zone.is_walkable(x + dx, y + dy)),
                   default=None)
        if best is None:
            raise AssertionError(("trash with no floor within reach", zone.name, m, x, y))
        out.append((best[1], best[2], m, lvl))
    return out


def generate_floor(name):
    zone, _b = build_floor(name)
    from world.dungeon_packs import attach_packs
    avoid = list(FLOOR[name]["doors"]) + [tuple(b[:2]) for b in zone.boss_positions]
    attach_packs(zone, [_snap(zone, p) for p in _trash(name)], avoid=avoid)
    from tools.handbuilt_vot_caves import register_baked
    register_baked(zone, BAKED[name])
    for (x, y) in zone.chest_spots:
        if zone.get_tile(x, y, "interaction") is None:
            zone.set_tile(x, y, "chest", "interaction")
    return zone


if __name__ == "__main__":
    for n in FLOORS:
        z, _b = build_floor(n)
        walk = sum(z.is_walkable(x, y) for y in range(z.height) for x in range(z.width))
        print(n, z.width, "x", z.height, "| walkable", walk, "| bosses", len(z.boss_positions))
        for y in range(0, z.height, 2):
            print(''.join('B' if any(abs(x - bx) < 2 and abs(y - by) < 2 for bx, by, _n in z.boss_positions)
                          else ('~' if z.base_layer[y][x] == "lava" else ('.' if z.is_walkable(x, y) else ' '))
                          for x in range(0, z.width, 2)))
