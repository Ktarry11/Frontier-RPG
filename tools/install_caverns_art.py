"""
Put Kyle's sheets of 24 Dec 2026 where the game looks for them: the cut figures and props of tools/slice_caverns_sheets.py, and
the ground (CT1, CT2), icons (CM1) and backdrops (CG-A to CG-D) straight off their sheets.

    PYTHONPATH=.:tools python3 tools/install_caverns_art.py DIR_WITH_SHEETS CUT_DIR
"""
import shutil
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

import slice_caverns_sheets as S
from asset_pipeline.make_seamless import make_seamless

ROOT = Path(__file__).resolve().parent.parent
CREATURES, LEADERS, PROPS = ROOT / "assets/creatures", ROOT / "assets/npcs/leaders", ROOT / "assets/tiles/caverns/props"
BUILDINGS, TILES = ROOT / "assets/buildings", ROOT / "assets/tiles/caverns/ground"
#: MD1's cells in order -> Moonglade's bosses and three of its sleepers
MD = ["md_boss_" + n for n in ("thornwake", "bristle", "nineteen", "hollin", "nurse", "duskmantle", "door", "lake", "went_back", "long_way",
                               "ysolde", "garden", "remulos", "moondream", "stair_keeper", "fish", "ilsaveth", "mirror", "tide_engine",
                               "guest", "other_moon")] + ["md_sleepwalker", "md_dream_hound", "md_drowned_sentinel"]
#: npc -> its picture on CN1, or a creature off CC1 and CC2, or one of the two gods
PEOPLE = {"cvl_oryon": "CG1/cv_oryon", "cvl_keeper": 1, "cvl_silver": 2, "cvl_late": 3, "cvl_troll": 4, "cvl_flint": 5, "cvt_door_hunter": 6,
          "cvl_quartermaster": 7, "cvl_general": 8, "cvs_door_hunter": 9, "cvh_measurer": 10, "cvq_door_hunter": 11, "cvl_door_second": 12,
          "cvn_hostess": 13, "cvn_boatman": 14, "cvl_cook": 15, "cvn_astronomer": 16, "cvo_shopkeeper": 17, "cvu_mayor": 18,
          "cvb_keeper": 20, "cvb_clerk": 21, "cvm_nurse": 22, "cvr_guest": 23, "cvt_beachcomber": 24,
          "cln_fiddler": "CC1/cv_flautist", "cvu_lamplighter": "CC2/cv_tunnel_orc"}
#: cut, and nobody in the game looks like them yet (two are townsfolk, further up)
SPARE = {"cv_ash_worker", "cv_fever_stag", "cv_glass_hound", "cv_sand_wolf", "cv_flautist", "cv_tunnel_orc"}
#: gold that the sheet's magenta got into, and white or blue it got into
GOLD = {"cv_sand_wolf", "cv_sand_fountain", "cv_chained_fire", "cv_boss_stuck_hour"}
PALE = {"cv_giant_dandelion", "cv_seed_pod", "cv_splash", "cv_wave_great", "cv_wave_small", "cv_whale", "cv_glass_man", "cv_driftwood",
        "cv_boat_on_swell", "cv_court_cage", "cv_court_decanter", "cv_burn_seedling", "cv_antler_chair", "cv_bunkhouse", "cv_fever_stag"}
ICONS = {1: "ore/cv_upsand", 2: "bars/cv_upsand", 3: "ore/cv_treaty_iron", 4: "bars/cv_treaty_iron", 5: "ore/cv_oxblood", 6: "bars/cv_oxblood",
         7: "wood/cv_first_ash", 8: "planks/cv_first_ash", 9: "wood/cv_everdrift", 10: "cloth/cv_evening_silk_bolt", 11: "cloth/cv_oxblood_velvet_bolt",
         13: "herbs/cv_first_fern", 14: "herbs/cv_rustflower", 15: "herbs/cv_stopped_dandelion", 16: "herbs/cv_blackleaf_rose",
         17: "herbs/cv_lantern_violet", 19: "leather/cv_dapple_hide", 20: "leather/cv_moss_hide", 21: "ore/cv_seaglass",
         22: "fish/cv_unfinished_carp", 23: "fish/cv_sunset_smelt", 24: "fish/cv_stair_fish", 25: "gems/cv_wave_amber", 26: "gems/cv_court_garnet",
         28: "gems/cv_eclipse_moonstone", 29: "parts/cv_brass_gear", 30: "enchanting/cv_upward_sand"}
STANDS_ON_THE_MAP = ("ore/", "wood/", "herbs/")          # these are drawn on the ground as well, so they're cut out of their square
BACKDROPS = {"CGA": ["cv_lodge", "cv_first_morning", "cv_stopped_sea"], "CGB": ["cv_night_before", "cv_long_burning", "cv_old_orgrimmar"],
             "CGC": ["cv_red_court", "dm_warpwood", "dm_capital_gardens"], "CGD": ["dm_gordok_commons", "dm_evening_before", "dm_moon_garden"]}


def clean(im, name):
    a = np.asarray(im.convert("RGBA")).astype(np.float32).copy()
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    if name in GOLD:
        hot = (b > g * 0.62) & (r > 120) & (r > b) if name != "cv_boss_stuck_hour" else (b > g * 0.62) & (r > 170)
        if name == "cv_boss_stuck_hour":
            hot[:, : int(a.shape[1] * .5)] = False
            hot[int(a.shape[0] * .25):] = False
        if name == "cv_sand_fountain":
            hot[int(a.shape[0] * .74):] = False                      # the ring of stones
        a[..., 1] = np.where(hot, np.maximum(g, r * 0.66), g)
        a[..., 2] = np.where(hot, r * 0.30, b)
    if name in PALE:
        low = np.minimum(r, b)
        cast = (g < low * 0.94)
        a[..., 1] = np.where(cast, low * 0.94, g)
    return Image.fromarray(a.round().clip(0, 255).astype(np.uint8), "RGBA")


def cells(path, cols, rows, trim=5):
    im = Image.open(path).convert("RGB")
    W, H = im.size
    for i in range(cols * rows):
        r, c = divmod(i, cols)
        yield im.crop((round(c * W / cols) + trim, round(r * H / rows) + trim, round((c + 1) * W / cols) - trim, round((r + 1) * H / rows) - trim))


def cut_out(cell):
    """The object off its dark painted square."""
    a = cv2.cvtColor(np.asarray(cell), cv2.COLOR_RGB2BGR)
    H, W = a.shape[:2]
    m = np.zeros((H, W), np.uint8)
    cv2.grabCut(a, m, (6, 6, W - 12, H - 12), np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_RECT)
    al = np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8)
    al = cv2.GaussianBlur(cv2.morphologyEx(al, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)), (0, 0), 1)
    im = Image.fromarray(np.dstack([np.asarray(cell), al]))
    im = im.crop(im.getchannel("A").point(lambda v: 255 * (v > 40)).getbbox())
    side = max(im.size)
    out = Image.new("RGBA", (side, side))
    out.paste(im, ((side - im.width) // 2, side - im.height))
    return out


def main():
    src, cut = Path(sys.argv[1]), Path(sys.argv[2])

    def pic(sheet, name):
        return clean(Image.open(cut / sheet / f"{name}.png"), name)
    for sheet in ("CC1", "CC2", "CX1", "CX2"):
        for n in S.SHEETS[sheet][0]:
            if n not in SPARE:
                pic(sheet, n).save(CREATURES / f"{n}.png")
    # the sheet's red glass hound came out as a foal, so the hound is the sand wolf in red glass, and a Thrumble gets a fever of its own
    wolf = np.asarray(pic("CC1", "cv_sand_wolf")).astype(np.float32).copy()
    lum = wolf[..., :3] @ np.array([.4, .5, .1], np.float32) / 255
    for i, (lo, hi) in enumerate(((40, 255), (0, 96), (6, 88))):
        wolf[..., i] = lo + (hi - lo) * np.clip((lum - .25) * 1.35, 0, 1) ** (1.0 if i == 0 else 2.2)
    Image.fromarray(wolf.clip(0, 255).astype(np.uint8), "RGBA").save(CREATURES / "cv_red_hound.png")
    sick = np.asarray(pic("CC1", "cv_beaked_grazer")).astype(np.float32).copy()
    sick[..., :3] = sick[..., :3] * (1.02, .66, .66) + (14, 0, 4)
    Image.fromarray(sick.clip(0, 255).astype(np.uint8), "RGBA").save(CREATURES / "cv_fever_grazer.png")
    for n, m in zip(S.MD1, MD):
        Image.open(cut / "MD1" / f"{n}.png").save(CREATURES / f"{m}.png")
    for who, a in PEOPLE.items():
        im = Image.open(cut / (f"CN1/cv_npc_{a:02d}.png" if isinstance(a, int) else f"{a}.png"))
        if im.height > 400:
            im = im.resize((round(im.width * 400 / im.height), 400), Image.LANCZOS)
        (LEADERS / who).mkdir(parents=True, exist_ok=True)
        im.save(LEADERS / who / "down.png")
    PROPS.mkdir(parents=True, exist_ok=True)
    for sheet in ("CP1", "CP2", "CP3"):
        for n in S.SHEETS[sheet][0]:
            crack = n.startswith("cv_crack_")                         # the three doors of the Long Lodge
            pic(sheet, n).save(ROOT / f"assets/tiles/cave_entrances/ent_{n}.png" if crack else PROPS / f"{n}.png")
    TILES.mkdir(parents=True, exist_ok=True)
    for sheet, k in (("CT1", 1), ("CT2", 2)):
        for i, c in enumerate(cells(src / f"{sheet}.png", 6, 6, 6), 1):
            make_seamless(c.resize((512, 512), Image.LANCZOS), 48).save(TILES / f"cv_g{k}_{i:02d}.png")
    for n in S.CB1:
        pic("CB1", n).save(BUILDINGS / f"{n}.png")
    for i, c in enumerate(cells(src / "CM1.png", 6, 6), 1):
        if i in ICONS:
            if ICONS[i] == "wood/cv_everdrift":                      # the dark shows between its twigs
                k = np.asarray(c).astype(int)
                c = Image.fromarray(np.where((k.sum(-1) < 175)[..., None], (8, 12, 26), k).astype(np.uint8))
            im = cut_out(c) if ICONS[i].startswith(STANDS_ON_THE_MAP) else c.convert("RGBA")
            im.resize((32, 32), Image.LANCZOS).save(ROOT / "assets/gathering_nodes" / f"{ICONS[i]}.png")
    for sheet, names in BACKDROPS.items():
        im = Image.open(src / f"{sheet}.png").convert("RGB")
        a = np.asarray(im).astype(int)
        bar = np.where((np.abs(a - (255, 0, 255)).sum(-1) < 160).mean(1) > .8)[0]
        cuts = [0] + [v for g in np.split(bar, np.where(np.diff(bar) > 5)[0] + 1) for v in (g[0] - 2, g[-1] + 3)] + [im.height]
        for n, top, bottom in zip(names, cuts[::2], cuts[1::2]):
            d = ROOT / "assets/backgrounds" / n
            d.mkdir(parents=True, exist_ok=True)
            p = im.crop((0, top, im.width, bottom))
            print(n, p.size)
            p.save(d / "0.jpg", quality=94, subsampling=0)
    print("the Caverns' art is in")


if __name__ == "__main__":
    main()
