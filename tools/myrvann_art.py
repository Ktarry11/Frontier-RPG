"""Myrvann's creatures, made out of pictures we've already got (docs/myrvann_brief.md, 27 Dec 2026).

    PYTHONPATH=. python3 tools/myrvann_art.py
"""
from tools.haugland_art import A, made

#: shadow, middle, light
PEAT, TAN, RUST, MOONLIT, RED, BUTTER, REED = ((22, 14, 8), (104, 74, 46), (226, 194, 150)), ((34, 18, 8), (142, 92, 52), (240, 204, 156)), ((44, 14, 6), (180, 78, 34), (255, 200, 140)), ((16, 26, 44), (88, 122, 150), (224, 242, 250)), ((40, 8, 10), (156, 44, 40), (250, 200, 180)), ((90, 62, 14), (232, 196, 96), (255, 250, 214)), ((20, 26, 12), (110, 116, 58), (232, 232, 176))
ROWS = {
    # outside
    "th_peat_hog": ("th_bog_boar", PEAT, .45, 1.0, True), "th_fen_heron": ("bog_heron_stalker", REED, .40, 1.0, True), "th_fen_owl": ("ps_fen_owl", MOONLIT, .40, 1.05, True), "th_midges": ("swamp_mosquito_swarm", PEAT, .30, 1.05, True), "th_mud_sitter": ("dw_mud_horror", PEAT, .30, 1.05, True), "th_false_light": ("ps_mere_wisp", BUTTER, .20, 1.10, True), "th_recaller": ("th_gate_guard", RED, .50, 1.0, True),
    "th_rare_autumncow": ("th_grass_ox", TAN, .25, 1.0, True), "th_rare_mumowl": ("ps_fen_owl", PEAT, .20, 1.10, False), "th_rare_roadeel": ("ps_bog_eel", REED, .30, 1.05, True),
    # the Sunk Muster
    "th_brown_soldier": ("sf_frostbound_kharad", TAN, .10, 1.0, True), "th_brown_drummer": ("th_drummer", TAN, .15, 1.0, True), "th_silt": ("sun_drowning_hand", PEAT, .10, 1.10, True), "th_muster_eel": ("ps_bog_eel", PEAT, .30, 1.05, False),
    "th_boss_signpost": ("fw_warpwood_treant", PEAT, .20, 1.0, True), "th_boss_butter": ("kw_tallow_slug", BUTTER, .20, 1.10, True), "th_boss_rollcall": ("th_captain", TAN, .15, 1.0, True), "th_boss_nail": ("uf_forge_golem", RUST, .20, 1.0, True), "th_boss_recruiter": ("th_chain_warden", TAN, .30, 1.0, True), "th_boss_otherside": ("db_glassmaw", MOONLIT, .30, 1.08, True),
    # the caves
    "th_iron_crust": ("golem_stone_2", RUST, .15, 1.05, True), "th_boss_growing": ("uf_forge_golem", PEAT, .30, 1.0, False), "th_blind_newt": ("ud_newt", REED, .25, 1.05, True), "th_boss_oldeel": ("swamp_cottonmouth", REED, .30, 1.0, True),
}


if __name__ == "__main__":
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
