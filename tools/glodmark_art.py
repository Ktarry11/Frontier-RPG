"""Glodmark's creatures, its apple tree and the gate of the Linkworks, made out of pictures we've already got (docs/glodmark_brief.md, 27 Dec 2026).

    PYTHONPATH=. python3 tools/glodmark_art.py
"""
import glob

import numpy as np
from PIL import Image

from tools.haugland_art import A, made

#: shadow, middle, light
EMBER, SOOT, BRASS, RUST, APPLE, OBSID, STEEL, HOT = ((52, 12, 6), (206, 84, 30), (255, 214, 130)), ((14, 12, 14), (66, 60, 62), (176, 166, 160)), ((48, 28, 10), (182, 130, 58), (255, 234, 176)), ((44, 18, 10), (158, 84, 48), (246, 196, 150)), ((50, 10, 10), (176, 50, 38), (255, 206, 168)), ((10, 12, 24), (50, 56, 92), (186, 200, 244)), ((22, 26, 34), (112, 122, 138), (236, 240, 246)), ((96, 20, 4), (248, 132, 34), (255, 250, 196))
ROWS = {
    "th_coal_goat": ("ar_goat", SOOT, .10, 1.05, True), "th_hearth_newt": ("rr_salamander", EMBER, .25, 1.10, True), "th_glass_beetle": ("st_beetle_mother", OBSID, .10, 1.15, True), "th_loose_slag": ("sg_slag_crawler", RUST, .55, 1.05, True), "th_cider_wasp": ("wasp", BRASS, .45, 1.10, True), "th_apple_fox": ("ar_fox", APPLE, .30, 1.10, True), "th_flue_soot": ("st_ash_elemental", SOOT, .30, 1.0, True), "th_works_guard": ("th_shieldmaiden", RUST, .45, 1.0, True),
    "th_rare_coalgoat": ("sk_sky_goat", EMBER, .25, 1.12, False), "th_rare_goldfox": ("ey_rare_fox", BRASS, .15, 1.12, True), "th_rare_faststar": ("cs_star_wisp", HOT, .15, 1.15, True),
    # the Linkworks
    "th_shift_smith": ("th_smith", SOOT, .55, 1.02, True), "th_shift_hauler": ("th_miner", RUST, .45, 1.02, True), "th_hot_rivet": ("tw_loose_spark", HOT, .10, 1.12, True), "th_chain_golem": ("cs_hauling_golem", STEEL, .25, 1.0, True),
    "th_boss_bellows": ("vh_boss_titans_breath", BRASS, .15, 1.08, True), "th_boss_hammer": ("db_the_shadow_of_the_forge", STEEL, .15, 1.30, True), "th_boss_groa": ("th_smith", EMBER, .55, 1.08, False), "th_boss_crack": ("sg_emberwyrm", HOT, .55, 1.12, True), "th_boss_works": ("ae_forge_worker", RUST, .40, 1.05, True), "th_boss_mountainfire": ("hb_firstborn_ember", HOT, .55, 1.12, True),
    # the caves
    "th_boss_chimney": ("th_boss_smoke", SOOT, .35, 1.05, False), "th_cider_grub": ("th_cabbage_grub", APPLE, .35, 1.08, True), "th_boss_barrel": ("st_sap_ooze", BRASS, .60, 1.12, True),
}


def _open(name):
    im = Image.open(glob.glob(f"assets/**/{name}.png", recursive=True)[0]).convert("RGBA")
    return im.crop(im.getbbox())


def main():
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
    # the apple tree: a fruit tree that we had, and the gold ones go red
    tree = np.asarray(_open("sk_fruit_tree")).astype(np.float32)
    r, gr, b = tree[..., 0], tree[..., 1], tree[..., 2]
    gold = np.clip((np.minimum(r, gr) - b - 58) / 46, 0, 1) * (r > gr * 1.02) * (np.arange(tree.shape[0])[:, None] < tree.shape[0] * .66)
    lum = r * .3 + gr * .59 + b * .11
    for c, k in enumerate((1.34, .26, .20)):
        tree[..., c] = tree[..., c] * (1 - gold) + np.clip(lum * k + (24 if c == 0 else 6), 0, 255) * gold
    Image.fromarray(np.clip(tree, 0, 255).astype(np.uint8)).save("assets/props/glo_apple_tree.png")
    # the gate of the Linkworks: the great doorway, with a fire tower on each side of it
    door, tower = _open("sc_great_doorway"), _open("sc_fire_tower")
    tower = tower.resize((tower.width * (door.height * 13 // 10) // tower.height, door.height * 13 // 10), Image.LANCZOS)
    out = Image.new("RGBA", (door.width + int(tower.width * 1.3), tower.height))
    out.alpha_composite(door, ((out.width - door.width) // 2, out.height - door.height))
    out.alpha_composite(tower, (0, 0))
    out.alpha_composite(tower.transpose(Image.FLIP_LEFT_RIGHT), (out.width - tower.width, 0))
    out.save("assets/tiles/cave_entrances/ent_th_forge_gate.png")


if __name__ == "__main__":
    main()
