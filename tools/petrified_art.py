#!/usr/bin/env python3
"""The Petrified Sea's art (docs/petrified_sea_brief.md): what we already had of the sea, turned to stone. Every kind of thing's gone to its own kind of stone, so you can tell them apart from a long way off:
the water's malachite and lapis, the foam's white quartz, the kelp's serpentine, the coral's rose quartz and carnelian and amber, and the ships and the whales are a warm grey.

    python3 tools/petrified_art.py
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/tiles/petrified"
#: a stone: what its shadows, its middle and its light are (0-255)
MALACHITE, LAPIS, QUARTZ = ((4, 40, 42), (26, 128, 112), (190, 240, 214)), ((10, 22, 66), (40, 92, 176), (196, 222, 250)), ((96, 116, 136), (206, 218, 226), (255, 255, 255))
SERPENTINE, ROSE, CARNELIAN = ((14, 38, 24), (72, 126, 74), (206, 232, 160)), ((86, 26, 58), (222, 122, 150), (255, 226, 226)), ((82, 18, 10), (214, 84, 44), (255, 214, 160))
AMBER, AMETHYST, HULL = ((74, 34, 6), (222, 146, 36), (255, 238, 170)), ((42, 18, 74), (138, 88, 190), (236, 214, 255)), ((38, 36, 40), (128, 122, 116), (232, 224, 208))
JET = ((4, 5, 12), (34, 38, 58), (150, 166, 200))


def _ramp(g, stone):
    out = np.zeros(g.shape + (3,), np.float32)
    for c in range(3):
        out[..., c] = np.interp(g, (0.02, 0.45, 0.95), [s[c] for s in stone])
    return out


def turn(im, stone, keep=0.18, gain=1.0, foot=None, line=0.0):
    """Its light and shade through a stone's three colors, with a little of what it was. foot: only the bottom of it's turned (up to that much of its height). line: how strong the bands in the stone are."""
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    px, al = a[..., :3], a[..., 3]
    g = px @ np.array([.3, .59, .11], np.float32) / 255
    lit = g[al > 40]
    if lit.size:
        lo, hi = np.percentile(lit, (3, 97))
        g = np.clip((g - lo) / max(hi - lo, .08), 0, 1) * .92 + .04
    y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
    y, x = y / a.shape[0], x / a.shape[1]
    if line:
        g = np.clip(g + line * np.sin((y * 9 + x * 3 + .35 * np.sin(x * 7)) * 6.283), 0, 1)
    new = (_ramp(g, stone) * (1 - keep) + px * keep) * gain
    if foot:
        m = np.clip((y - (1 - foot) + .05 * np.sin(x * 19)) * 9, 0, 1)[..., None]
        new = px * (1 - m) + new * m
    return Image.fromarray(np.dstack([np.clip(new, 0, 255), al]).astype(np.uint8), "RGBA")


T = "assets/tiles/"
SEA, CO, AZ, DS, CS, SP = T + "sea/props/", T + "coastal_props/", T + "azshara/props/", T + "desolace/props/", T + "caelora/props/", T + "ship_props/"
#: name: (picture, stone, how much is left of what it was, foot)
PROPS = {
    "kelp": ("sea_kelp_clump", SERPENTINE, .2, None), "bladders": ("kf_gas_bladders", SERPENTINE, .3, None), "holdfast": ("kf_holdfast", SERPENTINE, .15, None),
    "fan_rose": ("sea_sea_fan", ROSE, .2, None), "fan_amethyst": ("ab_glow_fan", AMETHYST, .25, None), "tubes_carnelian": ("sea_tube_sponges", CARNELIAN, .25, None), "barrel_amber": ("dc_barrel_sponge", AMBER, .15, None), "pillars_rose": ("dc_pillar_coral", ROSE, .1, None),
    "brain_ring": ("dc_brain_coral_ring", AMBER, .12, None), "tree_jet": ("dc_black_coral_tree", JET, .1, None), "cluster_white": ("dc_bleached_cluster", QUARTZ, .05, None), "cluster_mixed": ("az_coral_cluster", CARNELIAN, .45, None), "glass_blue": ("ab_glass_sponge", LAPIS, .2, None),
    "worms": ("ab_tube_worms", ROSE, .4, None), "coral_arch": ("az_coral_arch", CARNELIAN, .3, None), "outcrop": ("coral_reef_outcrop", AMETHYST, .4, None), "reef_rock": ("sea_barnacle_rock", ROSE, .3, None),
    "clam": ("az_giant_clam", QUARTZ, .3, None), "stack": ("sea_stack_spire", MALACHITE, .12, None), "claw_arch": ("crab_claw_arch", HULL, .3, None), "splash": ("cs_crystal_burst", QUARTZ, .12, None), "splash_green": ("cs_crystal_burst", MALACHITE, .1, None),
    "ribs": ("ds_kodo_ribcage", HULL, .12, None), "spine": ("ds_kodo_spine", HULL, .12, None), "skull": ("ds_kodo_skull_giant", HULL, .12, None),
    "galleon": ("bloodsail_galleon", HULL, .08, None), "raider": ("bloodsail_raider", MALACHITE, .1, .42), "ship_human": ("boat_human", MALACHITE, .1, .36), "ship_orc": ("boat_orc", LAPIS, .1, .36), "ship_troll": ("boat_troll", MALACHITE, .1, .36), "ship_undead": ("boat_undead", LAPIS, .1, .36),
    "ship_elf": ("boat_nightelf", HULL, .15, None), "wreck_prow": ("az_wreck_prow", MALACHITE, .12, .3), "canoe": ("outrigger_canoe", MALACHITE, .1, .4), "rowboat": ("rowboat_wreck", LAPIS, .12, .5), "figurehead": ("ab_figurehead", HULL, .15, None), "statue": ("az_barnacle_statue", MALACHITE, .1, None),
    "obelisk": ("az_drowned_obelisk", LAPIS, .3, None), "spire": ("az_drowned_spire", MALACHITE, .3, .35), "buoy": ("pw_dive_buoy", MALACHITE, .1, .3), "posts": ("mooring_posts", MALACHITE, .1, .35),
}
#: ground: name: (the water it was, the stone it's got to look like, ramp, how much of the marble's veins show, how bright)
GROUND = {
    "swell": ("az_sea_deep", "az_marble_road", MALACHITE, .45, 1.0), "trough": ("mg_lake_mid", "az_marble_road", LAPIS, .4, 1.0), "shallow": ("az_sea_shallow", "az_wet_marble", MALACHITE, .4, 1.2), "foam": ("az_storm_surf", "az_marble_road", QUARTZ, .4, 1.0), "surf": ("az_storm_surf", "az_wet_marble", MALACHITE, .3, 1.1),
    "deep": ("cl_mere_deep", "az_marble_road", JET, .4, 1.1), "crest": ("mg_lake_ripple", "az_marble_road", LAPIS, .3, 1.15), "coral_rose": ("dc_bleached_coral", "az_coral_stone", ROSE, .3, 1.0), "coral_red": ("sea_reef_rock", "az_coral_stone", CARNELIAN, .2, 1.0), "coral_amber": ("dc_bleached_coral", "az_marble_road", AMBER, .2, 1.0),
    "kelp_floor": ("kf_canopy_fronds", "az_marble_road", SERPENTINE, .3, .95), "wall": ("cl_glacier_wall", "az_marble_road", MALACHITE, .2, .9), "wall_deep": ("cl_glacier_wall", "az_marble_road", LAPIS, .2, .75), "wall_jet": ("cl_glacier_wall", "az_marble_road", JET, .2, .9), "whale": ("cl_glacier_ice", "az_marble_road", HULL, .3, 1.05), "chippings": ("az_scree", "az_marble_road", MALACHITE, .2, 1.1),
}
C = "assets/creatures/"
#: creature: (from, stone, how much of it's left)
CREATURES = {
    "fin": ("coral_reef_shark", MALACHITE, .15), "hammer": ("coral_old_hammerhead", LAPIS, .15), "gurnard": ("coral_ledge_lionfish", CARNELIAN, .3), "ray": ("sea_seagrass_ray", MALACHITE, .15), "crab": ("sea_spur_crab", HULL, .25), "eel": ("sea_reef_moray", SERPENTINE, .2), "jelly": ("sea_lagoon_jelly", QUARTZ, .2),
    "polyp": ("coral_pallid_polyp", ROSE, .2), "octopus": ("coral_garden_octopus", CARNELIAN, .25), "turtle": ("turtle_snapping", MALACHITE, .15), "gull": ("cs_stormcrest_gull", QUARTZ, .3), "breaker": ("cv_boss_last_wave", MALACHITE, .15), "sailor": ("drowned_sailor_1", HULL, .15),
    "krait": ("coral_banded_sea_krait", JET, .2), "lantern": ("abyss_abyssal_lanternfish", JET, .4), "gulper": ("abyss_gulper_eel", JET, .3), "hagfish": ("abyss_trench_hagfish", HULL, .3), "diver": ("abyss_the_hollow_diver", MALACHITE, .35),
    "rare_ray": ("sea_rare_old_goldenwing", AMBER, .3), "rare_crab": ("sea_rare_the_brass_widow", AMETHYST, .3), "rare_shark": ("lev_ghost_shark", QUARTZ, .2),
    "boss_grouper": ("coral_wall_grouper", MALACHITE, .2), "boss_urchin": ("sea_rare_the_duchess_of_spines", LAPIS, .25), "boss_anchor": ("cs_anchor_golem", HULL, .25), "boss_lamp": ("sea_rare_the_long_lantern", JET, .45),
    "boss_whirl": ("cv_boss_last_wave", LAPIS, .15), "boss_tide": ("elemental_water", MALACHITE, .1), "boss_moon": ("sk_cloud_jelly", QUARTZ, .15),
}


def find(n):
    for f in sorted((ROOT / T).glob(f"*/*/{n}.png")) + sorted((ROOT / T).glob(f"*/{n}.png")):
        if "baked" not in str(f):
            return f
    raise SystemExit(f"no picture called {n}")


def ground(water, rock, stone, veins, gain, size=256):
    w = np.asarray(Image.open(find(water)).convert("L").resize((size, size)), np.float32) / 255
    r = np.asarray(Image.open(find(rock)).convert("L").resize((size, size)), np.float32) / 255
    w, r = (w - w.min()) / (np.ptp(w) + 1e-6), (r - r.mean()) / (r.std() + 1e-6)
    g = np.clip(w * .82 + .12 + r * .16 * veins * 2, 0, 1)
    return Image.fromarray(np.clip(_ramp(g, stone) * gain, 0, 255).astype(np.uint8), "RGB")


def main():
    for d in ("props", "ground"):
        (OUT / d).mkdir(parents=True, exist_ok=True)
    for n, (src, stone, keep, foot) in PROPS.items():
        turn(Image.open(find(src)), stone, keep, foot=foot, line=.05).save(OUT / "props" / f"pt_{n}.png")
    for n, row in GROUND.items():
        ground(*row).save(OUT / "ground" / f"pt_{n}.png")
    for n, (src, stone, keep) in CREATURES.items():
        im = Image.open(ROOT / C / f"{src}.png").convert("RGBA")
        (turn(im, stone, keep, line=.04) if stone else im).save(ROOT / C / f"pt_{n}.png")
    for n, (src, stone, keep, foot) in {"hull": ("az_wreck_prow", MALACHITE, .1, .35), "pocket": ("dc_brain_coral_ring", SERPENTINE, .3, None), "swim": ("az_coral_arch", ROSE, .3, None), "shaft": ("DOOR", LAPIS, .35, .4)}.items():
        f = ROOT / "assets/tiles/cave_entrances/ent_collapsed_mine.png" if src == "DOOR" else find(src)
        turn(Image.open(f), stone, keep, foot=foot).save(ROOT / f"assets/tiles/cave_entrances/ent_pt_{n}.png")
    print(len(PROPS), "props,", len(GROUND), "grounds,", len(CREATURES), "creatures")


if __name__ == "__main__":
    main()
