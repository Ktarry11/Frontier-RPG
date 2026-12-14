"""The sea's four looks (claude/underwater_zone_brief.md, "The look"; claude/underwater_backdrop_prompts.md).

Kyle, 9 Dec 2026: "i will want aquatic effects too if possible.....like lets look how gilded canopy is done, i want that
style of depth", and "i want vibrant and gorgeous bro". Every underwater map is built like a sky map: the walkable reef
(or kelp bed, or abyssal shelf) sits over a drop, and through the drop you see the floor far below in three layers of
Kyle's art, each sliding at its own speed (ui/tilemap_renderer._draw_sky). Over all of it, the water:

  sky        the depth: sea_<tier>_far / _mid / _near, with the tier's haze (sea_<tier>_haze, added) between them
  shade      the water's colour, multiplied: shade_underwater's teal, and shade_water_depth, pale aqua where you are
             deepening to blue at the screen's edges the way visibility falls off. Both harder with every tier (Kyle:
             "obviously it gets 'more' underwater as it goes down"): sunlit in the shallows, ink in the abyss
  weather    caustics: two light webs crossing at different scales and drifts, so the light on everything ripples.
             Strong in the shallows, fading with depth, gone in the abyss
  particles  bubbles rising (a negative fall), and in the abyss glowing motes
  overhead   now and then something passes over and the view darkens (Kyle, 10 Dec 2026), bigger every tier: small
             fish and schools in the Shallows, rays, turtles and the far-off Coil in the Kelp, the Pale Shark in the
             Coral, and in the Abyss the angler and the trench ghost blotting out the glow (no sun to cast a shadow).
             Any heading, crossing near the middle of the view. Rarer the deeper you go (Kyle: "don't spam the shadows
             deeper down"): the Shallows' fish every half-minute or so, the Abyss's once in four to eight minutes.
  life       fish passing: schools in the shallows and the kelp, a big one now and then in the deep
  light      sun shafts from the surface (light_underwater_rays) in the shallows and the kelp; the abyss lights itself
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


def _plankton(strength, tile=12):
    """Specks hanging in the water, drifting slowly up and across: the water has something in it."""
    return {"layer": "uw_plankton", "strength": strength, "floor": 0.0, "tile": tile, "speed": (3, -5),
            "parallax": 1.0}


#: Kyle, 9 Dec 2026: "dont overdo it though with big moving things". Life picks one passer-by at random each time, so
#: small fish fill the list and the tier's one big visitor (a turtle, a jellyfish, a manta) is one name among six: a
#: rare sight, not a parade.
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
        "shade": [{"layer": "shade_underwater", "strength": 0.16}, {"layer": "shade_water_depth", "strength": 0.26}],
        "weather": _caustics(0.30) + [_plankton(0.16)],
        "particles": dict(_BUBBLES, count=9),
        "life": {"flyers": ["life_fish_school"] * 3 + ["life_fish"] * 2 + ["life_sea_turtle"], "size": 1.3,
                 "speed": 40.0, "every": (8, 18)},
        "light": {"layer": "light_underwater_rays", "strength": 0.24, "breathe": 0.16},
        "glows": {"strength": 0.6},
        # small and often: a fish or a little school crossing the sun, crisp, the light barely dipping
        "overhead": {"shapes": [["shadow_sea_fish", 0.22], ["shadow_sea_school", 0.38]], "every": (25, 55),
                     "first": (8, 25), "dur": (4, 7), "alpha": 0.5, "dim": 0.03},
    },
    # green-gold, the sun coming down in shafts between the fronds, caustics broken up by the canopy
    "kelp": {
        "shade": [{"layer": "shade_underwater", "strength": 0.40}, {"layer": "shade_water_depth", "strength": 0.45}],
        "weather": _caustics(0.18, tile=11) + [_plankton(0.18)],
        "particles": dict(_BUBBLES, count=7),
        "life": {"flyers": ["life_fish_school"] * 3 + ["life_fish"] * 2 + ["life_sea_turtle"], "size": 1.3,
                 "speed": 36.0, "every": (10, 20)},
        "light": {"layer": "light_underwater_rays", "strength": 0.2, "breathe": 0.18},
        "glows": {"strength": 0.65},
        # medium: a ray or a turtle over the canopy, and now and then the Coil, at half her size, far above
        "overhead": {"shapes": [["shadow_sea_ray", 0.55], ["shadow_sea_ray", 0.6], ["shadow_sea_turtle", 0.5],
                                ["shadow_sea_turtle", 0.55], ["shadow_sea_serpent", 0.8]],
                     "every": (90, 180), "first": (40, 100), "dur": (7, 10), "alpha": 0.58, "dim": 0.08},
    },
    # sapphire, the sun far above: faint caustics, the first glows, a big fish now and then
    "coral": {
        "shade": [{"layer": "shade_underwater", "strength": 0.50}, {"layer": "shade_water_depth", "strength": 0.60},
                  {"layer": "shade_night", "strength": 0.10}],
        "weather": _caustics(0.10, tile=13) + [_plankton(0.2, tile=13)],
        "particles": dict(_BUBBLES, count=6),
        "life": {"flyers": ["life_fish"] * 3 + ["life_fish_school"] * 2 + ["life_manta"], "size": 1.4,
                 "speed": 30.0, "every": (12, 24)},
        "light": {"layer": "light_crystal_cave", "strength": 0.14, "breathe": 0.12},
        "glows": {"strength": 0.8, "kinds": ABYSS_GLOWS},
        # big: the Pale Shark, the width of the view
        "overhead": {"shapes": ["shadow_sea_shark"], "every": (180, 360), "first": (60, 150), "dur": (9, 13), "size": 1.15,
                     "alpha": 0.66, "dim": 0.2},
    },
    # black velvet lit by its own life: no sun, no caustics, glowing motes and a few bubbles, the glows doing the work
    "abyss": {
        "shade": [{"layer": "shade_underwater", "strength": 0.45}, {"layer": "shade_water_depth", "strength": 0.72},
                  {"layer": "shade_night", "strength": 0.30}],
        "weather": [{"layer": "uw_bio_motes", "strength": 0.22, "floor": 0.0, "tile": 14, "speed": (2, -3),
                     "parallax": 1.0}],
        "particles": {"sprites": ["p_wisp_light", "p_bubble"], "size": 0.4, "count": 8,
                      "fall": -8, "wind": 3, "sway": 18, "spin": 0},
        "life": {"flyers": ["life_fish_big"] * 5 + ["life_jellyfish"], "size": 1.4, "speed": 22.0,
                 "every": (18, 36)},
        "light": {"layer": "light_arcane_shimmer", "strength": 0.12, "breathe": 0.2},
        "glows": {"strength": 0.95, "kinds": ABYSS_GLOWS},
        # the biggest, and there's no sun down here: nothing casts a shadow, so it's the glow that goes out as something
        # vast passes in front of it, the motes and the coral lights blotted out in its shape (drawn over the glows)
        "overhead": {"shapes": ["shadow_sea_angler", "shadow_sea_ghost"], "every": (240, 480), "first": (90, 200),
                     "dur": (12, 16),
                     "size": 1.6, "alpha": 0.85, "dim": 0.28},
    },
}


#: THE SUNLESS CALL's two looks at the bottom of the vortex (tools/handbuilt_sunless_call.py). Kyle, 13 Dec 2026: "One
#: thing I'd strongly preserve is the change in atmosphere between the naga summoning chamber and Tethys's domain."
#: Both sit on the abyss's depth art; what changes is the water.
#:   temple   the naga's: the abyss, but lived in. Their braziers burn warm, their pearls glow, the water still moves
#:            and fish still come by. It looks like a place someone built and keeps.
#:   sunless  his: nothing alive and nothing lit. No fish, no bubbles, nothing passing over. The few motes there are
#:            sink instead of rising, pressed down by the weight of the water, and the only light is a cold one
#:            round the black stone. The quiet is the point.
NAGA_GLOWS = [
    (("brazier", "drum", "standard"), (255, 150, 70), 2.8, 0.6),
    (("pearl", "reliquary", "crown_mould"), (150, 230, 255), 2.4, 0.55),
    (("altar", "idol"), (90, 255, 200), 2.2, 0.45),
]
SUNLESS_GLOWS = [
    (("black_column", "vault_stone", "summoning_circle"), (90, 110, 170), 2.0, 0.28),
]
LOOKS["temple"] = dict(
    LOOKS["abyss"],
    shade=[{"layer": "shade_underwater", "strength": 0.42}, {"layer": "shade_water_depth", "strength": 0.62},
           {"layer": "shade_night", "strength": 0.22}],
    particles={"sprites": ["p_bubble", "p_bubbles", "p_wisp_light"], "size": 0.42, "count": 9,
               "fall": -18, "wind": 4, "sway": 16, "spin": 0},
    life={"flyers": ["life_fish"] * 3 + ["life_fish_big"] * 2 + ["life_jellyfish"], "size": 1.3, "speed": 26.0,
          "every": (14, 28)},
    light={"layer": "light_crystal_cave", "strength": 0.14, "breathe": 0.22},
    glows={"strength": 1.0, "kinds": NAGA_GLOWS + ABYSS_GLOWS},
)
LOOKS["sunless"] = {
    "shade": [{"layer": "shade_underwater", "strength": 0.20}, {"layer": "shade_water_depth", "strength": 0.95},
              {"layer": "shade_night", "strength": 0.85}, {"layer": "shade_haunted", "strength": 0.30}],
    "weather": [{"layer": "uw_bio_motes", "strength": 0.08, "floor": 0.0, "tile": 16, "speed": (0, 2),
                 "parallax": 1.0}],
    "particles": {"sprites": ["p_wisp_light"], "size": 0.32, "count": 4, "fall": 5, "wind": 0, "sway": 3,
                  "spin": 0},
    "life": None,
    "light": None,
    "glows": {"strength": 0.5, "kinds": SUNLESS_GLOWS},
    "overhead": None,
}
#: which depth art a look sits on
SKY_OF = {"temple": "abyss", "sunless": "abyss"}


def apply(zone, tier):
    """Put one tier's whole look on a map: its depth below and its water over everything."""
    zone.sky = sky(SKY_OF.get(tier, tier))
    for k, v in LOOKS[tier].items():
        setattr(zone, k, v)
    zone.underwater = tier
    return zone
