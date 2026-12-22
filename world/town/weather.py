"""Seasonal weather drifting over your town, and over a few snowy or moonlit zones of the wider world (ZONES) (Kyle's sheets WS1 and WS2, 12 Dec 2026; tools/slice_town_weather.py).

Two kinds of thing drift across the town while you're in it:

- THE SEASON'S OWN (SEASONS): blossom and petals in spring, seeds and motes in summer, leaves in autumn and snow in
  winter. They're spread across whatever part of the town you can see, and they're kept sparse so they never hide it.
  Winter snows a little more.
- WHAT A MEADOW SHEDS (SHEDS): a meadow painted on the ground gives off its own pieces nearby, whatever the season.
  Bloodroses drop red petals, arcane wisps send up blue spirit wisps, starlilies twinkle, and a dandelion meadow lets
  its seeds go. The fantasy meadows (world/town/roads.py FANTASY) all shed something, and so do a few ordinary ones.

Each piece moves by its kind (KINDS): it falls and sways, floats, rises, flutters (the butterflies, kept rare), or
twinkles in place, and the big soft overlays (a gust of wind, a drift of mist) slide slowly across. Everything fades in
and out over its life, so nothing pops. Some only come by day or after dark (WHEN).

Drawn insects stay rare (Kyle, 12 Dec 2026: "dont flood the town with visual insects"), so the butterflies are in, kept
rare and summer days only. Writing can mention insects as much as it likes.
"""
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = "assets/effects/town_weather/"

#: how a kind moves: (size in tiles (lo, hi), life in seconds (lo, hi), glows (kept bright at night))
KINDS = {
    "fall": ((0.7, 1.05), (5.0, 9.0), False),
    "float": ((0.55, 0.9), (5.0, 10.0), False),
    "glow": ((0.4, 0.8), (4.0, 8.0), True),
    "rise": ((1.2, 1.8), (3.0, 5.0), True),
    "flutter": ((0.75, 0.95), (6.0, 10.0), False),
    "twinkle": ((0.5, 0.95), (1.4, 3.0), True),
    "wisp": ((5.0, 8.0), (8.0, 13.0), False),
}

#: per season: [(sprite set, kind, weight, when)]. "when" is "day", "night" or None for any hour.
SEASONS = {
    "spring": [("cherry_petals", "fall", 4, None), ("blossom_petals", "fall", 3, None), ("pink_petals", "fall", 3, None),
               ("spring_flowers", "fall", 1, None), ("meadow_flowers", "fall", 1, None),
               ("green_leaves", "fall", 2, None), ("spring_leaves", "fall", 2, None),
               ("sakura_petals", "fall", 3, None), ("sakura_blossoms", "fall", 2, None), ("sakura_mixed", "fall", 2, None),
               ("pollen_haze", "wisp", 0.15, "day"), ("spring_gust", "wisp", 0.15, None),
               ("petal_swirl", "wisp", 0.15, None)],
    "summer": [("dandelion_seeds", "float", 3, "day"), ("glint_seeds", "float", 2, "day"),
               ("grass_blades", "fall", 0.6, None), ("tall_grass", "fall", 0.4, None),
               ("butterflies", "flutter", 0.5, "day"),
               ("white_seeds", "float", 2, "day"),
               ("motes", "glow", 4, "night"), ("warm_motes", "glow", 3, "night"), ("ember_motes", "glow", 2, "night"),
               ("twinkles", "twinkle", 1, "night"),
               ("pollen_haze", "wisp", 0.15, "day"), ("gold_pollen", "wisp", 0.15, "day")],
    "autumn": [("maple_leaves", "fall", 4, None), ("autumn_leaves", "fall", 4, None), ("red_leaves", "fall", 3, None),
               ("twigs", "fall", 0.4, None), ("wind_swirl", "wisp", 0.2, None)],
    "winter": [("snowflakes", "fall", 4, None), ("soft_snow", "fall", 5, None), ("star_snow", "fall", 3, None),
               ("crystal_snowflakes", "fall", 3, None), ("snow_glints", "fall", 2, None),
               ("ice_shards", "fall", 0.4, None), ("ice_crystals", "fall", 0.4, None),
               ("frost_mist", "wisp", 0.2, None), ("mist_clouds", "wisp", 0.15, None),
               ("snow_swirl", "wisp", 0.15, None), ("snow_mist", "wisp", 0.15, None)],
}

#: THE WIDER WORLD (Kyle, 12 Dec 2026: "we can use these elsewhere in the world. Like snow in winterspring"): a zone
#: listed here has its own weather all year round, by its own table. Caves and dungeons get none.
ZONE_TABLES = {
    "deep_snow": [("snowflakes", "fall", 4, None), ("soft_snow", "fall", 6, None), ("star_snow", "fall", 3, None),
                  ("crystal_snowflakes", "fall", 3, None), ("snow_glints", "fall", 2, None),
                  ("ice_crystals", "fall", 0.4, None), ("frost_sparkles", "twinkle", 0.6, None),
                  ("snow_swirl", "wisp", 0.2, None), ("snow_mist", "wisp", 0.2, None),
                  ("snow_mist_2", "wisp", 0.2, None), ("frost_mist", "wisp", 0.15, None)],
    "woodland": [("green_leaves", "fall", 3, None), ("spring_leaves", "fall", 3, None), ("dew_glints", "twinkle", 1, None),
                 ("pollen_haze", "wisp", 0.1, None)],
    "falling_leaves": [("autumn_leaves", "fall", 4, None), ("maple_leaves", "fall", 3, None), ("red_leaves", "fall", 2, None),
                       ("twigs", "fall", 0.3, None), ("wind_swirl", "wisp", 0.15, None)],
    "plains": [("dandelion_seeds", "float", 3, None), ("white_seeds", "float", 2, None), ("glint_seeds", "float", 1, None),
               ("grass_blades", "fall", 0.8, None), ("tall_grass", "fall", 0.4, None), ("pollen_haze", "wisp", 0.1, None)],
    "gloom": [("autumn_leaves", "fall", 0.6, None), ("mist_clouds", "wisp", 0.3, None), ("frost_mist", "wisp", 0.2, None)],
    "sky": [("twinkles", "twinkle", 1, None), ("star_twinkles", "twinkle", 1, None), ("cherry_petals", "fall", 0.5, None),
            ("mist_clouds", "wisp", 0.3, None), ("sparkle_streak", "wisp", 0.2, None)],
    "moonlit": [("twinkles", "twinkle", 2, None), ("star_twinkles", "twinkle", 2, None), ("motes", "glow", 2, None),
                ("dew_glints", "twinkle", 1, None), ("violet_petals", "fall", 0.6, None),
                ("sparkle_streak", "wisp", 0.12, None)],
}
ZONES = {
    "Winterspring East": ("deep_snow", 0.045), "Winterspring West": ("deep_snow", 0.045),
    "Winterspring North": ("deep_snow", 0.05), "Winterspring South": ("deep_snow", 0.05),
    "Everlook": ("deep_snow", 0.03),
    "Moonglade": ("moonlit", 0.008),
}
#: the rest of the world, by what the land is (12 Dec 2026, a pass over every visible overworld zone). Lighter than a
#: town's season: the zone's own art carries it, and this only moves the air a little. Left out on purpose: the deserts
#: (they want dust or sand art), the cities, Felwood and Jaedenar, everything underwater, and every cave and dungeon.
_BY_LAND = {
    ("woodland", 0.006): ["Ashenvale West", "Ashenvale East", "Astranaar", "Emerald Sanctuary", "Duskfall Woods", "Dawnrest",
                          "Firstlight Spire", "The High Wilderness", "Stonetalon West", "West Azshara", "Central Azshara",
                          "Talrendis Landing", "Feathermoon Stronghold", "Camp Mojache", "The Forgotten Coast",
                          "The Twin Colossals", "The Lakkari Basin", "The Terror Run", "Splintertree Post", "Zoram Strand", "Wetlands North", "Wetlands South",
                          "Menethil Harbor", "Western Hillsbrad", "Eastern Hillsbrad", "Southshore", "Tarren Mill",
                          "Arathi West", "Arathi Central", "Arathi East", "Northern Stranglethorn", "Central Stranglethorn",
                          "Southern Stranglethorn", "Grom'gol", "Echo Isles", "Rootwater Isle", "The Lower Boughs",
                          "The Middle Boughs", "The Upper Boughs", "Mossroof", "Heartwatch", "Highrest", "Spearhold",
                          "Lenswatch"],
    ("falling_leaves", 0.008): ["The Aspen Wilderness", "Amberleaf Glade"],
    ("plains", 0.006): ["Central Barrens", "Northern Barrens", "Southern Barrens", "Crossroads", "Camp Taurajo", "Narache",
                        "The Bloodhoof Approach", "The Fallen Bluff Approach", "Western Mulgore", "The Quillboar Ground",
                        "The East Steppes", "The West Steppes"],
    ("gloom", 0.003): ["Western Plaguelands North", "Western Plaguelands South", "Eastern Plaguelands West",
                       "Eastern Plaguelands East", "Eastern Tirisfal", "Western Tirisfal", "Brill", "Deathknell",
                       "Silverpine North", "Silverpine South", "Deadwind West", "Deadwind East", "Fenris Isle",
                       "The Bulwark", "The Pale Watch", "Light's Hope Chapel", "Ariden's Watch"],
    ("sky", 0.004): ["The Cloudbreak", "The Sunward Crown", "The Celestial Expanse", "Halcyon Rest", "The White Expanse",
                     "Lumen Reach", "The Shattered Reaches", "Anchorhold", "The Gilded Canopy", "Lowstair", "The Lenswold",
                     "The Coffer Ring"],
}
for _prof, _zones in _BY_LAND.items():
    for _z in _zones:
        ZONES.setdefault(_z, _prof)
#: pieces per visible tile, by season (a 30 by 20 view: about 7 in spring, 6 in summer, 8 in autumn, 22 in winter)
DENSITY = {"spring": 0.012, "summer": 0.010, "autumn": 0.013, "winter": 0.036}
#: the big overlays are few whatever the season
MAX_WISPS = 2

#: what a painted meadow gives off near it: (sprite set, kind, when)
SHEDS = {
    "f_bloodrose": ("red_petals", "fall", None), "f_arcane_wisp": ("spirit_wisps", "rise", None),
    "f_starlily": ("twinkles", "twinkle", None), "f_starlight_lily": ("twinkles", "twinkle", None),
    "f_sky_lotus": ("twinkles", "twinkle", None), "f_storm_iris": ("twinkles", "twinkle", None),
    "f_glowcap": ("motes", "glow", None), "f_sunfire_lily": ("warm_motes", "glow", None),
    "f_emberbud": ("warm_motes", "glow", None), "f_flame_lily": ("warm_motes", "glow", None),
    "f_twilight_lily": ("violet_petals", "fall", None), "f_pearl_lily": ("violet_petals", "fall", None),
    "f_moonbell": ("violet_petals", "fall", None), "f_duskheart": ("violet_petals", "fall", None),
    "f_fey_plume": ("pink_petals", "fall", None), "f_silverfrost_lily": ("star_snow", "fall", None),
    "c_blossom_petals": ("cherry_petals", "fall", None), "c_dandelions": ("dandelion_seeds", "float", "day"),
    "c_poppies": ("red_petals", "fall", None), "c_wild_roses": ("red_petals", "fall", None),
    "c_leaves": ("autumn_leaves", "fall", None),
}
#: pieces a shedding meadow keeps up, per tile of it in view, and the most from all meadows at once
SHED_PER_TILE = 0.12
MAX_SHED = 24

_FILES = {}


def files(name):
    """The piece files for a sprite set (a whole overlay is one file)."""
    got = _FILES.get(name)
    if got is None:
        d = ROOT / ART
        one = d / f"{name}.png"
        got = [ART + one.name] if one.exists() else sorted(
            ART + f.name for f in d.glob(f"{name}_*.png") if f.stem.rsplit("_", 1)[0] == name)
        _FILES[name] = got
    return got


#: how strong a piece is at its fullest (Kyle, 12 Dec 2026: "roughly 5-15% visual intensity in most areas, with
#: occasional stronger particles for variety. The goal is to change the atmosphere, not disguise the biome."). Most are
#: soft; about one in eight is a stronger one; the big overlays stay faint.
SOFT = (0.4, 0.6)
STRONG = (0.85, 1.0)
STRONG_SHARE = 0.12
WISP_STRENGTH = (0.14, 0.22)


class Piece:
    __slots__ = ("file", "kind", "x", "y", "vx", "vy", "size", "age", "life", "angle", "spin", "phase", "shed",
                 "strength")

    def __init__(self, file, kind, x, y, rng, shed=False):
        (slo, shi), (llo, lhi), _glow = KINDS[kind]
        self.file, self.kind, self.x, self.y, self.shed = file, kind, x, y, shed
        self.size = rng.uniform(slo, shi)
        self.life = rng.uniform(llo, lhi)
        self.age = 0.0
        self.phase = rng.uniform(0, math.tau)
        if kind == "wisp":
            self.strength = rng.uniform(*WISP_STRENGTH)
        else:
            self.strength = rng.uniform(*(STRONG if rng.random() < STRONG_SHARE else SOFT))
        self.angle = rng.uniform(0, 360) if kind in ("fall",) else 0.0
        self.spin = rng.uniform(-50, 50) if kind == "fall" else 0.0
        if kind == "fall":
            self.vx, self.vy = rng.uniform(0.15, 0.45), rng.uniform(0.45, 0.95)
        elif kind == "float":
            self.vx, self.vy = rng.uniform(0.1, 0.4), rng.uniform(-0.15, 0.1)
        elif kind == "glow":
            self.vx, self.vy = rng.uniform(-0.15, 0.15), rng.uniform(-0.2, 0.05)
        elif kind == "rise":
            self.vx, self.vy = rng.uniform(-0.1, 0.1), rng.uniform(-0.6, -0.3)
        elif kind == "flutter":
            self.vx, self.vy = rng.uniform(-0.8, 0.8), rng.uniform(-0.5, 0.5)
        elif kind == "wisp":
            self.vx, self.vy = rng.uniform(0.25, 0.5), rng.uniform(-0.05, 0.08)
        else:
            self.vx = self.vy = 0.0

    def step(self, dt, rng):
        self.age += dt
        if self.kind == "fall":
            sway = math.sin(self.age * 1.6 + self.phase) * 0.35
            self.x += (self.vx + sway) * dt
            self.y += self.vy * dt
            self.angle += self.spin * dt
        elif self.kind == "flutter":
            # a butterfly wanders: it keeps turning a little, never in a straight line for long
            turn = rng.uniform(-2.5, 2.5) * dt
            c, s = math.cos(turn), math.sin(turn)
            self.vx, self.vy = self.vx * c - self.vy * s, self.vx * s + self.vy * c
            self.x += self.vx * dt
            self.y += self.vy * dt
        else:
            wob = math.sin(self.age * 0.9 + self.phase) * (0.12 if self.kind in ("float", "glow") else 0.0)
            self.x += (self.vx + wob) * dt
            self.y += self.vy * dt
        return self.age < self.life

    def alpha(self):
        """0 to 1: faded in and out over its life; twinkles and glows pulse too."""
        t = self.age / self.life
        edge = 0.25 if self.kind == "wisp" else 0.15
        a = min(1.0, t / edge, (1.0 - t) / edge)
        if self.kind == "twinkle":
            a *= 0.5 + 0.5 * math.sin(self.age * 5.0 + self.phase) ** 2
        elif self.kind == "glow":
            a *= 0.65 + 0.35 * math.sin(self.age * 2.2 + self.phase)
        return max(0.0, a * self.strength)

    def flap(self):
        """A butterfly's wings: its width narrows and opens as it flies."""
        return 0.35 + 0.65 * abs(math.sin(self.age * 9.0 + self.phase)) if self.kind == "flutter" else 1.0

    def glows(self):
        return KINDS[self.kind][2]


class Weather:
    def __init__(self, rng=None):
        self.pieces = []
        self.rng = rng or random.Random()
        self.season = None

    def _pick(self, table, dark):
        rows = [r for r in table if _when_ok(r[3], dark)]
        if not rows:
            return None
        return self.rng.choices(rows, weights=[r[2] for r in rows])[0]

    def step(self, dt, view, season, dark, sheds=(), density=None):
        """Move everything on, and top the view up to its density. season is a season's name or a zone table's
        (ZONE_TABLES); view is (x0, y0, x1, y1) in map tiles; sheds is [(surface, map x, map y)] for the meadow tiles
        in view."""
        dt = max(0.0, min(dt, 0.25))         # a long frame (a menu was open) doesn't throw everything across the map
        if season != self.season:
            self.season = season
            self.pieces = [p for p in self.pieces if p.shed]
        x0, y0, x1, y1 = view
        pad = 3.0
        keep = []
        for p in self.pieces:
            if p.step(dt, self.rng) and x0 - pad * 3 <= p.x <= x1 + pad and y0 - pad * 3 <= p.y <= y1 + pad:
                keep.append(p)
        self.pieces = keep
        area = max(1.0, (x1 - x0) * (y1 - y0))
        table = SEASONS.get(season) or ZONE_TABLES.get(season) or []
        ambient = [p for p in self.pieces if not p.shed]
        want = int(area * (density if density is not None else DENSITY.get(season, 0.0)))
        tries = 0
        while len(ambient) < want and tries < 6:
            tries += 1
            row = self._pick(table, dark)
            if row is None:
                break
            name, kind = row[0], row[1]
            if kind == "wisp" and sum(1 for p in ambient if p.kind == "wisp") >= MAX_WISPS:
                continue
            got = files(name)
            if not got:
                continue
            # spread over the view, a little up and to the left, since most things drift down and to the right
            x = self.rng.uniform(x0 - 2, x1)
            y = self.rng.uniform(y0 - 2, y1)
            p = Piece(self.rng.choice(got), kind, x, y, self.rng)
            ambient.append(p)
            self.pieces.append(p)
        self._shed(sheds, dark)

    def _shed(self, sheds, dark):
        live = [p for p in self.pieces if p.shed]
        if not sheds:
            return
        want = min(MAX_SHED, int(len(sheds) * SHED_PER_TILE + 0.999))
        tries = 0
        while len(live) < want and tries < 4:
            tries += 1
            surface, mx, my = self.rng.choice(sheds)
            name, kind, when = SHEDS[surface]
            got = files(name)
            if not got or not _when_ok(when, dark):
                continue
            p = Piece(self.rng.choice(got), kind, mx + self.rng.random(), my + self.rng.random(), self.rng, shed=True)
            if kind == "fall":
                p.life *= 0.6           # a meadow's petals settle back near it
            live.append(p)
            self.pieces.append(p)


def _when_ok(when, dark):
    if when == "day":
        return dark < 0.35
    if when == "night":
        return dark > 0.4
    return True


def for_zone(zone_name, is_town=False):
    """(weather key, density) for a zone, or None if it has no weather. Your town's follows its season."""
    if is_town:
        from world.town import seasons
        from world.town.works import now
        key = seasons.season(now())
        return key, DENSITY[key]
    return ZONES.get(zone_name)


def sheds_in_view(state, view):
    """[(surface, map x, map y)] for the shedding meadow tiles inside the view."""
    from world.town.roads import unkey
    from world.town.town_map import to_map
    x0, y0, x1, y1 = view
    out = []
    for k, v in state.roads.items():
        if v not in SHEDS:
            continue
        mx, my = to_map(*unkey(k))
        if x0 - 1 <= mx <= x1 and y0 - 1 <= my <= y1:
            out.append((v, mx, my))
    return out


_LIVE = None


def get_weather():
    global _LIVE
    if _LIVE is None:
        _LIVE = Weather()
    return _LIVE
