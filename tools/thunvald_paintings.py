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
    # Holmgang
    "th_sworn": ("dark_dungeon", 1, .45, (.84, .94, 1.14), .92), "th_shieldcellar": ("keep", 1, .15, (1.04, .96, .92), 1.05), "th_reedisles": ("th_duelisle", 1, .45, (.94, 1.0, 1.06), .95), "th_nearshore": ("th_shieldcamp", 1, .05, (1.05, 1.02, .95), 1.08),
    # Stenmel
    "th_avenue": ("th_whitedunes", 1, .10, (1.04, 1.0, .94), 1.0), "th_blankfield": ("th_whitedunes", 0, .50, (.92, .96, 1.08), .80), "th_underdune": ("bn_hollow", 1, .20, (1.04, 1.0, .92), 1.05), "th_rejectpile": ("th_carversquarter", 1, .30, (1.03, 1.0, .94), .88),
    # Tordenvik: sheet TC4's not been painted yet, so all of these are somebody else's in another light
    "th_stormcoast": ("coast", 1, .0, (.86, .92, 1.18), .78), "th_sparktown": ("th_ropetown", 1, .10, (.92, .96, 1.14), .92), "th_longrods": ("cb_stormreach", 1, .20, (.88, .96, 1.12), .88), "th_jarhouse": ("cb_bonded_vaults", 1, .55, (.84, .96, 1.22), .82),
    "th_kettlestacks": ("hb_thunderhead", 1, .10, (.88, .98, 1.08), .95), "th_glasswood": ("th_birches", 1, .35, (.78, .98, 1.24), .92), "th_glassroots": ("crystal", 1, .35, (.88, .98, 1.12), .95), "th_muttercave": ("dark_dungeon", 1, .60, (.86, .92, 1.16), .74),
    "th_tundra": ("ws_tundra_river", 1, .62, (.80, .93, 1.22), .60), "th_sledgetown": ("th_sledgeyard", 1, .10, (.86, .92, 1.14), .92), "th_greatwindow": ("ws_high_glacier", 1, .15, (.58, 1.08, 1.0), .62), "th_unlit": ("ws_ice_cavern", 1, .35, (.62, .84, 1.10), .52), "th_underdrum": ("th_den", 1, .15, (1.22, 1.0, .80), 1.05), "th_bearden": ("th_den", 0, .30, (.92, .98, 1.12), 1.0),
    "th_chimneys": ("sg_cauldron", 1, .12, (.96, .94, .92), .90),
    "th_alp": ("mountain", 1, .0, (1.02, 1.0, .94), 1.0), "th_highpath": ("mountain/v_cairn_ridge.png", 1, .10, (.98, 1.0, 1.05), 1.05), "th_snowline": ("ws_high_glacier", 0, .10, (1.0, 1.0, 1.03), 1.0), "th_lasthut": ("th_hall", 1, .10, (.96, .98, 1.08), .98), "th_icechimney": ("ws_ice_cavern", 0, .0, (.98, 1.02, 1.06), 1.05), "th_ledgenest": ("th_den", 1, .25, (1.12, 1.06, .90), 1.18),
    "th_underside": ("cb_hanging_deep", 1, .25, (.62, .78, 1.22), .74), "th_rootroad": ("cb_underhang", 1, .25, (.64, .82, 1.20), .74), "th_dropped": ("widows_nest", 1, .30, (.84, .96, 1.18), .92), "th_coffinloft": ("th_hanging", 1, .10, (.78, .86, 1.16), .82), "th_kingsloft": ("th_longbarrow", 1, .15, (.92, .96, 1.10), .88), "th_hollowroot": ("cb_rootmothers_hollow", 1, .50, (.88, 1.02, 1.04), .78),
    "th_clinker": ("th_ashheap", 1, .10, (1.02, .98, .96), 1.0), "th_linkworks": ("th_chimney", 1, .0, (1.12, .96, .84), 1.0), "th_longpour": ("th_edge", 1, .0, (1.14, .92, .80), .94), "th_warmsteps": ("ws_hot_springs", 1, .0, (1.04, .96, .88), .84), "th_ashorchard": ("aw_aspen_wilderness", 1, .0, (.90, 1.02, .78), .96), "th_blackglass": ("th_ashheap", 0, .45, (.80, .84, 1.24), .84),
    "th_flue": ("st_ashvent", 1, .0, (1.06, 1.0, .98), 1.0), "th_cidervault": ("th_cellar", 1, .0, (1.0, 1.02, .92), 1.05),
    "th_fenroad": ("wl_marsh", 1, .15, (.86, .96, 1.16), .84), "th_vakaby": ("wl_marsh", 0, .30, (.92, .92, 1.20), .64), "th_ironbeds": ("wl_marsh", 0, .30, (1.26, .92, .74), .84), "th_cuttings": ("wl_marsh", 1, .40, (1.10, .96, .84), .70),
    "th_sunkhall": ("th_hall", 1, .60, (1.08, .98, .80), .72), "th_skypool": ("hb_low_sky", 1, .0, (.96, 1.0, 1.08), 1.0), "th_rustcave": ("mossy_dungeon", 0, .60, (1.46, .86, .62), .90), "th_eelbank": ("mossy_dungeon", 1, .20, (.88, 1.0, 1.02), .80),
    # Sotviken borrows until its own are painted
    "th_lamptown": ("ev_streets", 1, .10, (1.14, .86, .84), .96), "th_skyquay": ("th_edge", 1, .10, (1.16, .88, .86), 1.0), "th_longstore": ("cb_bonded_vaults", 1, .20, (1.16, .80, .72), .74), "th_renderyard": ("ey_works", 1, .0, (1.06, .94, .90), .96),
    "th_rosegarden": ("dm_capital_gardens", 1, .30, (1.18, .82, .84), .94), "th_redrun": ("ey_works", 0, .10, (1.0, .84, .84), .70), "th_lampcellar": ("cc_vats", 1, .0, (1.20, .90, .58), .96), "th_sailfield": ("ey_white", 1, .40, (1.06, .94, 1.0), .96),
    # and so does Hjarteslag
    "th_paledowns": ("hb_salt_mirror", 1, .10, (.94, 1.0, 1.06), .94), "th_chainfort": ("th_edge", 0, .30, (.82, .94, 1.20), .94), "th_drumfield": ("st_ashvent", 1, .30, (.72, .90, 1.34), .90), "th_lanternreef": ("bn_canal", 1, .0, (.86, 1.0, 1.24), .90), "th_goldmeres": ("hb_salt_mirror", 0, .10, (1.24, 1.02, .66), .92),
    "th_hvalship": ("th_chainfort", 1, .10, (1.02, .92, 1.14), .92), "th_hvalhalls": ("st_heartwood", 1, .25, (1.34, .60, .58), .84), "th_hvalheart": ("cb_rootmothers_hollow", 1, .55, (1.36, .58, .56), .96),      # the raid (docs/himmelhval_raid.md)
    "th_redcut": ("ey_works", 1, .10, (1.12, .86, .84), .84), "th_drumhold": ("th_hall", 0, .30, (.72, .92, 1.32), .84), "th_drumskin": ("cv_red_court", 1, .80, (.86, .98, 1.26), 1.10), "th_gills": ("bn_canal", 0, .30, (1.06, .98, 1.10), .96), "th_firsthook": ("ey_works", 0, .10, (1.10, .72, .62), .70),
    # and Kongsfall, where it's always night
    "th_crownband": ("hb_falling_star", 1, .0, (1.16, .98, .86), 1.02), "th_waiting": ("hb_dark_quarter", 1, .15, (1.30, 1.04, .66), 1.02), "th_highsteps": ("hb_falling_star", 0, .35, (.82, .90, 1.24), .78), "th_barepoint": ("hb_dark_quarter", 0, .85, (.90, .94, 1.10), .82),
    "th_kingsbarley": ("th_barley", 1, .0, (1.0, .96, .92), .92), "th_kingssea": ("th_shingle", 1, .10, (.62, .74, 1.12), .72), "th_kingssnow": ("th_snowline", 1, .10, (.66, .76, 1.14), .74), "th_kingswood": ("th_birches", 1, .0, (1.06, .92, .74), .84), "th_kingsfire": ("th_longfire", 1, .0, (1.06, .92, .86), .92),
    "th_longaudience": ("dm_evening_before", 1, .15, (1.02, .94, .90), .86), "th_cloakroom": ("cb_athenaeum_sealed_wing", 1, .30, (1.14, .98, .82), .96), "th_underthegold": ("cb_brightvein", 1, 1.0, (1.42, 1.06, .46), 1.0),
}
PAINTED = {n for ns in SHEETS.values() for n in ns}


def borrow(name):
    src, turned, gray, tint, light = BORROW[name]
    px = np.asarray(Image.open(f"assets/backgrounds/{src}").convert("RGB"), np.float32) / 255 if "/" in src else load(src)
    if turned:
        px = px[:, ::-1]
    g = px.mean(axis=2, keepdims=True)
    save(name, np.clip((px * (1 - gray) + g * gray) * np.array(tint, np.float32) * light, 0, 1))


def no_rock():
    """The cave with no rock in it: the painted night off hb_falling_star, all the way down, and one lit slab of star to stand on."""
    from PIL import ImageFilter
    sky = load("hb_falling_star")
    H, W = sky.shape[:2]
    top = Image.fromarray((np.clip(sky[: int(H * .125), int(W * .1):int(W * .62)], 0, 1) * 255).astype(np.uint8))
    a = np.asarray(top.resize((W, int(H * .52)), Image.LANCZOS), np.float32) / 255
    px = np.concatenate([a, a[::-1, ::-1]])[:H]
    if len(px) < H:
        px = np.concatenate([px, px[-(H - len(px)):][::-1]])
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    haze = np.exp(-(((xx - W * .62 + (yy - H * .3) * .9) / (W * .16)) ** 2))[..., None]
    px = px * 1.1 + haze * np.array((.16, .13, .30), np.float32) * (.6 + px.mean(2, keepdims=True) * 2)
    ice = np.asarray(Image.open("assets/tiles/thunvald/th_glacier_ice.png").convert("RGB"), np.float32) / 255
    u = (xx - W / 2) / np.maximum(yy - H * .46, 1) * 300
    v = 90000 / np.maximum(yy - H * .46, 1)
    slab = ice[(v.astype(int)) % ice.shape[0], (u.astype(int)) % ice.shape[1]]
    d = np.hypot((xx - W / 2) / (W * .56), (yy - H * .86) / (H * .27)) + .03 * np.sin(xx / 37) + .02 * np.sin(xx / 13 + 2)
    m = np.clip((1 - d) * 30, 0, 1)[..., None]
    rim = np.exp(-((d - 1) / .035) ** 2)[..., None]
    halo = np.exp(-np.maximum(d - 1, 0) * 7)[..., None] * (1 - m)
    px = px * (1 - m) + slab * np.array((.62, .80, 1.02), np.float32) * (1.05 - .25 * d[..., None]) * m + rim * np.array((.55, .75, 1.0), np.float32) + halo * np.array((.10, .20, .42), np.float32)
    save("th_norock", np.clip(px, 0, 1))


def main(argv):
    if argv[0] == "norock":
        return no_rock()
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
