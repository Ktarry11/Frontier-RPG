#!/usr/bin/env python3
"""The Colorless Country's art (docs/colorless_country_brief.md): props, creatures and doors that we already had, each in grey or in one color that's too bright.

    python3 tools/colorless_art.py

A name starts with what's left in it: cc_ (nothing), cr_ (red), cy_ (yellow), cb_ (blue). Nothing here was painted for the zone; Kyle, 26 Dec 2026: "we don't need that many more props or tiles or
sprites except main bosses as we have so many different options already".
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
OUT = ROOT / "assets/tiles/colorless/props"
MG, CS, FE = "assets/tiles/moonglade/props/mg_", "assets/tiles/caelora/props/cs_", "assets/tiles/feralas/props/fe_"
GREY = {**{n: MG + n for n in ("ancient_oak", "blossom_tree", "silver_birch", "willow", "pine", "twisted_tree", "fern", "flower_hedge", "gold_flowers", "lupins", "mossy_log", "rock_outcrop", "shore_boulders", "bramble", "sapling", "reed_bed", "moonstone", "elven_pillar")},
        **{n: CS + n for n in ("stone_ring", "scarecrow", "haystack", "hay_cart", "overturned_cart", "cottage_ruin", "farm_wall", "farm_gate", "wheat_stook", "sky_wheat", "washing_line", "split_outcrop", "scorched_tree", "waymarker", "bird_nest", "empty_basin", "tiered_fountain", "flower_arch")}}
#: what it was -> (the hue it's all turned to, in degrees, how much color, how bright)
ONE = {
    "cr_blossom_tree": (MG + "blossom_tree", 352, 1.5, 0.95), "cr_oak": (MG + "ancient_oak", 356, 1.7, 0.98), "cr_hedge": (MG + "flower_hedge", 350, 1.6, 1.0), "cr_lupins": (MG + "lupins", 355, 1.2, 1.0), "cr_fern": (MG + "fern", 2, 1.2, 0.95), "cr_ring": (CS + "stone_ring", 5, 1.1, 1.0), "cr_vat": (CS + "pool_rim", 354, 1.5, 0.92),
    "cy_great_tree": (CS + "great_tree", 48, 1.15, 1.05), "cy_birch": (MG + "silver_birch", 50, 5.0, 1.0), "cy_flowers": (MG + "gold_flowers", 52, 1.2, 1.05), "cy_lupins": (MG + "lupins", 50, 1.1, 1.15), "cy_ring": (CS + "stone_ring", 46, 1.6, 1.05), "cy_vat": (CS + "pool_rim", 48, 1.5, 1.05), "cy_wheat": (CS + "sky_wheat", 50, 1.2, 1.05),
    "cb_violet_tree": (MG + "violet_tree", 218, 1.3, 1.0), "cb_willow": (MG + "willow", 212, 2.6, 0.95), "cb_lupins": (MG + "lupins", 220, 1.25, 1.0), "cb_hedge": (MG + "flower_hedge", 215, 1.6, 0.95), "cb_ring": (CS + "stone_ring", 214, 1.6, 0.95), "cb_vat": (CS + "pool_rim", 218, 1.6, 0.85), "cb_reeds": (MG + "reed_bed", 212, 1.3, 0.95),
}
C = "assets/creatures/"
#: creature: (from, hue or None to leave it, how much color, how bright)
CREATURES = {
    "paled_stag": ("stag", None, 0.06, 1.35), "washed_wolf": ("ps_dire_wolf", None, 0.05, 1.2), "grey_owl": ("cs_canopy_owl", None, 0.05, 1.15), "chalk_hare": ("sk_sky_hare", None, 0.1, 1.25), "flint_back": ("golem_stone_2", None, 0.12, 1.45),
    "madder_root": ("treant_1", 355, 1.8, 0.95), "red_picker": ("cs_salvage_bandit", 354, 1.4, 0.9), "weld_bee": ("cs_honeywing_wasp", 50, 1.4, 1.1), "straw_man": ("scarecrow_golem", 47, 1.5, 1.2), "woad_raider": ("cs_rogue_scholar", 215, 1.4, 0.9), "blue_heron": ("ps_reed_heron", 214, 3.6, 0.9),
    "runoff": ("st_sap_ooze", "rainbow", 1.3, 1.0), "drowned_dyer": ("ps_forsaken_fisherwoman", "rainbow", 0.9, 0.95), "nobody": ("wraith_pale", None, 0.04, 1.7), "blank_page": ("cs_page_golem", None, 0.05, 1.35),
    "rare_stag": ("cw_rare_emperor_stag", "rainbow", 1.2, 1.05), "rare_moth": ("wt_leafwing_moth", None, 0.03, 1.5), "rare_rook": ("cv_fever_bird", 280, 1.6, 1.0),
    "vat_hand": ("cv_festival_cook", None, 0.12, 1.1), "bleached_guard": ("cv_palace_guard", None, 0.05, 1.3), "lint": ("cs_vapour_wraith", None, 0.05, 1.15), "loom_spider": ("cs_silk_weaver", None, 0.08, 1.3),
    "boss_red_vat": ("st_sap_ooze", 354, 1.4, 0.85), "boss_mordant": ("ooze_acid_1", 50, 1.7, 1.15), "boss_orrin": ("md_boss_stair_keeper", 216, 3.0, 1.1), "boss_vell": ("cv_court_lady", None, 0.05, 1.5), "boss_cloth": ("cw_gilded_peafowl", "rainbow", 1.35, 1.08), "boss_moth": ("cs_wither_moth", None, 0.05, 1.45),
    "boss_hare": ("sk_sky_hare", None, 0.02, 1.5), "boss_ochre": ("cv_clay_beast", 28, 1.5, 1.05), "ochre_digger": ("cv_clay_beast", 38, 1.2, 0.85), "warren_hare": ("cs_meadow_hare", None, 0.06, 1.05),
    "boss_fuller": ("golem_stone_4", None, 0.04, 1.7), "boss_linen": ("cs_boss_archmagister_solenne", None, 0.02, 1.15), "fuller_hand": ("ps_forsaken_fisherwoman", None, 0.04, 1.45),
}


CG, MGG, RRG = "assets/tiles/caelora/ground/cs_", "assets/tiles/moonglade/ground/mg_", "assets/tiles/round_road/ground/rr_"
#: ground for the insides (tools/cave_kit.py takes a picture and how bright): the outside's is tinted as it's baked (tools/colorless_kit.py)
GROUND = {
    "grey_boards": (RRG + "floorboards", None, 0.03, 1.1), "grey_flags": (CG + "cellar_flags", None, 0.03, 1.2), "grey_earth": (MGG + "footpath", None, 0.03, 1.2), "chalk": (MGG + "sand", None, 0.03, 1.5), "chalk_wall": (MGG + "cliff_wall", None, 0.03, 1.5), "grey_wall": (CG + "wall_cellar", None, 0.03, 1.1), "linen": (RRG + "matting", None, 0.03, 1.5),
    "red_flags": (CG + "cellar_flags", (1.7, 0.3, 0.3), 0, 1.0), "yellow_flags": (CG + "cellar_flags", (1.75, 1.35, 0.25), 0, 1.0), "blue_flags": (CG + "cellar_flags", (0.35, 0.65, 1.75), 0, 1.0), "dust": (MGG + "sand", None, 0.03, 0.85), "red_dye": (MGG + "lake_ripple", 356, 1.5, 1.0), "yellow_dye": (MGG + "lake_ripple", 50, 1.4, 1.5), "blue_dye": (MGG + "lake_ripple", 220, 1.4, 1.0), "every_color": (CG + "patchwork_rugs", None, 1.25, 1.05),
    "ochre": (MGG + "sand", 28, 1.9, 1.05), "ochre_deep": (MGG + "scree", 18, 3.2, 0.9), "ochre_wall": (MGG + "cliff_wall", 24, 2.6, 1.0),
}


def one(im, hue, sat, val):
    a = np.asarray(im.convert("RGBA"))
    h = np.asarray(Image.fromarray(a[..., :3]).convert("HSV")).astype(np.int32)
    if hue == "rainbow":                                 # the three dyes, running into each other: red, then yellow, then blue
        y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]]
        k = y / a.shape[0] * 0.85 + x / a.shape[1] * 0.3 + 0.03 * np.sin(x / 6.0) - 0.05
        h[..., 0] = np.interp(k, (0.0, 0.26, 0.40, 0.54, 0.68, 0.82, 1.1), (250, 256, 272, 291, 300, 408, 420)).astype(int) % 256
        h[..., 1] = np.clip(h[..., 1] * 0.55 + 75, 0, 235)
    elif hue is not None and not isinstance(hue, tuple):        # everything towards the one hue, a little either side of it so that it isn't flat
        off = ((h[..., 0] - np.median(h[..., 0][a[..., 3] > 60]) + 128) % 256 - 128) * 0.12
        h[..., 0] = (round(hue * 256 / 360) + off).astype(int) % 256
    if isinstance(hue, tuple):                           # a dye: what's light and dark in it, and nothing else, through the one color
        g = np.asarray(im.convert("L")).astype(float)[..., None] / 255 * val
        return Image.fromarray(np.dstack([(np.clip(g * np.array(hue), 0, 1) * 255).astype(np.uint8), a[..., 3]]), "RGBA")
    h[..., 1], h[..., 2] = np.clip(h[..., 1] * sat, 0, 255), np.clip(255 * (1 - (1 - h[..., 2] / 255.0) ** val), 0, 255) if val > 1 else h[..., 2] * val
    return Image.fromarray(np.dstack([np.asarray(Image.fromarray(h.astype(np.uint8), "HSV").convert("RGB")), a[..., 3]]), "RGBA")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for n, src in GREY.items():
        one(Image.open(ROOT / f"{src}.png"), None, 0.05, 1.12).save(OUT / f"cc_{n}.png")
    for n, (src, hue, sat, val) in ONE.items():
        one(Image.open(ROOT / f"{src}.png"), hue, sat, val).save(OUT / f"{n}.png")
    for n, (src, hue, sat, val) in CREATURES.items():
        one(Image.open(ROOT / C / f"{src}.png"), hue, sat, val).save(ROOT / C / f"cc_{n}.png")
    (OUT.parent / "ground").mkdir(exist_ok=True)
    for n, (src, hue, sat, val) in GROUND.items():
        one(Image.open(ROOT / f"{src}.png"), hue, sat, val).convert("RGB").save(OUT.parent / "ground" / f"cc_{n}.png")
    for n, src in {"arch": "assets/tiles/caelora/props/cs_flower_arch", "vat_house": "assets/buildings/bd_seized_watermill", "warren": "assets/tiles/caelora/props/cs_gnawer_burrow", "pit": "assets/tiles/cave_entrances/ent_collapsed_mine"}.items():
        one(Image.open(ROOT / f"{src}.png"), *((30, 1.3, 1.1) if n == "pit" else (None, 0.05, 1.15))).save(ROOT / f"assets/tiles/cave_entrances/ent_cc_{n}.png")
    print(len(GREY) + len(ONE), "props,", len(CREATURES), "creatures")


if __name__ == "__main__":
    main()
