"""Environment effects across Azeroth (docs/archive/environment_effects_art_prompts.md, EFX1 to EFX10).

Kyle, 21 Nov 2026: "I gave you a shit load of visual effect art. You used it in the SC starting zone and also the sky
zones. Can you start to incorporate it through azeroth too." And: "let's test it with ONE zone!" Eastern Tirisfal went
first; once Kyle had seen it, the Underdark, Ashenvale and Azshara followed, then every other overworld map and town
in Azeroth through one preset per kind of country, then every cave, dungeon and hidden place, each assessed on its
own (21 Nov 2026). The standing rule for all of it: "supplement zones but NOT dominate them. They should complement the zone."

A map's effects are five optional layers, drawn by ui/tilemap_renderer.py over the world in this order:

  shade      {"layer": "shade_haunted", "strength": 0.3}, or a list     multiplied: a vignette, or with "tile" a
                                                                       drifting pattern (leaf shadow, cloud shadow)
  weather    [{"layer": "atm_ground_fog", "strength": 0.3, ...}, ...]   scrolling layers, added, each at its own speed
  particles  {"sprites": ["p_spore_plague"], "count": 6, ...}          small things drifting across the screen
  glows      {"strength": 0.8}                                         a pool of light round every lantern, brazier,
                                                                       campfire and cauldron on the map
  life       {"flyers": ["life_crow", "shadow_wyvern"], ...}           now and then a bird, or a shadow far above
  light      {"layer": "light_moonlight", "strength": 0.2}             added over everything, breathing slowly

Maps that set their own (Dawnhaven's three, the sky maps) are left alone.
"""

ZONES = {
    # Tirisfal: the Forsaken's grey country, cold and damp. A haunted vignette and a cool wet cast over everything,
    # low fog lying on the ground and drifting very slowly, thin moonlight through it, and the plague cauldrons
    # throwing their green into the murk. Kyle, 21 Nov 2026: "Let's stick with effects before we play with movement.
    # Fog, sun, dampness etc. Lights", so no particles or passing birds yet.
    "Eastern Tirisfal": {
        "shade": {"layer": "shade_haunted", "strength": 0.28},
        "weather": [
            {"layer": "atm_ground_fog", "strength": 0.32, "floor": 0.3, "tile": 18, "speed": (-4, 1), "parallax": 1.0},
        ],
        "glows": {"strength": 0.75},
        "light": {"layer": "light_moonlight", "strength": 0.16, "breathe": 0.1},
    },
}

# The Crystalline Underdark, its town and its two caves. Kyle, 21 Nov 2026: "I envision it as a gorgeous glowing
# mushroom and crystal biome." The cavern is dimmed a little and cooled toward blue so the light has somewhere to show,
# a faint arcane haze lies in it, and every mushroom, crystal, glow pool and spore vent lights the stone round it in its
# own colour. The big caps glow wide and soft; the small ones are little pools.
UNDERDARK_GLOWS = [
    (("crystal_cyan", "lattice", "glow_pool"), (70, 220, 255), 2.6, 0.5),
    (("crystal", "geode"), (190, 110, 255), 2.8, 0.45),
    (("shroom_tall_violet",), (200, 90, 255), 2.2, 0.3),
    (("shroom_cluster_blue", "shroom_small"), (80, 160, 255), 2.4, 0.55),
    (("shroom_canopy",), (60, 230, 200), 3.0, 0.4),
    (("fungal_node", "fungal_shelf", "shelf_fungus"), (90, 230, 170), 1.4, 0.5),
    (("spore_vent",), (140, 255, 120), 2.2, 0.5),
    (("arcane_brazier", "arcane_well"), (150, 140, 255), 3.0, 0.4),
]
UNDERDARK = {
    "shade": [{"layer": "shade_cave_vignette", "strength": 0.28},
              {"layer": "shade_night", "strength": 0.1}],
    "weather": [{"layer": "atm_void_wisps", "strength": 0.22, "floor": 0.25, "tile": 18, "speed": (-3, 1)}],
    "glows": {"strength": 0.85, "kinds": UNDERDARK_GLOWS},
    "light": {"layer": "light_crystal_cave", "strength": 0.2, "breathe": 0.1},
}
ZONES["The Crystalline Underdark"] = UNDERDARK
ZONES["The Understory"] = UNDERDARK              # Un'Goro's cavern, lit the same way (21 Dec 2026)
ZONES["Kael's Bastion"] = dict(UNDERDARK, shade=[{"layer": "shade_night", "strength": 0.14}])
ZONES["The Hollow Geode"] = dict(UNDERDARK, shade=[{"layer": "shade_cave_vignette", "strength": 0.38},
                                                   {"layer": "shade_night", "strength": 0.14}])
ZONES["The Deep Bloom"] = ZONES["The Hollow Geode"]

# Ashenvale: the night elves' twilight forest. Cool moonlight coming down through the canopy, leaf shadow on the floor,
# a few fireflies in the dusk, and the moon lanterns, furbolg bonfires and camp fires lighting their clearings.
ASHENVALE = {
    "shade": {"layer": "shade_canopy_dapple", "strength": 0.24, "tile": 11, "drift": (1.2, 0.3)},
    "weather": [{"layer": "atm_fireflies", "strength": 0.4, "floor": 0.15, "tile": 16, "speed": (-2, -1)}],
    "glows": {"strength": 0.75},
    "light": {"layer": "light_moonlight", "strength": 0.2, "breathe": 0.1},
}
# Azshara: forever autumn on the old high-elf coast. Warm low sun slanting through red leaves, leaf shadow, a few gold
# motes hanging in the light, and the braziers and lanterns of the ruins and camps.
AZSHARA = {
    "shade": {"layer": "shade_canopy_dapple", "strength": 0.2, "tile": 11, "drift": (1.2, 0.3)},
    "weather": [{"layer": "atm_golden_motes", "strength": 0.3, "floor": 0.15, "tile": 16, "speed": (-2, -1)}],
    "glows": {"strength": 0.7},
    "light": {"layer": "light_autumn_rays", "strength": 0.3, "breathe": 0.12},
}
#: towns keep the light and the glows, with less shadow and no motes, so the people and the buildings stay clear
def _town(fx):
    """Towns keep the light and the glows, with half the shadow and no weather or sky events, so the people and the
    buildings stay clear."""
    sh = fx.get("shade")
    half = lambda d: dict(d, strength=d["strength"] * 0.5)  # noqa: E731
    out = {k: v for k, v in fx.items() if k not in ("weather", "events")}
    if sh:
        out["shade"] = [half(d) for d in sh] if isinstance(sh, list) else half(sh)
    return out


for _n in ("Ashenvale West", "Ashenvale East"):
    ZONES[_n] = ASHENVALE
for _n in ("Astranaar", "Zoram Strand", "Splintertree Post"):
    ZONES[_n] = _town(ASHENVALE)
for _n in ("West Azshara", "Central Azshara", "East Azshara"):
    ZONES[_n] = AZSHARA
for _n in ("Talrendis Landing", "Timbermaw Hold"):
    ZONES[_n] = _town(AZSHARA)

# ---------------------------------------------------------------------------------------------------------- the rest
# Kyle, 21 Nov 2026: "Stars? Light? Wind? Heatwave?", and the standing rule: "supplement zones but NOT dominate them".
# One preset per kind of country, each a light touch. The heat shimmer is a light overlay used as a scrolling layer.
_shimmer = lambda k: {"layer": "sky_heat_shimmer", "folder": "light", "strength": k, "floor": 0.1,  # noqa: E731
                      "tile": 14, "speed": (0, -5)}
DESERT = {          # Durotar, the Needles' canyons: hard noon light and heat coming off the ground
    "weather": [_shimmer(0.16)],
    "glows": {"strength": 0.7},
    "light": {"layer": "light_desert_glare", "strength": 0.2, "breathe": 0.1},
}
SAVANNA = {         # the Barrens: big sky, cloud shadow sliding over the grass, a little heat
    "shade": {"layer": "shade_cloud_shadows", "strength": 0.18, "tile": 16, "drift": (3.0, 1.0)},
    "weather": [_shimmer(0.1)],
    "glows": {"strength": 0.7},
    "light": {"layer": "light_desert_glare", "strength": 0.14, "breathe": 0.1},
}
DESOLACE_NORTH = {  # the Burning Road: grey dust hanging in the air, heat off the waste, and the Burning Blade's fel
    #                    fires glowing on the ridge and in the camps (claude/desolace_brief.md)
    "shade": {"layer": "shade_dust_haze", "strength": 0.12},
    "weather": [_shimmer(0.12)],
    "glows": {"strength": 0.9},
    "light": {"layer": "light_desert_glare", "strength": 0.1, "breathe": 0.1},
}
ZONES["Desolace North"] = DESOLACE_NORTH
DESOLACE_MIDDLE = {  # the Long Walk: the same grey dust and heat, the glare off the Saltglass, and now and then the
    #                   ghost herd crossing on the old trail (claude/desolace_brief.md). The overworld has no night, so
    #                   the herd is a passing layer like a bird, never spammed: one line of them every minute or two
    "shade": {"layer": "shade_dust_haze", "strength": 0.11},
    "weather": [_shimmer(0.14)],
    "glows": {"strength": 0.8},
    "life": {"flyers": ["life_ghost_herd"], "every": (60, 120), "size": 6.0, "speed": 34.0},
    "light": {"layer": "light_desert_glare", "strength": 0.14, "breathe": 0.1},
}
ZONES["Desolace Middle"] = DESOLACE_MIDDLE
DESOLACE_SOUTH = {  # the Sunken Coven: the lowest, hottest ground, so the heaviest shimmer of the three, a fel cast in the
    #                  shade, the Coven's fires glowing up out of the pit, and the glare off the Mirror Flats
    "shade": {"layer": "shade_dust_haze", "strength": 0.12},
    "weather": [_shimmer(0.18)],
    "glows": {"strength": 1.0},
    "light": {"layer": "light_desert_glare", "strength": 0.16, "breathe": 0.1},
}
ZONES["Desolace South"] = DESOLACE_SOUTH
DUNES = {           # Tanaris and the salt flats: a dusty haze, strong glare and heavy shimmer
    "shade": {"layer": "shade_dust_haze", "strength": 0.14},
    "weather": [_shimmer(0.22)],
    "glows": {"strength": 0.7},
    "light": {"layer": "light_desert_glare", "strength": 0.26, "breathe": 0.1},
}
ASPEN = {           # the Aspen Wilderness: gold aspens in low sun
    "shade": {"layer": "shade_canopy_dapple", "strength": 0.18, "tile": 11, "drift": (1.2, 0.3)},
    "weather": [{"layer": "atm_golden_motes", "strength": 0.24, "floor": 0.15, "tile": 16, "speed": (-2, -1)}],
    "glows": {"strength": 0.7},
    "light": {"layer": "light_autumn_rays", "strength": 0.24, "breathe": 0.12},
}
TIRISFAL = ZONES["Eastern Tirisfal"]
PINEWOOD = {        # Silverpine and Fenris: dark pines, low fog, cold light
    "shade": {"layer": "shade_canopy_dapple", "strength": 0.2, "tile": 11, "drift": (1.0, 0.3)},
    "weather": [{"layer": "atm_ground_fog", "strength": 0.28, "floor": 0.3, "tile": 18, "speed": (-4, 1)}],
    "glows": {"strength": 0.75},
    "light": {"layer": "light_moonlight", "strength": 0.14, "breathe": 0.1},
}
HILLS = {           # Hillsbrad and Arathi: open country, cloud shadow, soft morning light
    "shade": {"layer": "shade_cloud_shadows", "strength": 0.2, "tile": 16, "drift": (3.0, 1.0)},
    "glows": {"strength": 0.7},
    "light": {"layer": "light_dawn", "strength": 0.14, "breathe": 0.1},
}
PLAGUE = {          # the Plaguelands: a sick yellow-green haze in the low places and a miasma in the light
    "shade": {"layer": "shade_haunted", "strength": 0.28},
    "weather": [{"layer": "atm_plague_fog", "strength": 0.2, "floor": 0.3, "tile": 18, "speed": (-3, 1)}],
    "glows": {"strength": 0.75},
    "light": {"layer": "light_plague_miasma", "strength": 0.16, "breathe": 0.12},
}
# Deadwind Pass is a fallout zone, not a haunted wood (Kyle, 21 Nov 2026: "Why is deadwind pass haunted? It's more
# complex. Look at the liquidators"). docs/deadwind_brief.md: the Seep's sick green-yellow glow gets into soil, water
# and flesh; time is broken round the tear; the colours are dead grey-brown, sickly green-yellow, bruise purple and
# rust, and the only warm light is the Watch's pyre. So: a bruised vignette, a low yellow-green haze, fallout dust
# hanging in the air, the Seep glowing up from below, and everything that's contaminated lighting its ground green.
# Round the rupture in the east the tear itself pulses now and then.
DEADWIND_GLOWS = [
    (("seep_pool", "seep_boulder", "glow_crater", "slag", "fume_vent", "egg_sacs", "tumour", "eye_mushroom",
      "flesh_pods", "flesh_mass", "flesh_sac", "black_well", "ooze", "heart_mass", "wound_pit", "eye_cluster",
      "open_pod"), (170, 230, 60), 2.6, 0.5),
    (("fz_crystal_pillar", "fz_glass_shard", "stopped_blast"), (180, 120, 255), 2.4, 0.45),
    (("air_tear", "rift_crack", "time_doorway", "false_reflection", "glass_spire", "floating_rock"),
     (180, 120, 255), 2.6, 0.45),
    (("containment_spire",), (120, 220, 255), 3.0, 0.3),
    (("copper_still", "vial_rack", "laboratory"), (150, 230, 70), 2.0, 0.6),
    (("great_pyre", "burn_bin"), (255, 140, 50), 3.6, 0.55),
    (("stopped_fire", "ember_ash"), (255, 120, 40), 2.0, 0.6),
]
DEADWIND = {
    "shade": {"layer": "shade_haunted", "strength": 0.22},
    "weather": [{"layer": "atm_plague_fog", "strength": 0.16, "floor": 0.3, "tile": 18, "speed": (-3, 1)},
                {"layer": "wx_ashfall", "strength": 0.14, "floor": 0.12, "tile": 14, "speed": (-3, 6)}],
    "glows": {"strength": 0.8, "kinds": DEADWIND_GLOWS},
    "light": {"layer": "light_plague_miasma", "strength": 0.16, "breathe": 0.12},
}
DEADWIND_RUPTURE = dict(
    DEADWIND,
    shade={"layer": "shade_haunted", "strength": 0.26},
    weather=[{"layer": "atm_plague_fog", "strength": 0.22, "floor": 0.3, "tile": 18, "speed": (-3, 1)},
             {"layer": "wx_ashfall", "strength": 0.16, "floor": 0.12, "tile": 14, "speed": (-3, 6)}],
    events=[{"layer": "sky_rift_glow", "every": (25, 50), "dur": 1.2, "strength": 0.22, "flash": True}],
    light={"layer": "light_plague_miasma", "strength": 0.22, "breathe": 0.15},
)
FEL = {             # Felwood: the corruption lights the mist green from below
    "shade": {"layer": "shade_haunted", "strength": 0.26},
    "weather": [{"layer": "atm_swamp_mist", "strength": 0.24, "floor": 0.25, "tile": 18, "speed": (-3, 1)}],
    "glows": {"strength": 0.8},
    "light": {"layer": "light_fel_glow", "strength": 0.2, "breathe": 0.15},
}
HIGHWOOD = {        # Stonetalon's west: tall old trees, gold light down through them
    "shade": {"layer": "shade_canopy_dapple", "strength": 0.2, "tile": 11, "drift": (1.2, 0.3)},
    "glows": {"strength": 0.7},
    "light": {"layer": "light_golden_canopy", "strength": 0.22, "breathe": 0.12},
}
BLASTED = {         # Stonetalon's east, burned out: ash still coming down, embers glowing low
    "shade": {"layer": "shade_dust_haze", "strength": 0.12},
    "weather": [{"layer": "wx_ashfall", "strength": 0.24, "floor": 0.12, "tile": 14, "speed": (-6, 14)}],
    "glows": {"strength": 0.8},
    "light": {"layer": "light_ember_underglow", "strength": 0.14, "breathe": 0.15},
}
WETLANDS = {        # the Wetlands: grey marsh light, low mist off the pools, cloud shadow (8 Dec 2026)
    "shade": {"layer": "shade_cloud_shadows", "strength": 0.18, "tile": 16, "drift": (2.0, 0.8)},
    "weather": [{"layer": "atm_swamp_mist", "strength": 0.2, "floor": 0.3, "tile": 18, "speed": (-3, 1)}],
    "glows": {"strength": 0.7},
    "light": {"layer": "light_moonlight", "strength": 0.1, "breathe": 0.1},
}
JUNGLE = {          # Stranglethorn, Feralas, the World Tree: shafts of light through a thick canopy, damp mist
    "shade": {"layer": "shade_jungle_canopy", "strength": 0.2, "tile": 12, "drift": (1.0, 0.3)},
    "weather": [{"layer": "atm_swamp_mist", "strength": 0.14, "floor": 0.3, "tile": 18, "speed": (-3, 1)}],
    "glows": {"strength": 0.7},
    "light": {"layer": "light_jungle_shafts", "strength": 0.24, "breathe": 0.12},
}
ISLES = {           # the Echo Isles and the Crossing: bright sea light, cloud shadow, a little spray
    "shade": {"layer": "shade_cloud_shadows", "strength": 0.15, "tile": 16, "drift": (3.0, 1.0)},
    "weather": [{"layer": "wx_sea_spray", "strength": 0.12, "floor": 0.2, "tile": 14, "speed": (-20, 4)}],
    "glows": {"strength": 0.7},
    "light": {"layer": "light_sun_bloom", "strength": 0.2, "breathe": 0.1},
}
STORM = {           # the Tempest Shallows: storm gloom, light rain and lightning now and then
    "shade": {"layer": "shade_storm_gloom", "strength": 0.3},
    "weather": [{"layer": "wx_rain_light", "strength": 0.26, "floor": 0.1, "tile": 14, "speed": (-40, 220)}],
    "glows": {"strength": 0.8},
    "events": [{"layer": "sky_lightning_flash", "every": (18, 40), "dur": 0.9, "strength": 0.4, "flash": True}],
    "light": {"layer": "light_overcast", "strength": 0.08, "breathe": 0.1},
}
GORGE_RIM = {       # the Searing Gorge's rim: steam off the ground, a little ash, a low red light from the Seam (8 Dec 2026)
    "shade": {"layer": "shade_dust_haze", "strength": 0.1},
    "weather": [{"layer": "wx_ashfall", "strength": 0.12, "floor": 0.06, "tile": 14, "speed": (-6, 14)}],
    "glows": {"strength": 0.7},
    "light": {"layer": "light_ember_underglow", "strength": 0.08, "breathe": 0.15},
}
STEPPES = {         # the Burning Steppes' grass: cloud shadow over the gold, a thin ash on the wind (8 Dec 2026)
    "shade": {"layer": "shade_cloud_shadows", "strength": 0.18, "tile": 16, "drift": (3.0, 1.0)},
    "weather": [{"layer": "wx_ashfall", "strength": 0.08, "floor": 0.04, "tile": 14, "speed": (-8, 10)}],
    "glows": {"strength": 0.7},
    "light": {"layer": "light_desert_glare", "strength": 0.12, "breathe": 0.1},
}
EMBERS = {          # the Ashen Reach: volcanic, ash in the air and fire under everything
    "shade": {"layer": "shade_dust_haze", "strength": 0.14},
    "weather": [{"layer": "wx_ashfall", "strength": 0.26, "floor": 0.12, "tile": 14, "speed": (-6, 14)}],
    "glows": {"strength": 0.8},
    "light": {"layer": "light_ember_underglow", "strength": 0.22, "breathe": 0.15},
}
WINTERSPRING = {    # Winterspring: winter sun on deep snow, light snow drifting, the aurora now and then (4 Dec 2026)
    "shade": {"layer": "shade_storm_gloom", "strength": 0.08},
    "weather": [{"layer": "wx_snow_light", "strength": 0.28, "floor": 0.1, "tile": 14, "speed": (-8, 30)}],
    "glows": {"strength": 0.8},
    "events": [{"layer": "sky_aurora", "every": (60, 140), "dur": 9.0, "strength": 0.4}],
    "light": {"layer": "light_winter_sun", "strength": 0.2, "breathe": 0.12},
}
MOONGLADE = {       # Moonglade: always twilight, fireflies, moonlight, and a shooting star now and then
    "shade": {"layer": "shade_night", "strength": 0.22},
    "weather": [{"layer": "atm_fireflies", "strength": 0.4, "floor": 0.15, "tile": 16, "speed": (-2, -1)}],
    "glows": {"strength": 0.8},
    "events": [{"layer": "sky_shooting_stars", "every": (20, 45), "dur": 1.8, "strength": 0.55},
               {"layer": "sky_falling_star", "every": (60, 120), "dur": 2.2, "strength": 0.5}],
    "light": {"layer": "light_moonlight", "strength": 0.26, "breathe": 0.12},
}
LONG_LODGE = {      # the Unwound Hours' hub: a dark cavern lit by its own sand, and the bright grains go up, not down
    "shade": {"layer": "shade_cave_vignette", "strength": 0.24},
    "weather": [{"layer": "atm_fireflies", "strength": 0.5, "floor": 0.3, "tile": 14, "speed": (1, -26)}],
    "glows": {"strength": 0.9},
    "light": {"layer": "light_golden_canopy", "strength": 0.14, "breathe": 0.18},
}
FIRST_MORNING = {   # the First Morning: too bright, with something always drifting up out of the moss
    "shade": {"layer": "shade_cloud_shadows", "strength": 0.08, "tile": 16, "drift": (2.0, 0.8)},
    "weather": [{"layer": "atm_fireflies", "strength": 0.22, "floor": 0.2, "tile": 16, "speed": (3, -5)}],
    "glows": {"strength": 0.7},
    "light": {"layer": "light_sun_bloom", "strength": 0.3, "breathe": 0.12},
}
LAST_DAY = {        # the Stopped Sea: the sun going down and not getting there, and nothing in the air moving at all
    "glows": {"strength": 0.9},
    "light": {"layer": "light_sun_bloom", "strength": 0.24, "breathe": 0.0},
}
RED_COURT = {       # the Red Court: dim, still, and a petal coming down every so often
    "shade": {"layer": "shade_cave_vignette", "strength": 0.2},
    "weather": [{"layer": "atm_fireflies", "strength": 0.16, "floor": 0.1, "tile": 18, "speed": (2, 9)}],
    "glows": {"strength": 1.0},
}
UNDERCITY = {       # under the ruins: a dark vault lit green by the canals and the cauldrons
    "shade": {"layer": "shade_cave_vignette", "strength": 0.3},
    "glows": {"strength": 0.8},
    "light": {"layer": "light_plague_miasma", "strength": 0.14, "breathe": 0.12},
}

for _p, _maps, _towns in (
    (LONG_LODGE, ("The Long Lodge",), ()), (FIRST_MORNING, ("The Unnamed Shore", "The Unfinished Hills"), ()),
    (MOONGLADE, ("The Lantern Provinces", "The Moon Road"), ()), (LAST_DAY, ("The Stopped Sea",), ()), (RED_COURT, ("The Red Court",), ()),
    (LONG_LODGE, ("Under the Drag",), ()), (FIRST_MORNING, ("The Grown-Over City",), ()), (FIRST_MORNING, ("First Fire", "The Last Open Shop"), ()), (MOONGLADE, ("Lanternwake",), ()),
    (DESERT, ("Valley of Trials", "Durotar", "Southern Thousand Needles", "Badlands North",
             "Badlands South"),
     ("Razor Hill", "Orgrimmar", "Ratchet", "Freewind Post", "Zeppelin Tower", "Kargath")),
    (SAVANNA, ("The Quiet Azeroth", "Northern Barrens", "Central Barrens", "Southern Barrens"), ("Crossroads", "Camp Taurajo")),
    (DUNES, ("The Salt Road", "The Drowned Dunes", "The Hivelands", "Northern Tanaris", "The Abyssal Sands", "The Black Strand", "Glittervein", "The Shimmering Flats"),
     ("Steamwheedle Port", "Fourth Peg", "Onyxhollow", "Saltwheel")),
    (ASPEN, ("The Aspen Wilderness",), ()),
    (TIRISFAL, ("Western Tirisfal", "Deathknell", "Scarlet Monastery Grounds"),
     ("Brill", "Undercity Zeppelin Tower")),
    (PINEWOOD, ("Silverpine North", "Silverpine South", "Fenris Isle"), ("The Sepulcher", "Bloodmoon Village")),
    (HILLS, ("Eastern Hillsbrad", "Western Hillsbrad", "Arathi West", "Arathi Central", "Arathi East"),
     ("Tarren Mill", "Southshore", "Hammerfall", "Saltspur Landing")),
    (PLAGUE, ("Western Plaguelands South", "Western Plaguelands North", "Eastern Plaguelands West",
              "Eastern Plaguelands East"), ("The Bulwark", "The Pale Watch", "Light's Hope Chapel")),
    (DEADWIND, ("Deadwind West",), ("Ariden's Watch",)),
    (WETLANDS, ("Wetlands North", "Wetlands South"), ("Menethil Harbor",)),
    (WINTERSPRING, ("Winterspring West", "Winterspring East", "Winterspring North", "Winterspring South"),
     ("Everlook",)),
    (DEADWIND_RUPTURE, ("Deadwind East",), ()),
    (FEL, ("North Felwood", "South Felwood"), ("Emerald Sanctuary", "Timbermaw Tunnel")),
    (HIGHWOOD, ("Stonetalon West",), ("Sun Rock Retreat",)),
    (BLASTED, ("Stonetalon East",), ()),
    (JUNGLE, ("Northern Stranglethorn", "Central Stranglethorn", "Southern Stranglethorn", "The High Wilderness",
              "The Lakkari Basin", "The Terror Run", "Fire Plume Ridge", "The Forgotten Coast", "The Twin Colossals", "Rootwater Isle", "The Lower Boughs", "The Middle Boughs",
              "The Upper Boughs", "The Cloudbreak"),
     ("Grom'gol", "Booty Bay", "Marshal's Refuge", "Grom'gol Zeppelin Tower", "Camp Mojache", "Feathermoon Stronghold",
      "The Great Settlement")),
    (ISLES, ("Echo Isles", "The Crossing", "The Bloodsail Anchorage"), ("Pearlwatch",)),
    (STORM, ("Tempest Shallows", "The Sunless Call", "The Sunless Call: The Rim"), ()),   # the raid's boat and rim
    (EMBERS, ("The Ashen Reach", "The Cauldron"), ("Cinderwharf",)),
    (GORGE_RIM, ("The Gorge Rim",), ("Thorium Point",)),
    (STEPPES, ("The East Steppes", "The West Steppes"), ("Flame Crest",)),
    (BLASTED, ("The Scorch",), ()),
):
    for _n in _maps:
        ZONES[_n] = _p
    for _n in _towns:
        ZONES[_n] = _town(_p)
ZONES["Moonglade"] = MOONGLADE
ZONES["Shadowprey Village"] = _town(DESOLACE_MIDDLE)    # the coast: the same dust, gentler, and no ghost herd
ZONES["Shadowprey Village"].pop("life", None)

# MULGORE UNDER THE ECLIPSE (docs/mulgore_brief.md, 30 Nov 2026). A stand-in until an eclipse layer is drawn: Kyle wants
# it dark, epic and Final Fantasy-like, so this is the one place a town is allowed to go properly dark. A night shade
# over a haunted vignette, ash drifting down, the ground lit from below in ember red, and the war camp's fires and
# braziers the only warm light. It is not passed through _town(): the eclipse is the point of the place.
ECLIPSE_GLOWS = [
    (("eclipse_brazier", "risen_pyre"), (235, 70, 45), 3.0, 0.55),
    (("sunreach_portal_lit",), (200, 235, 110), 3.2, 0.5),
]
ECLIPSE = {
    "shade": [{"layer": "shade_night", "strength": 0.26},
              {"layer": "shade_haunted", "strength": 0.2}],
    "weather": [{"layer": "wx_ashfall", "strength": 0.12, "floor": 0.1, "tile": 16, "speed": (-2, 6)}],
    "glows": {"strength": 0.9, "kinds": ECLIPSE_GLOWS},
    "light": {"layer": "light_ember_underglow", "strength": 0.18, "breathe": 0.14},
}
ZONES["Eclipsed Taurajo"] = ECLIPSE
ZONES["The Quillboar Ground"] = ECLIPSE
ZONES["Narache"] = ECLIPSE
ZONES["The Bloodhoof Approach"] = ECLIPSE
ZONES["Western Mulgore"] = ECLIPSE
ZONES["The Venture Co. Mine"] = ECLIPSE
ZONES["The Fallen Bluff Approach"] = ECLIPSE
for _bluff in ("The Fallen Bluff", "The Fallen Bluff: The Hunter Rise", "The Fallen Bluff: The Spirit Rise", "The Fallen Bluff: The Elder Rise",
               "The Fallen Bluff: The High Rise", "The Fallen Bluff: The Black Sun"):
    ZONES[_bluff] = ECLIPSE
ZONES["Undercity"] = UNDERCITY

# ---------------------------------------------------------------------------------------------- caves and dungeons
# Kyle, 21 Nov 2026: "we can do some caves and skull/frontier zones. Since the hidden zones don't always follow logic
# they need to be assessed properly." Each cave below was looked at on its own (its props, its name, what it's for)
# and given the treatment that fits it, not its parent's. Underground, the props carry most of the light: the
# vignette keeps the edges dark so the braziers, crystals and glowing things have somewhere to show.
def _cave(vig=0.26, **extra):
    fx = {"shade": [{"layer": "shade_cave_vignette", "strength": vig}], "glows": {"strength": 0.8}}
    tint = extra.pop("tint", None)
    if tint:
        fx["shade"].append(tint)
    fx.update(extra)
    return fx


_fog = lambda layer, k, floor=0.3: {"layer": layer, "strength": k, "floor": floor, "tile": 18,  # noqa: E731
                                    "speed": (-3, 1)}
_lt = lambda layer, k: {"layer": layer, "strength": k, "breathe": 0.12}  # noqa: E731
EARTH = _cave()                                                        # dens, burrows, beast caves
MINE = _cave(0.3, tint={"layer": "shade_dust_haze", "strength": 0.08})    # dust in the lamplight
DAYLIT = _cave(0.2, light=_lt("light_cave_skylight", 0.18))            # open to the sky somewhere
FIRE = _cave(0.28, weather=[_fog("atm_steam", 0.16, 0.25)], light=_lt("light_ember_underglow", 0.2))
GROTTO = _cave(0.28, tint={"layer": "shade_underwater", "strength": 0.14})  # sea caves: a cool green-blue cast
DROWNED = _cave(0.28, tint={"layer": "shade_underwater", "strength": 0.18})
CRYPT = _cave(0.28, tint={"layer": "shade_haunted", "strength": 0.16}, weather=[_fog("atm_ground_fog", 0.18)])
PLAGUE_CAVE = _cave(0.28, tint={"layer": "shade_haunted", "strength": 0.16}, weather=[_fog("atm_plague_fog", 0.16)],
                    light=_lt("light_plague_miasma", 0.12))
HALLS = _cave(0.24)                                                    # keeps, monasteries: built and lit rooms
CATHEDRAL = _cave(0.22, light=_lt("light_holy_column", 0.14))
FEL_CAVE = _cave(0.3, light=_lt("light_fel_glow", 0.14))
NEST = _cave(0.3, tint={"layer": "shade_haunted", "strength": 0.12})  # webs and hives: close and dark
HIVE = _cave(0.28, tint={"layer": "shade_dust_haze", "strength": 0.1})
ICE = _cave(0.28, tint={"layer": "shade_night", "strength": 0.1}, light=_lt("light_winter_sun", 0.14))
CRYSTAL = _cave(0.3, tint={"layer": "shade_night", "strength": 0.1}, light=_lt("light_crystal_cave", 0.16))
GREEN = _cave(0.26, weather=[_fog("atm_swamp_mist", 0.14)], light=_lt("light_cave_skylight", 0.12))
MOONWELL = _cave(0.26, light=_lt("light_moonlight", 0.16))
SHIP = _cave(0.28)
ARCANE = _cave(0.26, light=_lt("light_arcane_shimmer", 0.12))
STORM_CAVE = _cave(0.26, weather=[{"layer": "wx_rain_light", "strength": 0.16, "floor": 0.1, "tile": 14,
                                   "speed": (-40, 220)}],
                   events=[{"layer": "sky_lightning_flash", "every": (15, 35), "dur": 0.9, "strength": 0.35,
                            "flash": True}])
FADED = _cave(0.28, weather=[_fog("atm_void_wisps", 0.14, 0.25)], light=_lt("light_dusk", 0.12))
FOUNDRY = _cave(0.26, weather=[_fog("atm_steam", 0.12, 0.25)], light=_lt("light_ember_underglow", 0.12))
BLOODY = _cave(0.32, light=_lt("light_ember_underglow", 0.12))
#: the Black Ordu's hollow: open to a sky full of ash, the camp's fires low (9 Dec 2026)
ASH_HOLLOW = _cave(0.22, tint={"layer": "shade_dust_haze", "strength": 0.1},
                   weather=[{"layer": "wx_ashfall", "strength": 0.22, "floor": 0.1, "tile": 14, "speed": (-6, 14)}],
                   light=_lt("light_ember_underglow", 0.12))
DEEP_DARK = _cave(0.36, tint={"layer": "shade_underwater", "strength": 0.14})
DREAM = _cave(0.28, weather=[_fog("atm_swamp_mist", 0.16)], light=_lt("light_arcane_shimmer", 0.1))
FALLOUT_CAVE = lambda k: _cave(  # noqa: E731
    0.28, tint={"layer": "shade_haunted", "strength": 0.12}, weather=[_fog("atm_plague_fog", 0.12 + k * 0.3)],
    glows={"strength": 0.85, "kinds": DEADWIND_GLOWS}, light=_lt("light_plague_miasma", 0.14 + k * 0.4))

CAVES = [
    (EARTH, ("The Dripping Seep", "The Den", "Dustwind Cave", "Boulder'gor", "Boulderfist Hall", "Razorfen Kraul", "The Broodspiral",
            "The Thornheart Warren", "Dustbelch Grotto", "Uldaman", "Uldaman: The Hall of Records", "The Dreadmaul Den",
            "Hoofrock Hollow")),
    (MINE, ("Azurelode Mine", "Boulder Lode Mine", "Windshear Mine", "Drywhisker Deeps")),
    (DAYLIT, ("Thunder Ridge", "Drygulch Ravine", "Serena's Hollow", "The Eldest's Crown", "The Eldest Sequoia",
             "Shriekhollow", "The Sunken Kraal")),
    (FIRE, ("Ragefire Chasm", "The Emberdeep", "The Ashvent", "The Cinderwell", "The Bone Hollow", "The Slave Tunnels",
            "The Seam Below", "The Plume's Throat", "The Glass Pipes", "The Ember Clutch", "The Black Ordu: The Kiln Below")),
    (ASH_HOLLOW, ("The Black Ordu",)),
    (GROTTO, ("Sunken Grotto of the Deep", "The Tidewrack", "Wrackline Hold", "Sunken Temple Grotto",
             "Hetaera's Grotto", "The Lashings", "The Drownbell")),
    (DROWNED, ("The Drowned Pens", "Blackfathom Deeps", "The Drowned Shrine", "The Drowned Barrow", "The Drowning Floor",
              "The Drowned Palace", "The Drowned Palace: The Queen's Vault")),
    (CRYPT, ("Scholomance", "The Hollow Below: The Ancient Burial Grounds",
            "Scholomance: Lower Halls", "Scarlet Crypt", "The Marris Crypt", "Shadowfang Keep",
            "The Ossuary Below", "Scourge Cave", "The Kurgan")),
    (PLAGUE_CAVE, ("Thelgen Rock", "Stratholme", "Stratholme: Service Entrance", "Stratholme: Slaughter Square", "Plague Depths",
                  "The Writhing Deep", "The Bone Mines")),
    (HALLS, ("Hearthglen", "Hearthglen: Mardenholde Keep", "Scarlet Monastery: Graveyard",
            "Scarlet Monastery: Library", "Scarlet Monastery: Armory", "Durnholde Keep", "Dun Garok",
            "Dire Maul: The Gordok Commons", "Dire Maul: The Evening Before",
            "Stromgarde Keep", "Tiragarde Keep", "Ambermill Tower", "Gurbashi Arena", "Zalazane's Hollow")),
    (CATHEDRAL, ("Scarlet Monastery: Cathedral",)),
    (FEL_CAVE, ("Burning Blade Coven", "The Hollow Below: The Forgotten Sanctuary",
               "Skull Rock", "Jaedenar", "Shadowpine Altar", "Haldarr Den", "Grom's Rest",
               "The Rotroot Deeps", "The Hollow of Masks")),
    (NEST, ("Night Web's Hollow", "Widow's Lair", "The Zukk'ash Hive")),
    (HIVE, ("The Royal Hive", "The Undercrust", "The Dry Deep")),
    (ICE, ("The Frostward Descent", "The Weeping Ice", "Howling Barrows", "The Ice Thistle Caves",
           "The Winterfall Deeps", "Mazthoril", "Mazthoril: The Deep Lair")),
    (CRYSTAL, ("The Hall of Sorting", "The Mother Vein", "The Hollow Below: The Hidden Depths",
               "The Cistern", "The Severed Vein", "Gallery Zero", "The Salt Sink", "Maraudon",
               "Maraudon: The Wicked Grotto", "Maraudon: Earth Song Falls")),
    (GREEN, ("The Steaming Hollow", "Wailing Caverns", "Rotvine Hollow", "Veilfall Cave", "The Knothollow", "The World-Root Hollow",
            "Maraudon: Foulspore Cavern", "Dire Maul", "Dire Maul: The Warpwood Quarter")),
    (MOONWELL, ("Moonwell Hollow",)),
    (SHIP, ("The Bloodsail Raider", "The Raider's Hold", "The Galleon's Hold", "The Captain's Cabin")),
    (ARCANE, ("The Golem Vault", "The Keel", "The Ascendant Spire", "The Ascendant Spire: The Command Spire",
             "Dire Maul: The Capital Gardens")),
    (STORM_CAVE, ("The Stormsplit", "The Storm-Well")),
    (FADED, ("The Hearthdeep", "The Wellspring", "The Hollow Engine")),
    (FOUNDRY, ("The Gravity Foundry", "The Gravity Foundry: The Keelworks", "Khaz Varun, the Black Hollow")),
    (BLOODY, ("The Blood Pits",)),
    (DEEP_DARK, ("The Lightless Reach",)),
    (DREAM, ("The Dreaming Root",)),
]
for _p, _names in CAVES:
    for _n in _names:
        ZONES[_n] = _p
#: it never stops raining in there (rebuilt 22 Dec 2026)
ZONES["The Weeping Cave"] = _cave(0.26, tint={"layer": "shade_underwater", "strength": 0.12},
                                  weather=[{"layer": "wx_rain_light", "strength": 0.24, "floor": 0.1, "tile": 14, "speed": (-20, 220)}])
ZONES["The Widows' Nest"] = FALLOUT_CAVE(0.0)
ZONES["The Drowned Seep"] = FALLOUT_CAVE(0.15)
ZONES["The Exclusion Zone"] = FALLOUT_CAVE(0.1)
ZONES["The Exclusion Zone: The Reactor Hall"] = FALLOUT_CAVE(0.2)
ZONES["The Exclusion Zone: The Foot"] = dict(FALLOUT_CAVE(0.3), events=[
    {"layer": "sky_rift_glow", "every": (20, 40), "dur": 1.2, "strength": 0.24, "flash": True}])
ZONES["The Galleon's Weather Deck"] = ISLES          # out on deck, under the open sky
ZONES["Rocky Pass"] = ASPEN                        # a pass through the aspens, open to the sky

# ------------------------------------------------------------------------------------- the hidden places (spoilers)
# Each from its own brief in its builder, never from the map it hides in: they don't follow their neighbours' logic.
_storm_bolts = [{"layer": "sky_lightning_flash", "every": (10, 25), "dur": 0.9, "strength": 0.4, "flash": True},
                {"layer": "sky_lightning_a", "every": (25, 50), "dur": 0.6, "strength": 0.5, "flash": True},
                {"layer": "sky_lightning_b", "every": (25, 50), "dur": 0.6, "strength": 0.5, "flash": True}]
_rainbow = {"layer": "sky_rainbow", "every": (70, 140), "dur": 8.0, "strength": 0.28}
HIDDEN = {
    # grey sand, grey water, the old dead under it
    "The Saltgrave": {"shade": {"layer": "shade_storm_gloom", "strength": 0.22},
                      "weather": [_fog("atm_ground_fog", 0.24), {"layer": "wx_sea_spray", "strength": 0.1,
                                  "floor": 0.2, "tile": 14, "speed": (-20, 4)}],
                      "glows": {"strength": 0.8}, "light": _lt("light_overcast", 0.06)},
    # sand fired to glass, fire still walking about
    "The Glasswaste": {"shade": {"layer": "shade_dust_haze", "strength": 0.12}, "weather": [_shimmer(0.26)],
                       "glows": {"strength": 0.8}, "light": _lt("light_desert_glare", 0.24)},
    # a dead pine wood in a fog that never lifts
    "The Weeping Pines": {"shade": [{"layer": "shade_haunted", "strength": 0.28},
                                    {"layer": "shade_canopy_dapple", "strength": 0.16, "tile": 11,
                                     "drift": (1.0, 0.3)}],
                          "weather": [_fog("atm_ground_fog", 0.38), _fog("atm_fog_bank", 0.12, 0.35)],
                          "glows": {"strength": 0.8}, "light": _lt("light_moonlight", 0.12)},
    # mangroves in water gone green with sap
    "The Tanglewood Shoals": dict(JUNGLE, weather=[_fog("atm_swamp_mist", 0.24)]),
    # a lagoon where drowned gods are still listening
    "The Drowned Idols": dict(JUNGLE, shade=[JUNGLE["shade"], {"layer": "shade_haunted", "strength": 0.14}],
                              weather=[_fog("atm_swamp_mist", 0.2)]),
    # a caravan under the dunes, the sand moving
    "The Buried Caravan": dict(DUNES, weather=[_shimmer(0.18), {"layer": "wx_sandstorm", "strength": 0.12,
                                               "floor": 0.15, "tile": 16, "speed": (-30, 4)}]),
    # a grove the moon has never seen
    "The Moonless Glade": {"shade": [{"layer": "shade_night", "strength": 0.3},
                                     {"layer": "shade_haunted", "strength": 0.2}],
                           "weather": [_fog("atm_void_wisps", 0.14, 0.25)], "glows": {"strength": 0.85}},
    # a moor always under a storm, lightning called down on the stones
    "The Stormcrag": dict(STORM, events=_storm_bolts),
    # the plague got to the lost orchard first
    "The Ashen Orchard": {"shade": {"layer": "shade_haunted", "strength": 0.24},
                          "weather": [_fog("atm_plague_fog", 0.16), {"layer": "wx_ashfall", "strength": 0.12,
                                      "floor": 0.12, "tile": 14, "speed": (-3, 6)}],
                          "glows": {"strength": 0.75}, "light": _lt("light_plague_miasma", 0.12)},
    # a caldera of boiling springs and steaming flats
    "The Painted Springs": {"weather": [_fog("atm_steam", 0.2, 0.25), _shimmer(0.1)], "glows": {"strength": 0.75},
                            "light": _lt("light_sun_bloom", 0.16)},
    # a forest from before forests, black water, air thick enough to drink
    "The Coal Forest": {"shade": {"layer": "shade_jungle_canopy", "strength": 0.24, "tile": 12, "drift": (1.0, 0.3)},
                        "weather": [_fog("atm_swamp_mist", 0.24)], "glows": {"strength": 0.75},
                        "light": _lt("light_jungle_shafts", 0.18)},
    # a cold fen where lights move over the water at night
    "The Lanternmere": {"shade": {"layer": "shade_haunted", "strength": 0.2},
                        "weather": [_fog("atm_ground_fog", 0.3), {"layer": "atm_fireflies", "strength": 0.3,
                                    "floor": 0.15, "tile": 16, "speed": (-2, -1)}],
                        "glows": {"strength": 0.8}, "light": _lt("light_moonlight", 0.18)},
    # sealed in its wardstones, late afternoon forever
    "The Sunward Waystation": {"shade": {"layer": "shade_canopy_dapple", "strength": 0.16, "tile": 11,
                                         "drift": (1.2, 0.3)},
                               "weather": [{"layer": "atm_golden_motes", "strength": 0.26, "floor": 0.15, "tile": 16,
                                            "speed": (-2, -1)}],
                               "glows": {"strength": 0.75}, "light": _lt("light_golden_canopy", 0.3)},
    # a steppe under snow since the Integration
    "The Long Winter": {"shade": {"layer": "shade_storm_gloom", "strength": 0.12},
                        "weather": [{"layer": "wx_snow_light", "strength": 0.3, "floor": 0.1, "tile": 14,
                                     "speed": (-8, 30)}],
                        "glows": {"strength": 0.8}, "light": _lt("light_winter_sun", 0.22)},
    # terraces of rain pools on the bark, and a rainbow now and then
    "The Raincatch": {"shade": {"layer": "shade_jungle_canopy", "strength": 0.16, "tile": 12, "drift": (1.0, 0.3)},
                      "weather": [{"layer": "wx_drizzle", "strength": 0.2, "floor": 0.1, "tile": 14,
                                   "speed": (-10, 60)}],
                      "events": [_rainbow], "glows": {"strength": 0.75}, "light": _lt("light_overcast", 0.06)},
    # the Amazon's tallest crowns, caught in the tree
    "The Kapok Crowns": dict(JUNGLE, weather=[{"layer": "atm_golden_motes", "strength": 0.18, "floor": 0.15,
                                               "tile": 16, "speed": (-2, -1)}]),
    # an eyrie under a thunderhead that never moves
    "The Stormroost": dict(STORM, events=_storm_bolts),
    # a model of the heavens: stars cross it
    "The Orrery": {"shade": {"layer": "shade_night", "strength": 0.14},
                   "events": [{"layer": "sky_shooting_stars", "every": (15, 35), "dur": 1.8, "strength": 0.55},
                              {"layer": "sky_falling_star", "every": (40, 80), "dur": 2.2, "strength": 0.5}],
                   "glows": {"strength": 0.8}, "light": _lt("light_arcane_shimmer", 0.16)},
    # a cloud shelf full of lost ships
    "The Cloudwreck": {"shade": {"layer": "shade_cloud_shadows", "strength": 0.18, "tile": 16, "drift": (3.0, 1.0)},
                       "weather": [_fog("atm_fog_bank", 0.16, 0.35)], "glows": {"strength": 0.75},
                       "light": _lt("light_sun_bloom", 0.16)},
    # a table mountain in the sky, waterfalls pouring off into nothing
    "The Lost Tepui": {"shade": {"layer": "shade_cloud_shadows", "strength": 0.16, "tile": 16, "drift": (3.0, 1.0)},
                       "weather": [_fog("atm_waterfall_mist", 0.16, 0.35)], "events": [_rainbow],
                       "glows": {"strength": 0.75}, "light": _lt("light_sun_bloom", 0.2)},
    # the hidden libraries under the Underdark
    "The Unwritten Stacks": dict(UNDERDARK, light=_lt("light_arcane_shimmer", 0.14)),
    "The Palimpsest Vault": dict(UNDERDARK, light=_lt("light_arcane_shimmer", 0.18)),
}
ZONES.update(HIDDEN)

#: the Underbed: you're under a river, and the light comes down through it (24 Dec 2026)
UNDERBED = {
    "shade": {"layer": "shade_cave_vignette", "strength": 0.18},
    "weather": [{"layer": "uw_caustics_a", "strength": 0.34, "floor": 0.0, "tile": 9, "speed": (5, 3), "parallax": 1.0},
                {"layer": "uw_caustics_b", "strength": 0.27, "floor": 0.0, "tile": 12.3, "speed": (-3, 4), "parallax": 1.0}],
    "glows": {"strength": 0.9},
}
#: the Quiet Kingdom: it's always just after dusk, and somebody's lit the candles (24 Dec 2026)
QUIET_KINGDOM = {
    "weather": [{"layer": "atm_ground_fog", "strength": 0.26, "floor": 0.25, "tile": 18, "speed": (-4, 1), "parallax": 1.0},
                {"layer": "atm_fireflies", "strength": 0.2, "floor": 0.1, "tile": 18, "speed": (1, -3)}],
    "glows": {"strength": 0.95},
    "light": {"layer": "light_moonlight", "strength": 0.2, "breathe": 0.1},
}
#: the Open Cage: it's always a bright morning, and there's fluff about (24 Dec 2026)
OPEN_CAGE = {
    "shade": {"layer": "shade_cloud_shadows", "strength": 0.14, "tile": 20, "drift": (2.0, 0.8)},
    "weather": [{"layer": "atm_fireflies", "strength": 0.14, "floor": 0.05, "tile": 18, "speed": (2, 1)}],
    "glows": {"strength": 0.5},
}
#: the Undelivered: a pale afternoon, with a wind along the ground (24 Dec 2026)
UNDELIVERED = {
    "shade": {"layer": "shade_cloud_shadows", "strength": 0.16, "tile": 18, "drift": (4.0, 1.0)},
    "weather": [{"layer": "atm_ground_fog", "strength": 0.12, "floor": 0.05, "tile": 18, "speed": (9, 1), "parallax": 1.0}],
    "glows": {"strength": 0.7},
}
#: Dustwallow Marsh: low cloud, and mist off the water (24 Dec 2026)
DUSTWALLOW = {
    "shade": {"layer": "shade_cloud_shadows", "strength": 0.14, "tile": 20, "drift": (1.4, 0.5)},
    "weather": [{"layer": "atm_ground_fog", "strength": 0.15, "floor": 0.05, "tile": 18, "speed": (3, 1), "parallax": 1.0}],
    "glows": {"strength": 0.9},
}
#: the Low Sky: nothing moves but the lights (24 Dec 2026)
LOW_SKY = {
    "weather": [{"layer": "atm_fireflies", "strength": 0.2, "floor": 0.1, "tile": 18, "speed": (1, -2)}],
    "glows": {"strength": 1.0},
}
#: the Backwater: an ordinary bright day (24 Dec 2026)
BACKWATER = {
    "shade": {"layer": "shade_cloud_shadows", "strength": 0.12, "tile": 20, "drift": (1.6, 0.4)},
    "glows": {"strength": 0.9},
}
#: the Old Light: high, and dry, and very clear (26 Dec 2026)
OLD_LIGHT = {
    "shade": {"layer": "shade_cloud_shadows", "strength": 0.08, "tile": 22, "drift": (1.2, 0.3)},
    "glows": {"strength": 0.9},
}
#: Wendway: cedar shade, a bit of mist, and leaves coming down (26 Dec 2026)
ROUND_ROAD = {
    "shade": {"layer": "shade_canopy_dapple", "strength": 0.14, "tile": 12, "drift": (1.0, 0.3)},
    "weather": [{"layer": "atm_golden_motes", "strength": 0.2, "floor": 0.1, "tile": 16, "speed": (-2, -1)}],
    "glows": {"strength": 1.0},
}
#: Madderfell: thin flat light, and a bit of white fluff going by (26 Dec 2026)
COLORLESS = {
    "weather": [{"layer": "atm_golden_motes", "strength": 0.1, "floor": 0.05, "tile": 18, "speed": (2, 1)}],
    "glows": {"strength": 0.9},
}
#: Malachar: sun on polished stone, and salt in the air (26 Dec 2026)
PETRIFIED = {
    "weather": [{"layer": "atm_golden_motes", "strength": 0.12, "floor": 0.06, "tile": 18, "speed": (4, 1)}],
    "glows": {"strength": 0.9},
}
#: Skarhavn: cold bright sea air (Thunvald, 27 Dec 2026)
SKARHAVN = {
    "weather": [{"layer": "wx_sea_spray", "strength": 0.12, "floor": 0.04, "tile": 18, "speed": (4, 1)}, {"layer": "shade_cloud_shadows", "strength": 0.14, "floor": 0.06, "tile": 40, "speed": (3, 1)}],
    "glows": {"strength": 0.9},
}
#: Vidmark: a long wind over the grass, and the clouds going across it (Thunvald, 27 Dec 2026)
VIDMARK = {
    "weather": [{"layer": "atm_golden_motes", "strength": 0.14, "floor": 0.06, "tile": 18, "speed": (5, 1)}, {"layer": "shade_cloud_shadows", "strength": 0.18, "floor": 0.06, "tile": 44, "speed": (4, 1)}],
    "glows": {"strength": 0.9},
}
#: Sunnavang: chaff in the sun (Thunvald, 27 Dec 2026)
SUNNAVANG = {
    "weather": [{"layer": "atm_golden_motes", "strength": 0.26, "floor": 0.12, "tile": 15, "speed": (2, 1)}, {"layer": "shade_cloud_shadows", "strength": 0.10, "floor": 0.04, "tile": 44, "speed": (2, 1)}],
    "glows": {"strength": 0.9},
}
#: Kvernfoss: spray off the falls, and the sun in it (Thunvald, 27 Dec 2026)
KVERNFOSS = {
    "weather": [{"layer": "atm_mist_wisps", "strength": 0.16, "floor": 0.08, "tile": 26, "speed": (3, -1)}, {"layer": "atm_golden_motes", "strength": 0.10, "floor": 0.04, "tile": 16, "speed": (1, 1)}],
    "glows": {"strength": 0.9},
}
#: Haugland: a long evening, and the light coming in low over the mounds (Thunvald, 27 Dec 2026)
HAUGLAND = {
    "weather": [{"layer": "atm_golden_motes", "strength": 0.20, "floor": 0.10, "tile": 16, "speed": (2, 1)}, {"layer": "shade_cloud_shadows", "strength": 0.16, "floor": 0.06, "tile": 44, "speed": (3, 1)}],
    "glows": {"strength": 0.9, "kinds": [(("lantern_post",), (255, 178, 88), 4.0, 0.44), (("th_cottage", "th_longhouse", "fire_pit", "th_smithy"), (255, 170, 84), 3.2, 0.36)]},
}
#: Stenhald: sparks off the Long Fire, going up a very long way (Thunvald, 27 Dec 2026)
STENHALD = {
    "weather": [{"layer": "atm_golden_motes", "strength": 0.22, "floor": 0.10, "tile": 14, "speed": (0, -2)}],
    "glows": {"strength": 0.9, "kinds": [(("lantern_post",), (255, 178, 88), 4.0, 0.44), (("th_cottage", "th_longhouse", "th_stump_house", "fire_pit", "th_smithy"), (255, 170, 84), 3.2, 0.36)]},
}
#: Regndal: it's always raining, and it's coming down through leaves (Thunvald, 27 Dec 2026)
REGNDAL = {
    "weather": [{"layer": "wx_rain_light", "strength": 0.20, "floor": 0.10, "tile": 14, "speed": (-14, 210)}, _fog("atm_waterfall_mist", 0.07, 0.30)],
    "glows": {"strength": 0.9, "kinds": [(("street_lamp", "lantern_post"), (255, 184, 96), 4.4, 0.46), (("brazier", "sc_hearth"), (255, 160, 80), 4.0, 0.42), (("small_houses", "box_houses", "stilt_house", "th_cottage"), (255, 176, 90), 3.0, 0.30)]},
}
#: Holmgang: a still morning, and a bit of mist lying on the water (Thunvald, 27 Dec 2026)
HOLMGANG = {
    "weather": [_fog("atm_waterfall_mist", 0.05, 0.25)],
    "glows": {"strength": 0.8, "kinds": [(("street_lamp", "lantern_post"), (255, 190, 104), 4.0, 0.36), (("brazier", "fire_pit"), (255, 160, 80), 3.6, 0.38)]},
}
#: Stenmel: the sand never quite lies down (Thunvald, 27 Dec 2026)
STENMEL = {
    "weather": [{"layer": "atm_golden_motes", "strength": 0.14, "floor": 0.06, "tile": 13, "speed": (34, 6)}],
    "glows": {"strength": 0.8, "kinds": [(("street_lamp", "lantern_post"), (255, 196, 116), 4.0, 0.34), (("brazier", "th_smithy"), (255, 164, 84), 3.4, 0.36)]},
}
#: Tordenvik: a bit of rain in the wind, and it lights up from underneath (Thunvald, 27 Dec 2026)
TORDENVIK = {
    "weather": [{"layer": "wx_rain_light", "strength": 0.12, "floor": 0.05, "tile": 15, "speed": (-60, 200)}, _fog("atm_waterfall_mist", 0.05, 0.40)],
    "glows": {"strength": 1.0, "kinds": [(("lightning_rod", "storm_rod", "lightning_spire"), (150, 200, 255), 4.4, 0.40), (("crystal_tree_blue", "glass_blue", "crystal_torch"), (150, 200, 255), 3.2, 0.24), (("street_lamp", "mead_hall", "small_houses", "box_houses"), (255, 190, 104), 3.4, 0.32)]},
}
#: Myrvann: a quarter past dusk, and it always is, and there's mist on the water (Thunvald, 27 Dec 2026)
MYRVANN = {
    "shade": [{"layer": "shade_night", "strength": 0.16}],
    "weather": [_fog("atm_waterfall_mist", 0.09, 0.40)],
    "glows": {"strength": 1.0, "kinds": [(("street_lamp",), (255, 196, 104), 4.4, 0.62), (("stilt_house", "stump_house", "box_houses", "th_smithy", "soup_cauldron"), (255, 176, 92), 3.4, 0.46)]},
}
#: Glodmark: sparks going up, and it's warm (Thunvald, 27 Dec 2026)
GLODMARK = {
    "particles": {"sprites": ["p_ember"], "count": 30, "size": 0.40, "fall": -26, "wind": 10, "sway": 12, "spin": 10},
    "glows": {"strength": 1.0, "kinds": [(("th_smithy", "ip_forge", "ip_smelter", "ab_crucible", "ab_slag_heap", "sc_brazier"), (255, 150, 60), 4.0, 0.52), (("street_lamp", "stump_house", "stilt_house", "box_houses"), (255, 184, 96), 3.4, 0.40), (("obsidian_spires",), (150, 110, 255), 3.0, 0.26)]},
}
#: Nordglim: a bit of fine snow going by, and it's night, and the green's coming from underneath (Thunvald, 27 Dec 2026)
NORDGLIM = {
    "shade": [{"layer": "shade_night", "strength": 0.22}],
    "particles": {"sprites": ["p_snow_soft", "p_snowflake"], "count": 26, "size": 0.32, "fall": 22, "wind": 26, "sway": 8, "spin": 8},
    "glows": {"strength": 1.0, "kinds": [(("street_lamp", "box_houses", "sledge_tent"), (255, 190, 104), 4.0, 0.56), (("fire_pit", "sc_pyre", "soup_cauldron"), (255, 160, 70), 5.0, 0.62)]},
}
#: Isbrodd: it's bright, and there's a bit of snow blowing off the top (Thunvald, 27 Dec 2026)
ISBRODD = {
    "particles": {"sprites": ["p_snow_soft"], "count": 16, "size": 0.30, "fall": 16, "wind": 40, "sway": 6, "spin": 4},
    "glows": {"strength": 0.8, "kinds": [(("street_lamp", "box_houses", "stump_house", "th_smithy"), (255, 196, 112), 3.0, 0.32)]},
}
#: Sotviken: it's always evening, and there's a warm flake or two coming down, and every window's lit (Thunvald, 28 Dec 2026)
SOTVIKEN = {
    "shade": [{"layer": "shade_night", "strength": 0.20}],
    "particles": {"sprites": ["p_snow_rose", "p_snow_soft"], "count": 24, "size": 0.38, "fall": 20, "wind": 6, "sway": 10, "spin": 8},
    "glows": {"strength": 1.0, "kinds": [(("sot_great_lamp",), (255, 120, 70), 9.0, 0.70), (("street_lamp", "sot_beacon", "sot_float_light", "whalerib"), (255, 156, 90), 4.4, 0.60), (("sot_row", "sot_townhouse", "sot_tall", "sot_inn", "sot_counting", "di_shop", "di_inn", "crane_warehouse", "sot_ship"), (255, 172, 96), 4.0, 0.44), (("sc_fire_tower", "ip_smelter", "red_jars", "red_heap"), (255, 90, 60), 4.0, 0.46), (("kh_lantern",), (120, 180, 255), 3.4, 0.40)]},
}
#: Hjarteslag: a clear cold dusk, with a bit of light coming up off the reef (Thunvald, 28 Dec 2026)
HJARTESLAG = {
    "shade": [{"layer": "shade_night", "strength": 0.12}],
    "particles": {"sprites": ["p_mote_arcane"], "count": 18, "size": 0.30, "fall": -8, "wind": 8, "sway": 12, "spin": 0},
    "glows": {"strength": 1.0, "kinds": [(("glow_fan", "glow_coral", "pillar_coral", "glass_sponge", "glow_tree", "table_coral", "glow_clam", "glow_spring"), (90, 220, 255), 4.6, 0.46), (("anemones",), (220, 130, 255), 3.6, 0.40), (("lightning_core", "storm_rod", "lightning_battery", "engine_pylon", "kh_lantern", "stormstone"), (120, 180, 255), 5.0, 0.50), (("crystal_lantern", "sledge_tent", "cauldron"), (255, 190, 110), 3.6, 0.44), (("red_jars", "sc_brazier"), (255, 90, 60), 3.6, 0.40)]},
}
#: inside Himmelhval: it's warm, and there's something drifting up (the first T2 raid, 29 Dec 2026)
HIMMELHVAL = {
    "particles": {"sprites": ["p_ember"], "count": 18, "size": 0.30, "fall": -12, "wind": 3, "sway": 12, "spin": 4},
    "light": {"layer": "light_ember_underglow", "strength": 0.12, "breathe": 0.30},
    "glows": {"strength": 1.0, "kinds": [(("hv_red_fall", "hv_tooth_ring", "closed_pod", "pod_cluster"), (255, 70, 60), 4.4, 0.40), (("tube_worms", "anemones"), (255, 130, 150), 3.4, 0.36), (("hv_wall_chain", "ab_furnace", "slag_heap", "hv_iron_gate", "sc_brazier"), (255, 150, 60), 4.4, 0.55),
                                      (("hv_pearl_gate", "pt_clam", "glow_clam", "glass_sponge", "sea_pen"), (180, 220, 255), 4.4, 0.48), (("storm_rod",), (150, 200, 255), 4.4, 0.44), (("hv_great_drum",), (255, 200, 110), 5.0, 0.40)]},
}
HVAL_SHIP = {
    "shade": [{"layer": "shade_night", "strength": 0.22}],
    "particles": {"sprites": ["p_snow_rose", "p_snow_soft"], "count": 22, "size": 0.36, "fall": 18, "wind": 16, "sway": 10, "spin": 8},
    "glows": {"strength": 1.0, "kinds": [(("lamp_post",), (255, 190, 104), 5.0, 0.66), (("red_jars",), (255, 80, 70), 3.0, 0.40)]},
}
#: the Three Nights, the second T2 raid: every lamp's lit, then none of them are, and then it's all storm (30 Dec 2026)
_CRACKS = (("crack_gold", "crack_violet", "crack_red", "three_cracks"), (255, 200, 120), 4.0, 0.40)
NIGHTS_ONE = {
    "shade": [{"layer": "shade_night", "strength": 0.14}],
    "particles": {"sprites": ["p_ember"], "count": 16, "size": 0.28, "fall": -10, "wind": 3, "sway": 12, "spin": 4},
    "glows": {"strength": 1.0, "kinds": [(("kh_lantern", "crystal_torch"), (150, 200, 255), 4.6, 0.52), (("kh_brazier", "di_brazier", "fire_pit", "feast_table", "high_table"), (255, 190, 104), 4.4, 0.52), (("first_link", "ab_crucible", "di_crucible", "th_smithy"), (255, 130, 50), 5.0, 0.55), _CRACKS]},
}
NIGHTS_TWO = {
    "shade": [{"layer": "shade_night", "strength": 0.34}, {"layer": "shade_cave_vignette", "strength": 0.24}],
    "particles": {"sprites": ["p_snow_soft"], "count": 14, "size": 0.26, "fall": 8, "wind": 4, "sway": 14, "spin": 3},
    "glows": {"strength": 1.0, "kinds": [(("dw_iron_lamp",), (255, 206, 120), 5.4, 0.62), (("tn_dead_lamp", "night_tree"), (170, 130, 255), 5.0, 0.34), _CRACKS]},
}
NIGHTS_THREE = {
    "shade": [{"layer": "shade_night", "strength": 0.18}],
    "particles": {"sprites": ["p_snow_soft"], "count": 26, "size": 0.30, "fall": 26, "wind": 34, "sway": 8, "spin": 8},
    "glows": {"strength": 1.0, "kinds": [(("torn_chain", "last_step", "th_chain_link"), (140, 160, 255), 4.6, 0.36), _CRACKS]},
}
#: Longfall, the third T2 raid: four miles down, and it's still coming
LONGFALL = {
    "shade": [{"layer": "shade_night", "strength": 0.22}, {"layer": "shade_cave_vignette", "strength": 0.22}],
    "particles": {"sprites": ["p_snow_soft"], "count": 30, "size": 0.24, "fall": 9, "wind": 2, "sway": 16, "spin": 3},
    "glows": {"strength": 1.0, "kinds": [(("lf_fallen_house",), (255, 190, 100), 6.0, 0.55), (("glow_fan", "glass_sponge", "sea_pen", "dark_lightpost", "harp_stage", "giant_clam", "deep_clam"), (100, 210, 255), 4.4, 0.42), (("anemones", "black_coral", "dead_veil"), (190, 120, 255), 3.8, 0.36), (("tube_worms",), (255, 110, 130), 3.2, 0.32),
                                      (("lf_rope",), (160, 200, 255), 3.6, 0.30)]},
}
#: the Eighteen Thrones, T2's large raid: gold dust in the hall, and then whatever each of them's got for weather
def _thrones(night, sprites, n, fall, wind, *kinds):
    return {"shade": [{"layer": "shade_night", "strength": night}, {"layer": "shade_cave_vignette", "strength": 0.16}], "particles": {"sprites": sprites, "count": n, "size": 0.24, "fall": fall, "wind": wind, "sway": 8, "spin": 4},
            "glows": {"strength": 1.0, "kinds": [*kinds, (("kh_brazier", "kh_lantern", "lantern_post", "elven_lamp_post", "lantern_pillar"), (255, 200, 120), 4.6, 0.52), (("throne_marble", "eighteen_chairs", "crystal_lantern"), (255, 220, 150), 5.4, 0.30)]}}


THRONES = {
    "The Eighteen Thrones": _thrones(.14, ["p_mote_arcane"], 14, 4, 2), "The Eighteen Thrones: The Low Thrones": _thrones(.18, ["p_mote_arcane"], 14, 5, 2, (("throne_harbor", "throne_rain"), (120, 220, 230), 5.4, .34), (("throne_harvest", "th_fire_pit"), (255, 196, 100), 5.4, .40),
                                                                                                                            (("throne_mire", "toadstools"), (180, 230, 110), 4.6, .30)),
    "The Eighteen Thrones: The High Thrones": _thrones(.16, ["p_snow_soft", "p_leaf_dry"], 26, 22, 6, (("throne_storm", "lightning_spire", "lightning_rod"), (170, 150, 255), 5.4, .44), (("throne_winter",), (190, 220, 255), 5.0, .32), (("throne_wood", "th_fire_pit"), (255, 170, 90), 5.0, .32)),
    "The Eighteen Thrones: The Lit Thrones": _thrones(.08, ["p_mote_arcane"], 16, -6, 2, (("throne_forge", "crucible", "di_brazier", "th_smithy"), (255, 130, 50), 5.4, .52), (("throne_lamps",), (255, 230, 160), 9.0, .62)),
    "The Eighteen Thrones: The Last Throne": _thrones(.22, ["p_mote_arcane"], 26, 3, 2, (("throne_stars",), (170, 140, 255), 6.4, .46)),
}
#: Kongsfall: it's night at noon, and the gold does most of the lighting (Thunvald, 28 Dec 2026)
KONGSFALL = {
    "shade": [{"layer": "shade_night", "strength": 0.12}],
    "particles": {"sprites": ["p_mote_arcane"], "count": 14, "size": 0.24, "fall": 4, "wind": 3, "sway": 6, "spin": 0},
    "glows": {"strength": 1.0, "kinds": [(("ceremonial_brazier", "orb_lantern", "lamp_post"), (255, 196, 110), 4.4, 0.50), (("pavilion", "ae_house_small", "canopy_shop"), (255, 190, 120), 3.6, 0.30), (("ae_star_globe", "ae_crystal_memorial"), (130, 180, 255), 4.4, 0.46)]},
}
#: Dypnatt: it's blue, and it's quiet, and there's a bit of something always coming down (Thunvald, 27 Dec 2026)
DYPNATT = {
    "shade": [{"layer": "shade_night", "strength": 0.14}],
    "particles": {"sprites": ["p_dust_puff", "p_leaf_dry"], "count": 16, "size": 0.34, "fall": 44, "wind": 4, "sway": 14, "spin": 20},
    "glows": {"strength": 1.0, "kinds": [(("street_lamp", "box_houses", "stump_house", "th_smithy"), (255, 192, 104), 4.0, 0.52), (("slag_heap",), (255, 130, 50), 3.0, 0.40)]},
}
#: Barskog: three in the afternoon, and the snow coming straight down, and the windows (Thunvald, 27 Dec 2026)
BARSKOG = {
    "shade": [{"layer": "shade_night", "strength": 0.34}, {"layer": "shade_cave_vignette", "strength": 0.12}],
    "particles": {"sprites": ["p_snow_soft", "p_snow_soft", "p_snowflake"], "count": 34, "size": 0.40, "fall": 40, "wind": 0, "sway": 8, "spin": 8},
    "glows": {"strength": 1.0, "kinds": [(("lantern_post", "stump_house"), (255, 178, 88), 4.2, 0.62), (("th_cottage", "th_longhouse", "fire_pit", "th_smithy"), (255, 170, 84), 3.4, 0.46), (("runestone", "stone_ring", "crystal_torch"), (120, 190, 255), 2.4, 0.34)]},
}
#: Erythra: red snow, coming down in a slow beat, and now and then it stops (27 Dec 2026)
ERYTHRA = {
    "particles": {"sprites": ["p_snow_red", "p_snow_red", "p_snow_rose"], "count": 46, "size": 0.44, "fall": 62, "wind": 5, "sway": 9, "spin": 12, "beat": 3.4, "hold": (170, 9)},
    "glows": {"strength": 0.9},
}
#: Arrebol: the evening coming down, as fine as flour (27 Dec 2026)
ARREBOL = {
    "weather": [{"layer": "atm_golden_motes", "strength": 0.24, "floor": 0.12, "tile": 15, "speed": (-1, 2)}],
    "glows": {"strength": 0.9},
}
#: Nadir: night, and the light comes from underneath (27 Dec 2026)
UNDER = {
    "weather": [{"layer": "atm_golden_motes", "strength": 0.12, "floor": 0.06, "tile": 16, "speed": (0, -3)}],
    "glows": {"strength": 1.0},
}
#: Ossara: dry and bright, with a little of him blowing about in it (26 Dec 2026)
BONE = {
    "weather": [{"layer": "atm_golden_motes", "strength": 0.16, "floor": 0.08, "tile": 14, "speed": (4, -1)}],
    "glows": {"strength": 0.9},
}
#: Vespermere: always evening, with a mist coming up off the water, and the lamps lit underneath (26 Dec 2026)
DROWNED = {
    "shade": {"layer": "shade_haunted", "strength": 0.10},
    "weather": [_fog("atm_mist", 0.10)],
    "glows": {"strength": 1.0},
}
#: Underbough: light coming up out of the ground, and leaves going the wrong way (26 Dec 2026)
UPSIDE = {
    "shade": {"layer": "shade_canopy_dapple", "strength": 0.10, "tile": 12, "drift": (-0.6, -0.5)},
    "weather": [{"layer": "atm_golden_motes", "strength": 0.24, "floor": 0.12, "tile": 14, "speed": (1, -5)}],
    "glows": {"strength": 1.0},
}
#: the Slack Tide: too bright, and nothing moving (25 Dec 2026)
SLACK_TIDE = {
    "glows": {"strength": 0.9},
}
#: the Long Shadow: heat, and dust in it (25 Dec 2026)
LONG_SHADOW = {
    "glows": {"strength": 0.8},
}
#: the Wandering Wood: leaves coming down, and then snow (25 Dec 2026)
WANDERING_WOOD = {
    "shade": {"layer": "shade_canopy_dapple", "strength": 0.18, "tile": 11, "drift": (1.2, 0.3)},
    "weather": [{"layer": "atm_golden_motes", "strength": 0.3, "floor": 0.15, "tile": 16, "speed": (-2, -1)}],
    "glows": {"strength": 0.8},
    "light": {"layer": "light_autumn_rays", "strength": 0.28, "breathe": 0.12},
}
#: Under the Wave and the Standing Sea: everything's a bit green, and there's a fine spray that hangs (25 Dec 2026)
STANDING_SEA = {
    "shade": {"layer": "shade_underwater", "strength": 0.12, "tile": 13, "drift": (1.5, 0.6)},
    "weather": [{"layer": "wx_sea_spray", "strength": 0.12, "floor": 0.1, "tile": 14, "speed": (-3, 1)}],
    "glows": {"strength": 0.8},
}
#: the Wishing Well: a light from a long way up, and gold dust that never lands (25 Dec 2026)
WISHING_WELL = {
    "shade": {"layer": "shade_canopy_dapple", "strength": 0.1, "tile": 12, "drift": (0.6, 0.2)},
    "weather": [{"layer": "atm_golden_motes", "strength": 0.34, "floor": 0.2, "tile": 16, "speed": (1, -3)}],
    "glows": {"strength": 0.9},
}
#: the Glass Vale: the snow never quite settles, and there's a fire on somewhere (25 Dec 2026)
SNOW_GLOBE = {
    "weather": [{"layer": "wx_snow_light", "strength": 0.3, "floor": 0.14, "tile": 14, "speed": (4, 16)}],
    "glows": {"strength": 0.9},
}
#: the Giant's Hall: dust in the firelight, and it's indoors
MANTELPIECE = {
    "weather": [{"layer": "atm_golden_motes", "strength": 0.26, "floor": 0.14, "tile": 18, "speed": (2, -3)}],
    "glows": {"strength": 0.9},
}
#: Darkshore: a fog that hasn't lifted in three years, thin enough to play through (25 Dec 2026)
DARKSHORE = {
    "shade": {"layer": "shade_haunted", "strength": 0.12},
    "weather": [{"layer": "atm_fog_bank", "strength": 0.5, "floor": 0.12, "tile": 22, "speed": (5, 1)}, {"layer": "atm_ground_fog", "strength": 0.3, "floor": 0.14, "tile": 13, "speed": (-3, 1)}],
    "glows": {"strength": 1.0},
}
#: the Hinterlands: leaf shadow that hardly moves, because there's no wind (25 Dec 2026)
HINTERLANDS = {
    "shade": {"layer": "shade_canopy_dapple", "strength": 0.16, "tile": 13, "drift": (0.3, 0.1)},
    "weather": [{"layer": "atm_ground_fog", "strength": 0.14, "floor": 0.22, "tile": 18, "speed": (1, 0)}],
    "glows": {"strength": 0.9},
}
#: the Tallows: candlelight, and soot coming down very slowly (25 Dec 2026)
TALLOWS = {
    "shade": {"layer": "shade_night", "strength": 0.16},
    "particles": {"sprites": ["p_mote_arcane"], "count": 10, "size": 0.35, "fall": -5, "wind": 1, "sway": 8, "spin": 0},
    "glows": {"strength": 0.95, "kinds": [(("candle", "wax_tree", "temple", "tower", "inn", "stub_fence"), (255, 184, 96), 2.4, 0.3), (("vat", "smithy", "wax_pool"), (255, 140, 60), 2.0, 0.36)]},
}
#: the Hush: it's dark, and what there is to see by is what the stones give off (25 Dec 2026)
HUSH = {
    "shade": {"layer": "shade_night", "strength": 0.3},
    "weather": [{"layer": "atm_ground_fog", "strength": 0.1, "floor": 0.2, "tile": 18, "speed": (1, 0)}],
    "glows": {"strength": 0.9, "kinds": [(("glow_stalks", "lamp_lens"), (150, 200, 255), 2.8, 0.45), (("milk_pool", "mushring", "stalagmite"), (200, 220, 255), 1.6, 0.18)]},
}
ZONES["Himmelhval"] = HVAL_SHIP
ZONES.update(THRONES)
ZONES["Longfall"] = ZONES["Longfall: The Ship on Her Side"] = LONGFALL
ZONES["The Three Nights"], ZONES["The Three Nights: No Lamps Lit"], ZONES["The Three Nights: The Last of the Ground"] = NIGHTS_ONE, NIGHTS_TWO, NIGHTS_THREE
ZONES["Himmelhval: The Cutting Floor"] = HIMMELHVAL
ZONES["Himmelhval: The Red Halls"] = dict(HIMMELHVAL, shade=[{"layer": "shade_cave_vignette", "strength": 0.24}])
ZONES["Himmelhval: The Heart"] = dict(HIMMELHVAL, shade=[{"layer": "shade_cave_vignette", "strength": 0.20}])
from world.homebrew_zones import ZONES as _HOMEBREW  # noqa: E402
for _z in _HOMEBREW.values():
    for _n in _z["open"]:
        ZONES[_n] = globals()[_z["effects"] if isinstance(_z["effects"], str) else _z["effects"][_n]]
ZONES["The Winter Ground"] = {k: v for k, v in WINTERSPRING.items() if k != "events"}

KEYS = ("shade", "weather", "glows", "particles", "life", "events", "light")


def apply(zones):
    """Put each map's effects on it. `zones` is {name: tilemap}. Returns how many maps got effects."""
    n = 0
    for name, tm in zones.items():
        fx = ZONES.get(name)
        if not fx or getattr(tm, "sky", None) or any(getattr(tm, k, None) for k in KEYS):
            continue
        for k in KEYS:
            if k in fx:
                v = fx[k]
                setattr(tm, k, [dict(x) for x in v] if isinstance(v, list) else dict(v))
        n += 1
    return n
