"""Thunvald's battle backgrounds, painted (27 Dec 2026). Kyle, about the ones that had been put together out of props: "bro these are too cartoony", and then "ill make 32".

    PYTHONPATH=. python3 tools/thunvald_paintings.py sheet TB1 SHEET.png        cut one of Kyle's sheets (docs/thunvald_background_prompts.md)
    PYTHONPATH=. python3 tools/thunvald_paintings.py borrow [name ...]          make the ones that borrow another painting, in another light
"""
import sys

import numpy as np
from PIL import Image

from tools import slice_bg_grid
from tools.colorless_backgrounds import load, save

SHEETS = {
    "TB1": ("th_longfire", "th_highseat", "th_sledgeyard", "th_woodpile"),
    "TB2": ("th_roofslide", "th_midden", "th_ashheap", "th_feast"),
    "TB3": ("th_chimney", "th_boards", "th_keel", "th_edge"),
    "TB4": ("th_steppe", "th_shade", "th_boots", "th_hollow"),
    "TB5": ("th_farm", "th_barley", "th_red", "th_barn"),
    "TB6": ("th_milltown", "th_lastfall", "th_millroom", "th_flour"),
    "TB7": ("th_lane", "th_village", "th_birches", "th_hall"),
    "TB8": ("th_mounds", "th_speaking", "th_longbarrow", "th_hanging"),
    # step 2 (docs/thunvald_step2_background_prompts.md)
    "TC1": ("th_canopyfloor", "th_ropetown", "th_deepgorge", "th_drownedtemple"), "TC2": ("th_duelisle", "th_shieldcamp", "th_glasslake", "th_oathstone"), "TC3": ("th_whitedunes", "th_carversquarter", "th_sandfall", "th_insideface"),
    "TC4": ("th_stormcoast", "th_rodtown", "th_jarhouse", "th_undercloud"), "TC5": ("th_fen", "th_ironworks", "th_stilts", "th_wrongpool"),
}
#: name: (the painting it's made from, turned round, how gray 0..1, color, light)
BORROW = {
    "th_fjord": ("hb_headwaters", 0, .0, (.96, 1.0, 1.05), 1.0), "th_shingle": ("coast", 0, .1, (1.02, 1.03, 1.06), 1.05), "th_fell": ("mountain/v_cairn_ridge.png", 0, .0, (.96, 1.0, 1.02), 1.1),
    "th_pool": ("hb_sunken_queen", 1, .0, (.90, 1.05, 1.0), .95), "th_salt": ("ws_ice_cavern", 0, .92, (1.02, 1.0, .96), 1.05),
    "th_mole": ("mossy_dungeon", 0, .5, (1.25, 1.0, .74), 1.1), "th_cellar": ("keep", 0, .1, (1.08, .92, .86), .95), "th_den": ("ws_deep_dens", 0, .0, (1.0, .97, .95), .9), "th_rings": ("st_heartwood", 0, .0, (1.0, 1.0, 1.0), 1.0),
    "th_sett": ("dark_dungeon", 1, .2, (1.12, 1.0, .80), .9), "th_quarry": ("ul_excavation", 0, .82, (1.05, 1.0, .92), .95), "th_dryrace": ("mossy_dungeon", 1, .3, (.86, 1.0, 1.10), 1.05), "th_behind": ("dark_dungeon", 0, .2, (.76, 1.02, 1.12), .95),
    # out of Kyle's sheets
    "th_apron": ("th_shade", 1, .1, (.82, .88, 1.05), .8), "th_shins": ("th_boots", 1, .0, (1.06, 1.0, .92), 1.05), "th_cabbage": ("th_farm", 1, .0, (.95, 1.03, .98), 1.0), "th_furrows": ("th_farm", 0, .3, (1.0, .94, .92), .8),
    "th_gorge": ("th_milltown", 1, .0, (.96, 1.0, 1.02), .95), "th_washing": ("th_milltown", 0, .0, (1.03, 1.02, .96), 1.08), "th_wood": ("th_lane", 1, .2, (.86, .94, 1.08), .82), "th_ford": ("th_birches", 1, .1, (.80, .92, 1.15), .85), "th_still": ("th_birches", 0, .6, (.90, .96, 1.08), .75),
    "th_tingstad": ("th_mounds", 1, .0, (1.03, 1.0, .95), 1.0), "th_turned": ("th_speaking", 1, .2, (.92, .96, 1.06), .9), "th_deepgraves": ("th_mounds", 0, .15, (.94, .96, 1.04), .85),
    # Regndal
    "th_turnsround": ("ds_earth_song_falls", 1, .15, (.90, .98, 1.02), .92), "th_insidedrip": ("cb_rootmothers_hollow", 1, .30, (.98, .94, .92), .85), "th_thedry": ("cb_underhang", 1, .55, (1.10, 1.0, .88), .95),
    "th_shallows": ("th_canopyfloor", 1, .0, (.92, 1.06, .92), 1.02), "th_orchidwalk": ("th_canopyfloor", 0, .0, (1.06, 1.06, .96), 1.18),
}
PAINTED = {n for ns in SHEETS.values() for n in ns}


def borrow(name):
    src, turned, gray, tint, light = BORROW[name]
    px = np.asarray(Image.open(f"assets/backgrounds/{src}").convert("RGB"), np.float32) / 255 if "/" in src else load(src)
    if turned:
        px = px[:, ::-1]
    g = px.mean(axis=2, keepdims=True)
    save(name, np.clip((px * (1 - gray) + g * gray) * np.array(tint, np.float32) * light, 0, 1))


def main(argv):
    if argv[0] == "sheet":
        names = SHEETS[argv[1]]
        if slice_bg_grid.main([argv[2], "2", "2", *names]):
            return 1
        for n, row in BORROW.items():
            if row[0] in names:
                borrow(n)
        return 0
    for n in argv[1:] or [n for n, row in BORROW.items() if row[0] not in PAINTED]:
        borrow(n)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
