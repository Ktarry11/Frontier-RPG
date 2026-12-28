"""Hjarteslag's creatures and the gate of the Drumhold, made out of pictures we've already got (docs/hjarteslag_brief.md, 28 Dec 2026).

    PYTHONPATH=. python3 tools/hjarteslag_art.py
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from tools.haugland_art import A, made, pile
from tools.sotviken_art import _hook, _open

#: shadow, middle, light
PEARL, TEAL, STORM, IRON, BLOOD, GOLD, RUST, VOID = ((52, 56, 84), (170, 178, 208), (255, 255, 255)), ((6, 40, 56), (44, 168, 178), (206, 255, 246)), ((14, 20, 58), (72, 116, 214), (226, 244, 255)), ((18, 20, 28), (92, 100, 118), (226, 232, 242)), ((44, 6, 14), (164, 36, 48), (255, 190, 170)), ((70, 40, 6), (220, 164, 48), (255, 246, 196)), ((36, 14, 8), (150, 76, 40), (246, 196, 150)), ((6, 6, 20), (54, 48, 92), (196, 190, 240))
ROWS = {
    "th_sky_lamprey": ("sea_reef_moray", PEARL, .15, 1.04, True), "th_lantern_mite": ("cs_crystal_mite", TEAL, .35, 1.04, True), "th_veil_jelly": ("sk_cloud_jelly", TEAL, .55, 1.05, True), "th_pearl_ray": ("ud_cloud_ray", PEARL, .30, 1.06, True), "th_chainguard": ("th_chain_warden", IRON, .55, 1.0, True), "th_red_cutter": ("th_flenser", BLOOD, .55, 1.02, True), "th_loose_thunder": ("sk_storm_elemental", STORM, .40, 1.05, True),
    "th_rare_barnacleback": ("sea_barnacled_lurker", TEAL, .55, 1.05, True), "th_rare_goldray": ("cs_cloud_ray_gold", GOLD, .55, 1.08, True), "th_rare_skarvind": ("cs_storm_roc", STORM, .55, 1.04, True),
    # the Drumhold
    "th_drumhold_striker": ("th_thunder_striker", IRON, .60, 1.0, True), "th_drum_monk": ("th_drummer", STORM, .55, 1.0, True), "th_iron_thunderer": ("ae_storm_construct", IRON, .45, 1.0, True), "th_arcling": ("th_stray_spark", STORM, .20, 1.10, True),
    "th_boss_voltgrim": ("kh_waking_guardian", STORM, .45, 1.04, True), "th_boss_tempest": ("kh_bound_storm", STORM, .55, 1.08, True), "th_boss_isgerd": ("th_boss_brynja", BLOOD, .50, 1.02, True), "th_boss_toralf": ("th_boss_chain_master", IRON, .70, 1.04, True), "th_boss_silence": ("sk_hollow_storm", VOID, .25, 1.06, True),
    # the caves
    "th_gill_lamprey": ("kelp_hall_moray", BLOOD, .30, 1.04, True), "th_boss_gnawmother": ("cs_mite_mother", BLOOD, .25, 1.05, True),
}


def main():
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
    # two of them, with the one swing
    a, b = made("th_thunder_striker", STORM, .55, 1.04), made("th_thunder_striker", GOLD, .55, 1.0, True)
    pile([(b, 340, 505, 440, False), (a, 172, 510, 455, False)], (512, 512)).save(A + "th_boss_twinstrokes.png")
    # the first hook that ever went in, and what's come alive in it
    _hook(RUST, .25, 24).save(A + "th_rust_barb.png")
    big = _hook(RUST, .15, -8)
    big = big.resize((big.width * 500 // big.height, 500), Image.LANCZOS)
    out = Image.new("RGBA", (max(560, big.width + 220), 620))
    glow = Image.new("RGBA", out.size)
    ImageDraw.Draw(glow).ellipse([120, 290, out.width - 120, 510], fill=(255, 70, 50, 120))
    out.alpha_composite(glow.filter(ImageFilter.GaussianBlur(34)))
    out.alpha_composite(big, ((out.width - big.width) // 2, 10))
    out.save(A + "th_boss_firsthook.png")
    # the gate of the Drumhold: the great gong, and a storm rod on each side, and a doorway under it
    door, gong, rod = _open("sc_great_doorway"), _open("th_gong"), _open("cs_storm_rod")
    a = np.asarray(door).astype(np.float32)
    lum = a[..., :3].mean(axis=2, keepdims=True)
    a[..., :3] = (a[..., :3] * .45 + lum * np.array((.50, .58, .74), np.float32)).clip(0, 255)
    door = Image.fromarray(a.astype(np.uint8))
    gong = gong.resize((gong.width * (door.height * 52 // 100) // gong.height, door.height * 52 // 100), Image.LANCZOS)
    rod = rod.resize((rod.width * door.height // rod.height, door.height), Image.LANCZOS)
    out = Image.new("RGBA", (door.width + rod.width * 2 - 20, door.height + gong.height * 62 // 100))
    out.alpha_composite(gong, ((out.width - gong.width) // 2, 0))
    out.alpha_composite(door, ((out.width - door.width) // 2, out.height - door.height))
    out.alpha_composite(rod, (0, out.height - rod.height))
    out.alpha_composite(rod, (out.width - rod.width, out.height - rod.height))
    out.save("assets/tiles/cave_entrances/ent_th_drum_gate.png")


if __name__ == "__main__":
    main()
