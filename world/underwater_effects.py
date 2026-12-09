"""The sea's four looks (claude/underwater_zone_brief.md, "The look"; claude/underwater_backdrop_prompts.md).

Kyle, 9 Dec 2026: "i will want aquatic effects too if possible.....like lets look how gilded canopy is done, i want that
style of depth", and "i want vibrant and gorgeous bro". Every underwater map is built like a sky map: the walkable reef
(or kelp bed, or abyssal shelf) sits over a drop, and through the drop you see the floor far below in three layers of
Kyle's art, each sliding at its own speed (ui/tilemap_renderer._draw_sky). Over all of it, the water:

  sky        the depth: sea_<tier>_far / _mid / _near, with the tier's haze (sea_<tier>_haze, added) between them
  shade      the water's colour, multiplied: a blue-green cast in the shallows going to ink in the abyss
  weather    caustics: two light webs crossing at different scales and drifts, so the light on everything ripples.
             Strong in the shallows, fading with depth, gone in the abyss
  particles  bubbles rising (a negative fall), and in the abyss glowing motes
  life       fish passing: schools in the shallows and the kelp, a big one now and then in the deep
  light      sun shafts from the surface in the shallows and the kelp; the abyss lights itself
  glows      every glowing coral, anemone and pearl lights the water round it

apply(zone, tier) puts one tier's look on a map. Maps call it from their generate_*() as the sky maps set their own.
"""

TIERS = ("shallows", "kelp", "coral", "abyss")

#: tier -> (parallax far, mid, near; layer sizes in tiles far, mid, near; haze between layers)
_DEPTH = {
    "shallows": ((0.30, 0.48, 0.66), (9, 12, 15), (0.30, 0.20)),
    "kelp":     ((0.26, 0.44, 0.64), (9, 12, 16), (0.34, 0.22)),
    "coral":    ((0.22, 0.42, 0.62), (10, 13, 16), (0.38, 0.24)),
    "abyss":    ((0.18, 0.38, 0.60), (10, 13, 17), (0.42, 0.28)),
}


def sky(tier):
    par, size, mist = _DEPTH[tier]
    haze = f"sea_{tier}_haze"
    return {"layers": [
        {"name": f"sea_{tier}_far", "tiles": size[0], "parallax": par[0], "drift": 0.0, "mist": mist[0],
         "mist_layer": haze},
        {"name": f"sea_{tier}_mid", "tiles": size[1], "parallax": par[1], "drift": 0.0, "mist": mist[1],
         "mist_layer": haze},
        {"name": f"sea_{tier}_near", "tiles": size[2], "parallax": par[2], "drift": 0.0},
    ], "sun": 0.0, "underside": 4.0}


def _caustics(strength, tile=9):
    """Two webs crossing: different sizes, drifting different ways, so where they meet the light swims."""
    return [
        {"layer": "uw_caustics_a", "strength": strength, "floor": 0.0, "tile": tile, "speed": (5, 3), "parallax": 1.0},
        {"layer": "uw_caustics_b", "strength": strength * 0.8, "floor": 0.0, "tile": tile * 1.37, "speed": (-3, 4),
         "parallax": 1.0},
    ]


_BUBBLES = {"sprites": ["p_bubble", "p_bubbles"], "size": 0.45, "fall": -26, "wind": 4, "sway": 14, "spin": 0}

#: the abyss's own light: glowing coral, anemones and pearls light the black water round them
ABYSS_GLOWS = [
    (("glow_coral", "coral_cluster", "glow_anemone"), (60, 230, 255), 2.8, 0.55),
    (("anemone",), (255, 80, 210), 2.4, 0.5),
    (("clam", "pearl"), (170, 150, 255), 2.2, 0.45),
]

LOOKS = {
    # sunlit turquoise, the light rippling over everything, bubbles, schools of bright fish
    "shallows": {
        "shade": {"layer": "shade_underwater", "strength": 0.10},
        "weather": _caustics(0.30),
        "particles": dict(_BUBBLES, count=9),
        "life": {"flyers": ["life_fish_school", "life_fish"], "size": 1.3, "speed": 46.0, "every": (6, 14)},
        "light": {"layer": "light_jungle_shafts", "strength": 0.26, "breathe": 0.16},
        "glows": {"strength": 0.6},
    },
    # green-gold, the sun coming down in shafts between the fronds, caustics broken up by the canopy
    "kelp": {
        "shade": {"layer": "shade_underwater", "strength": 0.16},
        "weather": _caustics(0.18, tile=11),
        "particles": dict(_BUBBLES, count=7),
        "life": {"flyers": ["life_fish_school", "life_fish"], "size": 1.3, "speed": 40.0, "every": (8, 18)},
        "light": {"layer": "light_golden_canopy", "strength": 0.24, "breathe": 0.18},
        "glows": {"strength": 0.65},
    },
    # sapphire, the sun far above: faint caustics, the first glows, a big fish now and then
    "coral": {
        "shade": [{"layer": "shade_underwater", "strength": 0.22}, {"layer": "shade_night", "strength": 0.06}],
        "weather": _caustics(0.10, tile=13),
        "particles": dict(_BUBBLES, count=6),
        "life": {"flyers": ["life_fish", "life_fish_big"], "size": 1.4, "speed": 34.0, "every": (10, 22)},
        "light": {"layer": "light_crystal_cave", "strength": 0.14, "breathe": 0.12},
        "glows": {"strength": 0.8, "kinds": ABYSS_GLOWS},
    },
    # black velvet lit by its own life: no sun, no caustics, glowing motes and a few bubbles, the glows doing the work
    "abyss": {
        "shade": [{"layer": "shade_underwater", "strength": 0.20}, {"layer": "shade_night", "strength": 0.22}],
        "weather": [],
        "particles": {"sprites": ["p_wisp_light", "p_mote_arcane", "p_bubble"], "size": 0.4, "count": 12,
                      "fall": -8, "wind": 3, "sway": 18, "spin": 0},
        "life": {"flyers": ["life_fish_big"], "size": 1.5, "speed": 26.0, "every": (16, 34)},
        "light": {"layer": "light_arcane_shimmer", "strength": 0.12, "breathe": 0.2},
        "glows": {"strength": 0.95, "kinds": ABYSS_GLOWS},
    },
}


def apply(zone, tier):
    """Put one tier's whole look on a map: its depth below and its water over everything."""
    zone.sky = sky(tier)
    for k, v in LOOKS[tier].items():
        setattr(zone, k, v)
    zone.underwater = tier
    return zone
