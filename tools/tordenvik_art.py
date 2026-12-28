"""Tordenvik's creatures, and the door of the Jar House, made out of pictures we've already got (docs/tordenvik_brief.md, 27 Dec 2026).

    PYTHONPATH=. python3 tools/tordenvik_art.py
"""
import glob

from PIL import Image

from tools.haugland_art import A, BRONZE, made, pile

#: shadow, middle, light
VOLT, COPPER, GLASS, INK, AMBER, VERDIGRIS, ASH = ((22, 26, 74), (96, 140, 226), (238, 250, 255)), ((44, 20, 10), (190, 108, 58), (255, 222, 180)), ((40, 72, 100), (150, 206, 224), (250, 255, 255)), ((12, 12, 26), (62, 66, 104), (190, 204, 246)), ((66, 34, 4), (232, 164, 44), (255, 248, 200)), ((12, 48, 44), (86, 164, 144), (222, 255, 236)), ((22, 22, 28), (100, 102, 112), (222, 226, 236))
ROWS = {
    # outside: Kyle's own thunder ram, and his thunder striker, are used as he drew them
    "th_stray_spark": ("tw_loose_spark", AMBER, .12, 1.10, True), "th_going_home": ("uf_living_lightning", VOLT, .25, 1.05, True), "th_storm_gull": ("cs_stormcrest_gull", INK, .35, 1.05, True), "th_glass_cat": ("cs_glass_skinned_specimen", GLASS, .15, 1.10, True), "th_copper_lizard": ("az_thunder_lizard", COPPER, .30, 1.05, True), "th_small_squall": ("cs_gale_sprite", INK, .20, 1.10, True),
    "th_rare_twelve": ("th_thunder_ram", VOLT, .30, 1.12, True), "th_rare_weatherbird": ("cs_storm_roc", INK, .25, 1.05, True), "th_rare_weathercock": ("dn_copper_golem", VERDIGRIS, .45, 1.05, True),
    # the Jar House
    "th_jar_thing": ("um_bottled_storm", COPPER, .55, 1.05, True), "th_shelf_spark": ("tw_loose_spark", VOLT, .35, 1.05, False), "th_labeler": ("th_miner", COPPER, .50, 1.0, True), "th_wire_hound": ("uf_thunderhall_hound", BRONZE, .35, 1.0, True),
    "th_boss_bottler": ("kh_thunder_mage", COPPER, .35, 1.0, True), "th_boss_crackle": ("kh_bound_storm", AMBER, .20, 1.08, True), "th_boss_mast": ("dn_copper_golem", COPPER, .10, 1.05, False), "th_boss_after_jars": ("sk_hollow_storm", ASH, .20, 1.0, True),
    # the caves
    "th_root_spark": ("sk_lightning_elemental", GLASS, .15, 1.10, True), "th_boss_glassoak": ("wt_rot_treant", GLASS, .06, 1.10, True), "th_mutter": ("sk_storm_elemental", ASH, .10, 1.05, True), "th_boss_comesafter": ("sk_storm_elemental", INK, .15, 1.05, False),
}


def main():
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
    # Flash, and After: she's quick, and he's always just behind her
    pile([(made("sk_storm_elemental", INK, .25, 1.0), 332, 505, 430, False), (made("uf_living_lightning", VOLT, .35, 1.10), 168, 508, 470, False)], (512, 512)).save(A + "th_boss_flash.png")
    # the Jar House's front: the treasury, with a rod up each side of it
    house = Image.open("assets/buildings/sc_treasury.png").convert("RGBA")
    house = house.crop(house.getbbox())
    rod = Image.open(glob.glob("assets/**/uf_lightning_rod.png", recursive=True)[0]).convert("RGBA")
    rod = rod.crop(rod.getbbox())
    rod = rod.resize((rod.width * (house.height * 9 // 10) // rod.height, house.height * 9 // 10), Image.LANCZOS)
    out = Image.new("RGBA", (house.width + rod.width, house.height))
    out.alpha_composite(house, (rod.width // 2, 0))
    out.alpha_composite(rod, (0, house.height - rod.height))
    out.alpha_composite(rod, (out.width - rod.width, house.height - rod.height))
    out.save("assets/tiles/cave_entrances/ent_th_jar_house.png")


if __name__ == "__main__":
    main()
