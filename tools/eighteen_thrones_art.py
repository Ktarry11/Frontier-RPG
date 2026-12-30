"""What the Eighteen Thrones wants that Kyle didn't draw, made out of pictures we've already got (30 Dec 2026): the household, what the kings call in, the landmarks, the door, the key, the material and the mount. The twelve kings and the Oath are his
own (sheets KB1 and KB2).

    PYTHONPATH=.:tools python3 tools/eighteen_thrones_art.py
"""
from PIL import Image

from tools.haugland_art import A, made, pile
from tools.himmelhval_art import _fit, _glow, _outline, _prop

MARBLE, NAVY, GOLD = ((52, 50, 58), (168, 164, 166), (252, 250, 244)), ((12, 14, 40), (52, 66, 128), (206, 214, 250)), ((60, 34, 6), (206, 150, 48), (255, 240, 180))
SEA, MOSS, STRAW = ((8, 24, 36), (44, 108, 122), (196, 236, 228)), ((18, 26, 14), (92, 110, 54), (222, 226, 160)), ((66, 42, 12), (204, 164, 76), (255, 242, 188))
SNOW, EMBER, IRON = ((24, 40, 76), (128, 168, 214), (246, 252, 255)), ((46, 12, 8), (196, 74, 30), (255, 220, 130)), ((16, 16, 22), (84, 86, 98), (212, 216, 226))
STAR, STORM, LEAF = ((14, 8, 40), (84, 56, 156), (236, 214, 255)), ((18, 16, 60), (94, 88, 214), (230, 234, 255)), ((58, 18, 10), (190, 84, 34), (255, 214, 120))
#: name -> (the picture it's made from, ramp, how much of its own color it keeps, gain, flip)
MADE = {
    "et_footman": ("dm_noble_host", NAVY, .40, 1.0, True), "et_courtier": ("az_ghost_noble", MARBLE, .06, 1.02, False), "et_lion": ("sk_sky_lion", ((56, 18, 26), (166, 72, 62), (246, 208, 140)), .30, .98, True),
    "et_lady": ("dw_dancing_ghost", ((40, 24, 48), (150, 104, 138), (252, 230, 226)), .30, 1.0, True), "et_halberdier": ("cw_monument_sentinel", NAVY, .45, 1.0, True),
    "et_harbormaster": ("hin_landing_ghost", SEA, .20, .98, True), "et_mourner": ("dg_weeping_figurehead", ((14, 30, 34), (64, 118, 116), (206, 232, 222)), .30, 1.0, True), "et_bog_candle": ("th_grave_candle", MOSS, .35, 1.08, True),
    "et_ox": ("th_grass_ox", ((22, 26, 14), (84, 92, 50), (214, 210, 150)), .55, .95, True), "et_reaper": ("tf_bolted_scarecrow", STRAW, .40, 1.0, True),
    "et_huntress": ("th_hunter", LEAF, .35, 1.0, True), "et_stag": ("md_dreamt_stag", ((40, 40, 30), (150, 170, 110), (255, 226, 236)), .45, 1.02, True), "et_lancer": ("sc_knight", STORM, .18, 1.02, True),
    "et_straggler": ("ps_frozen_hunter", SNOW, .40, .98, True), "et_owl": ("th_mound_owl", SNOW, .12, 1.10, True),
    "et_smith": ("uf_forge_golem", EMBER, .55, 1.0, True), "et_lamp_imp": ("dh_starved_light", ((80, 30, 10), (240, 150, 50), (255, 246, 206)), .45, 1.08, True), "et_wax": ("kw_wax_knight", ((70, 34, 24), (206, 150, 120), (255, 242, 224)), .35, 1.02, True),
    "et_loose_chain": ("th_chain_link_beast", IRON, .30, 1.0, True), "et_hauler": ("hv_chainguard", ((22, 14, 18), (98, 78, 84), (226, 208, 200)), .35, 1.0, True),
    "et_star_guard": ("pf_knight", STAR, .20, .98, True), "et_promise": ("cs_starchart_spectre", STAR, .45, 1.05, True), "et_voice": ("sf_breath_wraith", ((26, 22, 60), (120, 116, 190), (246, 240, 255)), .25, 1.05, True),
    "et_splinter": ("cs_fallen_starlight", GOLD, .40, 1.0, True), "et_weigher": ("um_weeping_orrery", GOLD, .60, 1.0, True),
    # ---- what the kings call in
    "et_kingsman": ("pf_knight", MARBLE, .03, 1.05, False), "et_crewman": ("hin_landing_ghost", ((10, 26, 40), (56, 96, 130), (206, 232, 244)), .20, 1.0, False), "et_marsh_light": ("th_table_candle", ((30, 40, 10), (150, 190, 40), (250, 255, 190)), .15, 1.05, False),
    "et_kind_light": ("th_table_candle", ((60, 40, 20), (240, 200, 120), (255, 252, 236)), .10, 1.15, True), "et_hound": ("th_ember_hound", LEAF, .30, 1.0, True), "et_ball": ("cs_star_wisp", STORM, .30, 1.10, False),
    "et_facet": ("sr_choir_shard", ((20, 22, 60), (108, 116, 200), (240, 244, 255)), .45, 1.05, True),
}


def things():
    _fit(_prop("ab_sluice_gate" if False else "th_stone_hand", IRON, .10, .8)).save(A + "et_chain_hand.png")
    _glow(_fit(_prop("th_chain_link", EMBER, .25, 1.1), 220), (255, 120, 40), 10, 110).save(A + "et_new_link.png")


def main():
    for name, (src, ramp, keep, gain, flip) in MADE.items():
        made(src, ramp, keep, gain, flip).save(A + name + ".png")
    things()


if __name__ == "__main__":
    main()
