"""Day, night and weather over the open world (30 Dec 2026). A friend of Kyle's: "Is there a day night cycle?" Kyle: "So can we get day/night and weather in game?"

THE CLOCK is the one the auction house and your town run on: an hour of it is two and a half minutes of play, so a day's an hour. It can jump (a hearth is eight hours, a quest one), so what's
shown glides after it (hour()) and the sun never snaps across the sky.

THE WEATHER is worked out from the clock and nothing else: every region has a spell every SPELL hours, and the same hour gives the same weather to everybody, so there's nothing to
save. It fades in and out over FADE hours.

WHERE. Only what's in REGIONS. Caves, dungeons and buildings have no sky, and a place that's always night, or that has a weather or a mood of its own to keep, is left alone. A map that already
has rain, snow or sand of its own (world/zone_effects.py) keeps it and gets no more.

ui/tilemap_renderer.py draws it (_draw_daylight and _draw_spell) and ui/screens/combat_screen.py puts it on a fight's painting. The standing rule holds for all of it: "supplement zones but NOT
dominate them".
"""
import hashlib

from world.town.night import darkness

#: what white becomes in the dead of night out here: lighter than your own town's, because there are no lit windows to go by
TINT = (92, 109, 172)
STEPS = 16
SPELL, FADE = 5.0, 0.7
#: hours a second that the shown clock can make up when the real one has jumped
GLIDE = 1.2

#: region: (climate, the maps in it). Towns are with the country round them, so it's still raining when you walk in
REGIONS = {
    "Durotar": ("dry", ["Valley of Trials", "Durotar", "Razor Hill", "Orgrimmar", "Zeppelin Tower", "Ratchet"]),
    "Echo Isles": ("island", ["Echo Isles", "The Crossing"]),
    "The Barrens": ("dry", ["Northern Barrens", "Central Barrens", "Southern Barrens", "Crossroads", "Camp Taurajo"]),
    "Tirisfal": ("gloom", ["Deathknell", "Eastern Tirisfal", "Western Tirisfal", "Brill", "Undercity Zeppelin Tower", "Scarlet Monastery Grounds", "The Bulwark", "The Pale Watch"]),
    "Silverpine": ("woods", ["Silverpine North", "Silverpine South", "Fenris Isle", "The Sepulcher"]),
    "Ashenvale": ("woods", ["Ashenvale West", "Ashenvale East", "Astranaar", "Zoram Strand", "Splintertree Post", "Bloodmoon Village"]),
    "Azshara": ("shore", ["West Azshara", "Central Azshara", "East Azshara", "Talrendis Landing", "Timbermaw Hold"]),
    "The Aspens": ("mild", ["The Aspen Wilderness", "The Wandering Wood"]),
    "Dawnhaven": ("shore", ["Amberleaf Glade", "Dawnrest", "Firstlight Spire"]),
    "Stonetalon": ("mild", ["Stonetalon West", "Sun Rock Retreat"]),
    "Hillsbrad": ("mild", ["Eastern Hillsbrad", "Western Hillsbrad", "Tarren Mill", "Southshore"]),
    "Arathi": ("mild", ["Arathi West", "Arathi Central", "Arathi East", "Hammerfall", "Saltspur Landing"]),
    "Hinterlands": ("woods", ["Hinterlands West", "Hinterlands East"]),
    "Wetlands": ("fen", ["Wetlands North", "Wetlands South", "Menethil Harbor"]),
    "Dustwallow": ("fen", ["The Drowned Road", "Where Theramore Was", "The Wyrmbog", "Brackenwall Village"]),
    "Darkshore": ("shore", ["Darkshore North", "Darkshore South", "Auberdine"]),
    "Desolace": ("desert", ["Desolace North", "Desolace Middle", "Desolace South", "Shadowprey Village"]),
    "Thousand Needles": ("dry", ["Southern Thousand Needles", "Freewind Post", "The Shimmering Flats"]),
    "Badlands": ("desert", ["Badlands North", "Badlands South", "Kargath"]),
    "Tanaris": ("desert", ["Northern Tanaris", "The Black Strand", "The Abyssal Sands", "Steamwheedle Port", "Fourth Peg"]),
    "Silithus": ("desert", ["The Salt Road", "The Drowned Dunes", "The Hivelands", "Cenarion Hold"]),
    "Stranglethorn": ("jungle", ["Northern Stranglethorn", "Central Stranglethorn", "Southern Stranglethorn", "Grom'gol", "Grom'gol Zeppelin Tower", "Booty Bay"]),
    "Feralas": ("jungle", ["The High Wilderness", "The Forgotten Coast", "The Twin Colossals", "Camp Mojache", "Feathermoon Stronghold"]),
    "Un'Goro": ("jungle", ["The Lakkari Basin", "The Terror Run", "Fire Plume Ridge", "Marshal's Refuge"]),
    "Plaguelands": ("still", ["Western Plaguelands South", "Western Plaguelands North", "Eastern Plaguelands West", "Eastern Plaguelands East", "Light's Hope Chapel", "Ariden's Watch"]),
    "Deadwind": ("still", ["Deadwind West", "Deadwind East"]),
    "Felwood": ("still", ["South Felwood", "North Felwood", "Emerald Sanctuary"]),
    "Winterspring": ("snow", ["Winterspring West", "Winterspring East", "Winterspring North", "Winterspring South", "Everlook"]),
    "The Burning Steppes": ("still", ["The East Steppes", "The West Steppes", "Flame Crest", "Stonetalon East"]),
    "Searing Gorge": ("still", ["The Gorge Rim", "The Scorch", "The Cauldron", "Thorium Point"]),
    # above the clouds there's a night, and the rain's underneath
    "Caelora": ("still", ["The Cloudbreak", "The Sunward Crown", "The Celestial Expanse", "Halcyon Rest", "The White Expanse", "Lumen Reach", "The Gilded Canopy", "Loftwood", "Lowstair", "The Lenswold", "Lenswatch",
                          "The Lower Boughs", "The Middle Boughs", "The Upper Boughs", "Mossroof", "Heartwatch", "Highrest", "Spearhold", "Rootwater Isle", "The Great Settlement",
                          "The Crownlands", "Ardenhall", "The Tilting Fields", "Bracewell", "The Veyrward March", "Wardenrise", "The Drydock Reach", "Ribhold", "Aurelion"]),
    "Thunvald's shore": ("still", ["Skarhavn"]),
    "Thunvald's farms": ("still", ["Vidmark", "Sunnavang", "Haugland", "Stenhald", "Kvernfoss", "Holmgang"]),
    "Thunvald's heights": ("still", ["Stenmel", "Isbrodd", "Glodmark", "Regndal"]),
}
#: climate: [(what, how likely)]; the rest of the hundred is clear sky, and that's always the most of it. Kyle, 30 Dec 2026: "Make major weather events mild at that unless it's near an ocean perhaps?
#: Never too much. And it should be reflected in the environment. Like no rain in everlook. Light/no rain in durotar. Storms possible in STV or feralas or Ungoro", "So logic is CRITICAL".
#: tools/qa_daylight.py holds it to that.
CLIMATES = {
    "dry": [("cloud", 8), ("dust", 5), ("drizzle", 3)],                                             # red country: it hardly ever gets wet
    "desert": [("dust", 10), ("sand", 5)],                                                          # and here it never does
    "mild": [("cloud", 13), ("drizzle", 12), ("rain", 7), ("fog", 6)],
    "woods": [("cloud", 8), ("drizzle", 13), ("rain", 7), ("fog", 14)],
    "shore": [("cloud", 11), ("drizzle", 10), ("rain", 9), ("fog", 10), ("storm", 3)],              # a storm comes in off an ocean
    "island": [("cloud", 9), ("drizzle", 6), ("rain", 8), ("storm", 4)],
    "jungle": [("drizzle", 10), ("rain", 16), ("storm", 6), ("fog", 6)],                            # or it builds over a jungle
    "fen": [("cloud", 6), ("fog", 20), ("drizzle", 15), ("rain", 7)],
    "gloom": [("cloud", 14), ("fog", 16), ("drizzle", 10), ("rain", 3)],
    "snow": [("snow", 24), ("blizzard", 4)],                                                        # it's never rain where it's this cold
    "still": [],
}
#: what it's made of, all of it from assets/effects: a shade (multiplied), then the layers that move (added), and what flashes now and then
KINDS = {
    "cloud": {"dim": 0.05, "shade": ("shade_storm_gloom", .30)},
    "drizzle": {"dim": 0.06, "shade": ("shade_storm_gloom", .34), "layers": [{"layer": "wx_drizzle", "strength": .42, "tile": 15, "speed": (-40, 420)}]},
    "rain": {"dim": 0.12, "shade": ("shade_storm_gloom", .40), "layers": [{"layer": "wx_rain_light", "strength": .52, "tile": 15, "speed": (-90, 620)}]},
    "storm": {"dim": 0.24, "shade": ("shade_storm_gloom", .54), "layers": [{"layer": "wx_downpour", "strength": .46, "tile": 15, "speed": (-200, 820)}], "flash": True},
    "fog": {"shade": ("shade_storm_gloom", .16), "layers": [{"layer": "atm_fog_bank", "strength": .30, "floor": .22, "tile": 20, "speed": (-7, 1)}, {"layer": "atm_ground_fog", "strength": .30, "floor": .28, "tile": 17, "speed": (6, 1)}]},
    "dust": {"shade": ("shade_dust_haze", .34)},
    "sand": {"shade": ("shade_dust_haze", .50), "layers": [{"layer": "wx_sandstorm", "strength": .34, "floor": .10, "tile": 18, "speed": (-300, 40)}]},
    "snow": {"shade": ("shade_storm_gloom", .22), "layers": [{"layer": "wx_snow_light", "strength": .60, "tile": 15, "speed": (-30, 90)}]},
    "blizzard": {"shade": ("shade_storm_gloom", .32), "layers": [{"layer": "wx_blizzard", "strength": .40, "tile": 17, "speed": (-340, 180)}]},
}
#: in plain words, for whoever looks up
WORDS = {None: "Clear", "cloud": "Overcast", "drizzle": "Drizzle", "rain": "Rain", "storm": "Thunderstorm", "fog": "Fog", "dust": "Dust haze", "sand": "Sandstorm", "snow": "Snow", "blizzard": "Blizzard"}

_WHERE = {z: name for name, (_c, zones) in REGIONS.items() for z in zones}
_SHOWN = {"at": None, "tick": None}
#: tools and tests set these: an hour (since the start) and a kind of weather to show, whatever the clock says
FORCE = {"clock": None, "kind": None}


def outdoors(zone_name):
    return zone_name in _WHERE


def _real():
    """The market clock with the part of an hour that's been played since it last moved."""
    try:
        from world.market.market import _LIVE, SECONDS_PER_HOUR, market_of
        party = _LIVE.get("party")
        if party is None:
            return 12.0
        m = market_of(party)
        return float(m.clock) + float(getattr(m, "pending", 0) or 0) + min(1.0, m.play_seconds / SECONDS_PER_HOUR)
    except Exception:                                               # noqa: BLE001 - no market, no night
        return 12.0


def clock():
    """Hours since the start, as shown: it hurries after the real clock when that has jumped, and never goes back."""
    if FORCE["clock"] is not None:
        return FORCE["clock"]
    import time
    real, tick = _real(), time.monotonic()
    at, was = _SHOWN["at"], _SHOWN["tick"]
    if at is None or real < at - .5 or real - at > 24 or tick - was > 20:           # a new game, another save, or a long while in a menu
        at = real
    else:
        at = max(at, min(real, at + GLIDE * (tick - was)))
    _SHOWN.update(at=at, tick=tick)
    return at


def hour():
    return clock() % 24.0


def dark(zone_name):
    """How dark it is there now, 0 to 1 in STEPS. 0 anywhere that hasn't got a sky."""
    return round(darkness(hour()) * STEPS) / STEPS if outdoors(zone_name) else 0.0


def multiply(d):
    return tuple(int(round(255 - (255 - c) * d)) for c in TINT)


def low_sun():
    """("light_dawn" or "light_dusk", strength 0 to 1) while the sun's low, or None."""
    h = hour()
    for layer, start, end in (("light_dawn", 4.6, 7.8), ("light_dusk", 16.8, 20.2)):
        if start < h < end:
            u = (h - start) / (end - start)
            return layer, round(min(1.0, 2.2 * min(u, 1 - u)) * 6) / 6
    return None


def _roll(region, block):
    climate = CLIMATES[REGIONS[region][0]]
    n = int(hashlib.md5(f"{region}|{block}".encode()).hexdigest()[:8], 16) % 1000 / 10.0
    for kind, share in climate:
        if n < share:
            return kind
        n -= share
    return None


def weather(zone_name, at=None):
    """(kind or None, how much of it there is, 0 to 1 in sixths)."""
    region = _WHERE.get(zone_name)
    if region is None:
        return None, 0.0
    if FORCE["kind"] is not None:
        return FORCE["kind"] or None, 1.0
    at = clock() if at is None else at
    shift = int(hashlib.md5(region.encode()).hexdigest()[:4], 16) % 100 / 100.0 * SPELL                 # they don't all change on the same stroke
    block, into = divmod(at + shift, SPELL)
    kind = _roll(region, int(block))
    if kind is None:
        return None, 0.0
    k = 1.0
    if _roll(region, int(block) - 1) != kind:
        k = min(k, into / FADE)
    if _roll(region, int(block) + 1) != kind:
        k = min(k, (SPELL - into) / FADE)
    return kind, round(max(0.0, min(1.0, k)) * 6) / 6


def said(zone_name):
    """("21:40", "Rain"), or None where there's no sky."""
    if not outdoors(zone_name):
        return None
    h = hour()
    kind, k = weather(zone_name)
    return f"{int(h):02d}:{int(h % 1 * 60) // 10 * 10:02d}", WORDS[kind if k > .3 else None]
