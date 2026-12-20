#!/usr/bin/env python3
"""Kyle's sea tile, building and prop sheets (claude/underwater_art_prompts.md ST1, PB1, PP1; 9 Dec 2026) -> the game.

    PYTHONPATH=. python3 tools/slice_sea_sheets.py [--preview OUT_DIR]

  ST1  9 ground tiles (3x3, magenta gutters) -> assets/tiles/sea/ground/<name>.png, 512 px, made seamless
  PB1  9 Pearlwatch buildings (3x3)          -> assets/buildings/<name>.png
  PP1  20 props (5x4)                         -> assets/tiles/sea/props/<name>.png
  KC1  17 Kelp creatures (5x4, 3 empty)      -> assets/creatures/<name>.png (claude/underwater_kelp_art_prompts.md)
  KT1  9 Kelp ground tiles (3x3)             -> assets/tiles/sea/ground/<name>.png
  KP1  16 Kelp props and structures (4x4)    -> assets/tiles/sea/props/<name>.png
  CC1  17 Deep Coral creatures (5x4, 3 empty) -> assets/creatures/<name>.png (claude/underwater_coral_art_prompts.md)
  CT1  12 Deep Coral ground tiles (4x3)       -> assets/tiles/sea/ground/<name>.png
  CP1  20 Deep Coral props and structures (5x4) -> assets/tiles/sea/props/<name>.png
  AC1  13 Darklight Abyss creatures (4x4, 3 empty) -> assets/creatures/<name>.png (claude/underwater_abyss_art_prompts.md)
  AT1  12 Darklight Abyss ground tiles (4x3)  -> assets/tiles/sea/ground/<name>.png
  AP1  20 Darklight Abyss props (5x4)         -> assets/tiles/sea/props/<name>.png
  LV2  3 more leviathans (3x1)                -> assets/creatures/lev_*.png

Buildings and props are keyed by magenta-ness (tools/slice_sea_backdrops.key_out), every piece of a sprite kept (a net
between two poles, a lantern on its post), then trimmed to what's left. Sources in assets/source_art/sea/.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from tools.slice_sea_backdrops import key_out, seamless, magentaness

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets/source_art/sea"

TILES = ["sea_lagoon_sand", "sea_lit_sand", "sea_seagrass", "sea_coral_rubble", "sea_reef_rock", "sea_kelp_bed",
         "pw_coral_sand", "pw_beach_grass", "pw_boardwalk"]
BUILDINGS = ["pw_stilt_house", "pw_stilt_house_large", "pw_driftwood_inn", "pw_salvage_yard", "pw_flight_roost",
             "pw_divers_hut", "pw_troll_tide_hut", "pw_castaway_hull", "pw_salvage_boat"]
PROPS = ["pw_lepa_boat", "pw_outrigger", "pw_palm", "pw_palm_cluster", "pw_pearl_basket", "pw_clam_basin",
         "pw_drying_net", "pw_tide_totem", "pw_brass_heap", "pw_lobster_pots", "pw_dive_buoy", "pw_float_lantern",
         "sea_sea_stars", "sea_tube_sponges", "sea_table_coral", "sea_kelp_clump", "sea_anemone_bed", "sea_sea_fan",
         "sea_glow_clam", "sea_barnacle_rock"]

KELP_CREATURES = ["kelp_bladder_jelly", "kelp_kelp_crab", "kelp_frond_ray", "kelp_kelpstrider_murloc",
                  "kelp_murloc_bladdercaller", "kelp_the_drifting_queen", "kelp_hall_moray", "kelp_kelp_lurker",
                  "kelp_coilspawn", "kelp_kelp_stalker", "kelp_seven_fangs", "kelp_silt_eel", "kelp_holdfast_crawler",
                  "kelp_brine_court_myrmidon", "kelp_brine_court_siren", "kelp_brine_court_tidehunter",
                  "kelp_commander_ithrissa"]
KELP_TILES = ["kf_canopy_fronds", "kf_canopy_bladders", "kf_canopy_sunpool", "kf_hall_litter", "kf_kelp_wall",
              "kf_hall_lightfall", "kf_silt", "kf_holdfast_roots", "kf_dark_rock"]
KELP_PROPS = ["kf_air_bell", "kf_air_pump", "kf_supply_platform", "kf_mooring_post", "kf_naga_war_tent",
              "kf_naga_shrine", "kf_court_banner", "kf_ancient_column", "kf_kelp_stalk", "kf_holdfast",
              "kf_gas_bladders", "kf_coilspawn_nest", "kf_murloc_hut", "kf_urchin_barren", "kf_abalone",
              "kf_fallen_stalk"]


def _runs(mask):
    """Index ranges where mask is False (the cells between the magenta gutters)."""
    out, start = [], None
    for i, m in enumerate(mask):
        if not m and start is None:
            start = i
        elif m and start is not None:
            if i - start > 20:
                out.append((start, i))
            start = None
    if start is not None and len(mask) - start > 20:
        out.append((start, len(mask)))
    return out


def tiles(sheet, cols_n=3, rows_n=3):
    a = np.asarray(sheet.convert("RGB")).astype(np.float32)
    bg = magentaness(a) > 150
    cols = _runs(bg.mean(0) > 0.6)
    rows = _runs(bg.mean(1) > 0.6)
    assert len(cols) == cols_n and len(rows) == rows_n, (cols, rows)
    out = []
    for (y0, y1) in rows:
        for (x0, x1) in cols:
            pad = 4
            cell = sheet.crop((x0 + pad, y0 + pad, x1 - pad, y1 - pad)).convert("RGB")
            side = min(cell.size)
            cell = cell.crop((0, 0, side, side)).resize((512, 512), Image.LANCZOS)
            out.append(seamless(cell, band=0.18))
    return out


def _drop_scraps(k, keep=0.12):
    """Bits of the neighbouring cell's sprite that strayed over the line: every detached piece under `keep` of the
    biggest one goes. Real detached parts (a net's poles, a lantern) are far bigger than that."""
    from scipy import ndimage
    a = np.asarray(k).copy()
    lab, n = ndimage.label(a[..., 3] > 40)
    if n > 1:
        sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        big = sizes.max()
        for i, sz in enumerate(sizes, 1):
            if sz < keep * big:
                a[lab == i, 3] = 0
    return Image.fromarray(a, "RGBA")


def _unpink(k):
    """Rope and wood never have blue over green: where they do, it's the magenta seen through a mesh. Pull it back to
    the rope's own brown."""
    a = np.asarray(k).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    over = np.clip((b - g) / 30.0, 0, 1)
    a[..., 0] = r * (1 - over) + np.minimum(r, g * 1.35) * over
    a[..., 2] = b * (1 - over) + (g * 0.6) * over
    a[..., 3] = a[..., 3] * (1 - 0.85 * np.clip((b - g - 60) / 60.0, 0, 1) * (r > 150))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


#: sprites whose mesh shows the magenta through it
MESH = {"pw_drying_net", "pw_lobster_pots"}


def _rim_despill(k, width=6, lift=18):
    """The Kelp sheets' fronds and streamers keep a magenta halo the key can't fully take. Only near the sprite's edge,
    any pixel whose red and blue both stand over its green comes down toward the green, so the art's own violets and
    blues inside the sprite (the Drifting Queen, a siren's shell, the Court's banners) are left alone."""
    from scipy import ndimage
    a = np.asarray(k).astype(np.float32)
    solid = a[..., 3] > 128
    rim = solid & (ndimage.distance_transform_edt(solid) <= width)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    pink = rim & ((np.minimum(r, b) - g) > 12)
    lim = g + lift
    a[..., 0] = np.where(pink, np.minimum(r, lim), r)
    a[..., 2] = np.where(pink, np.minimum(b, lim), b)
    # the thinnest wisps that are still pink after that are halo, not art
    soft = (a[..., 3] <= 128) & ((np.minimum(r, b) - g) > 12)
    a[..., 3] = np.where(soft, 0, a[..., 3])
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


#: Kelp sprites with no violet or blue of their own: the full kelp despill (slice_sea_backdrops.DESPILL)
KELP_GREEN = {"kelp_bladder_jelly", "kelp_kelp_crab", "kelp_frond_ray", "kelp_kelpstrider_murloc",
              "kelp_murloc_bladdercaller", "kelp_hall_moray", "kelp_coilspawn", "kelp_seven_fangs",
              "kelp_holdfast_crawler", "kf_air_pump", "kf_supply_platform", "kf_mooring_post", "kf_kelp_stalk",
              "kf_holdfast", "kf_gas_bladders", "kf_coilspawn_nest", "kf_murloc_hut", "kf_fallen_stalk"}


def _rim_dekey(k, width=4):
    """The Coral's sheets are full of real violet, rose and purple, so the Kelp's rim despill would grey them out. Only
    near the edge, and only where a pixel is close to the key itself (red and blue nearly equal, both well over green),
    the halo is pulled down to the pixel's green, or cleared where it's barely there."""
    from scipy import ndimage
    a = np.asarray(k).astype(np.float32)
    solid = a[..., 3] > 128
    rim = solid & (ndimage.distance_transform_edt(solid) <= width)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    keyish = (np.abs(r - b) < 45) & ((np.minimum(r, b) - g) > 55)
    hit = rim & keyish
    mid = (r + b) / 2
    a[..., 0] = np.where(hit, np.minimum(r, g + 0.35 * (mid - g)), r)
    a[..., 2] = np.where(hit, np.minimum(b, g + 0.55 * (mid - g)), b)
    a[..., 3] = np.where((a[..., 3] <= 128) & keyish, 0, a[..., 3])
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


def _unmix_key(k):
    """Smoke, slime, wisps and ghost-trails are drawn half see-through, so the magenta behind them is mixed into their
    colour all through, not just at the rim. Wherever a pixel leans toward the key itself (red and blue nearly equal and
    well over green), take that much magenta back out: c = a*fg + m*key, so the art's colour is (c - m*key)/(1 - m)
    and its alpha drops by the same m. Real violet is bluer than the key, so it's left alone."""
    a = np.asarray(k).astype(np.float32)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    keyish = np.abs(r - b) < 60
    m = np.clip((np.minimum(r, b) - g) / 255.0 * 1.15, 0, 0.92) * keyish
    keep = 1.0 - m
    a[..., 0] = np.clip((r - m * 255.0) / keep, 0, 255)
    a[..., 1] = np.clip(g / keep, 0, 255)
    a[..., 2] = np.clip((b - m * 255.0) / keep, 0, 255)
    a[..., 3] = al * keep
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


CORAL_CREATURES = ["coral_reef_shark", "coral_wall_grouper", "coral_banded_sea_krait", "coral_ledge_lionfish",
                   "coral_old_hammerhead", "coral_crown_of_thorns_devourer", "coral_bumphead_brute",
                   "coral_garden_octopus", "coral_pallid_polyp", "coral_brine_court_coral_cutter",
                   "coral_mother_thornback", "coral_brine_court_royal_guard", "coral_brine_court_tidecaller",
                   "coral_brine_court_eelmaster", "coral_crowned_eel", "coral_throne_sentinel", "coral_captain_nerezza"]
CORAL_TILES = ["dc_ledge_rock", "dc_coral_rubble", "dc_living_coral", "dc_reef_sand", "dc_garden_bed",
               "dc_garden_sand", "dc_glow_meadow", "dc_old_paving", "dc_black_coral", "dc_court_silt",
               "dc_causeway", "dc_bleached_coral"]
CORAL_PROPS = ["dc_oaren_lightpost", "dc_brain_coral_ring", "dc_trained_fan", "dc_oaren_lantern_shrine",
               "dc_shell_bed", "dc_pillar_coral", "dc_staghorn_thicket", "dc_barrel_sponge", "dc_black_coral_tree",
               "dc_bleached_cluster", "dc_naga_barracks", "dc_spawning_pen", "dc_guard_post", "dc_weapon_rack",
               "dc_sythara_statue", "dc_throne_door", "dc_causeway_pillar", "dc_anemone_garden", "dc_giant_clam",
               "dc_coral_overhang"]
ABYSS_CREATURES = ["abyss_abyssal_lanternfish", "abyss_gulper_eel", "abyss_vent_crawler", "abyss_darklight_siphonophore",
                   "abyss_drowned_deepcaller", "abyss_smoker_elemental", "abyss_the_vent_king", "abyss_trench_hagfish",
                   "abyss_whisperspawn", "abyss_drowned_thrall", "abyss_whisper_wisp", "abyss_trench_horror",
                   "abyss_the_hollow_diver"]
ABYSS_TILES = ["ab_glow_silt", "ab_glow_meadow", "ab_glow_coral_rock", "ab_bacterial_mat", "ab_vent_basalt",
               "ab_mineral_crust", "ab_vent_ash", "ab_tube_worm_bed", "ab_trench_rock", "ab_whisper_silt",
               "ab_oaren_paving", "ab_bone_ooze"]
ABYSS_PROPS = ["ab_black_smoker", "ab_vent_cluster", "ab_ore_vent", "ab_tube_worms", "ab_vent_rock", "ab_sea_pen",
               "ab_glow_anemones", "ab_glow_fan", "ab_glass_sponge", "ab_deep_clam", "ab_trench_ledge",
               "ab_bones_helmet", "ab_figurehead", "ab_whispering_crack", "ab_dead_veil", "ab_lantern_door",
               "ab_dark_lightpost", "ab_fallen_lightpost", "ab_oaren_ring", "ab_oaren_shrine"]
#: half see-through art (smoke, slime, wisps, ghost-trails): the magenta is unmixed all through, not just at the rim
SMOKY = {"abyss_whisper_wisp", "abyss_smoker_elemental", "abyss_trench_hagfish", "abyss_darklight_siphonophore",
         "abyss_the_hollow_diver", "abyss_drowned_deepcaller", "abyss_drowned_thrall", "abyss_trench_horror",
         "abyss_whisperspawn", "abyss_gulper_eel", "ab_dead_veil"}
#: the hidden maps' bosses (claude/underwater_hidden_boss_prompts.md, Kyle's SS1 and SS2, 10 Dec 2026), in draw order
HIDDEN_BOSSES_1 = ["ss_moha_moha", "ss_abaia", "ss_bakunawa", "ss_dalisay", "ss_umibozu", "ss_isonade"]
HIDDEN_BOSSES_2 = ["ss_taniwha", "ss_ponaturi_matriarch", "ss_bloop", "ss_hadal_king", "ss_deepest_light",
                   "ss_pressure_wraith"]
SMOKY |= {"ss_pressure_wraith", "ss_deepest_light", "ss_ponaturi_matriarch", "ss_abaia"}
#: the Coral's and the Abyss's sheets are full of real violet, rose and purple: the key-only rim cleanup
CORAL_NAMES = (set(CORAL_CREATURES) | set(CORAL_PROPS) | set(ABYSS_CREATURES) | set(ABYSS_PROPS)
               | (set(HIDDEN_BOSSES_1) | set(HIDDEN_BOSSES_2)) - {"ss_abaia", "ss_moha_moha"})
#: (the turtle's coral and the eel's weed have no real violet in them, so they take the full rim despill)
#: the five dungeons' bosses (claude/sea_dungeon_boss_prompts.md, Kyle's DG1-DG5, 11 Dec 2026), 4 x 2, in draw order
#: the three more leviathans (Kyle's LV2, 11 Dec 2026): 3 x 1 -> assets/creatures/<name>.png
LEVIATHAN_SHEETS = {"lv2_leviathans.png": ["lev_walking_hill", "lev_bell_mother", "lev_boiling_fist"]}
#: the sea caves' twelve bosses (Kyle's SB1, 11 Dec 2026; claude/sea_caves_art_prompts.md): 4 x 3
CAVE_BOSS_SHEETS = {"sb1_cave_bosses.png": [
    "seacave_old_bluejaw", "seacave_mrrgle", "seacave_sleeping_note", "seacave_gaspgill",
    "seacave_bloated_one", "seacave_listener", "seacave_bleached_matron", "seacave_glowing_count",
    "seacave_pallid_heart", "seacave_gnawmaw", "seacave_morrow", "seacave_what_ate_the_whale"]}
DUNGEON_SHEETS = {
    "dg1_drowned_fleet.png": ["dg_bosun_corrigan", "dg_weeping_figurehead", "dg_old_grindtooth", "dg_number_nine",
                              "dg_ezra_vane", "dg_drowned_chaplain", "dg_the_tallyman", "dg_admiral_grey"],
    "dg2_tide_spire.png": ["dg_spire_captain_nethiss", "dg_hisska", "dg_holdfast_colossus", "dg_siren_lyssara",
                           "dg_tidehunter_vashaal", "dg_column_warden", "dg_lady_iskarra", "dg_spire_ward_stone"],
    "dg3_coral_throne.png": ["dg_gate_captain_zhaal", "dg_eelmaster_ssorvek", "dg_tidecaller_nyssa",
                             "dg_coral_executioner", "dg_court_sorceress_ilvaree", "dg_first_sentinel",
                             "dg_prince_thalassar", "dg_queen_sythara"],
    "dg4_black_chimneys.png": ["dg_chimney_mother", "dg_smoulderheart", "dg_sefa_tuilagi", "dg_gulper_king",
                               "dg_long_chain", "dg_deepglass_warden", "dg_kettleheart", "dg_scald_sprite"],
    "dg5_drowned_lantern.png": ["dg_door_warden", "dg_lamplighter", "dg_dimmed_chorister", "dg_hollow_archivist",
                                "dg_keeper_who_stayed", "dg_thrall_mother", "dg_elder_unlit_light",
                                "dg_first_lantern"],
}
#: the naga sheets and the Oaren's are full of real violet: the key-only rim cleanup; the see-through ones unmix
CORAL_NAMES |= set(DUNGEON_SHEETS["dg2_tide_spire.png"] + DUNGEON_SHEETS["dg3_coral_throne.png"]
                   + DUNGEON_SHEETS["dg5_drowned_lantern.png"])
SMOKY |= {"dg_ezra_vane", "dg_long_chain", "dg_smoulderheart", "dg_kettleheart", "dg_scald_sprite"}
#: the sea mounts (Kyle's SM1 and SM2, 11 Dec 2026): 4 x 4, a column per mount, rows facing down, left, right, up,
#: written to assets/mounts/<id>_<facing>.png. The manta's side rows came out as a whale, so its left and right are its
#: top-down front view turned on the spot (it's seen from above, so a turned manta is still a manta).
MOUNT_SHEETS = {
    "sm1_deepcaller_mounts.png": ["deepcallers_green_sea_turtle", "deepcallers_bottlenose_dolphin",
                                  "deepcallers_salvage_skiff", "deepcallers_tame_reef_shark"],
    "sm2_oaren_mounts.png": ["oaren_great_seahorse", "oaren_lantern_jellyfish", "oaren_whale_calf",
                             "oaren_glowing_manta"],
}
FACINGS = ("down", "left", "right", "up")
TURNED = {"oaren_glowing_manta"}
CORAL_NAMES |= {f"{m}_{f}" for ms in MOUNT_SHEETS.values() for m in ms for f in FACINGS}
SMOKY |= {f"oaren_lantern_jellyfish_{f}" for f in FACINGS}
#: LV2: the Bell Mother is see-through and the Fist's claws steam; the Fist's rainbow plates carry real violet and rose
SMOKY |= {"lev_bell_mother", "lev_boiling_fist"}
CORAL_NAMES |= {"lev_boiling_fist"}
#: SB1: the see-through and glowing ones keep their soft edges; the violet and rose in the coral ones are real
SMOKY |= {"seacave_bloated_one", "seacave_glowing_count", "seacave_pallid_heart", "seacave_listener"}
CORAL_NAMES |= {"seacave_pallid_heart", "seacave_glowing_count", "seacave_bleached_matron", "seacave_gnawmaw"}


def grid(sheet, cols, rows, names=None):
    w, h = sheet.width / cols, sheet.height / rows
    out = []
    for r in range(rows):
        for c in range(cols):
            cell = sheet.crop((int(c * w), int(r * h), int((c + 1) * w), int((r + 1) * h)))
            name = names[len(out)] if names and len(out) < len(names) else None
            if name is None and names:
                break
            k = _drop_scraps(key_out(cell, feather=2, despill=30 if name in KELP_GREEN else None))
            if name in SMOKY:
                k = _unmix_key(k)
            if name in CORAL_NAMES:
                k = _rim_dekey(k)
            elif names:
                k = _rim_despill(k)
            bb = k.getbbox()
            out.append(k.crop(bb) if bb else k)
    return out


def _pw_despill(k):
    """Pearlwatch's sheets (PB1 buildings, PP1 props) came out of the key magenta-saturated (Kyle, 20 Dec 2026: "A lot of
    props are magenta saturated for pearlwatch"): thatch, rope, palm fronds and the roost all carried a pink cast, and
    grid() gave them no despill because they're sliced without names. The rim despill the Kelp gets, then anything
    still magenta anywhere in the sprite (red and blue both well over green) goes to its own grey. Nothing in
    Pearlwatch's set is really magenta; the coral on the same sheet is, which is why this is for pw_ names only."""
    k = _rim_despill(k)
    a = np.asarray(k).astype(np.float32)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    mag = (al > 8) & ((np.minimum(r, b) - g) > 18)
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    for ch in range(3):
        a[..., ch] = np.where(mag, lum, a[..., ch])
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


def pearlwatch():
    """Reslice only Pearlwatch's buildings and props (python3 tools/slice_sea_sheets.py --pearlwatch)."""
    for name, im in zip(BUILDINGS, grid(Image.open(SRC / "sea_pb1.png"), 3, 3)):
        _pw_despill(im).save(ROOT / f"assets/buildings/{name}.png")
    pd = ROOT / "assets/tiles/sea/props"
    for name, im in zip(PROPS, grid(Image.open(SRC / "sea_pp1.png"), 5, 4)):
        if not name.startswith("pw_"):
            continue
        im = _pw_despill(im)
        if name in MESH:
            im = _unpink(im)
        im.save(pd / f"{name}.png")


def main(preview=None):
    made = {}
    td = ROOT / "assets/tiles/sea/ground"
    td.mkdir(parents=True, exist_ok=True)
    for name, im in zip(TILES, tiles(Image.open(SRC / "sea_st1.png"))):
        im.save(td / f"{name}.png")
        made[name] = im
    for name, im in zip(BUILDINGS, grid(Image.open(SRC / "sea_pb1.png"), 3, 3)):
        im = _pw_despill(im)
        im.save(ROOT / f"assets/buildings/{name}.png")
        made[name] = im
    pd = ROOT / "assets/tiles/sea/props"
    pd.mkdir(parents=True, exist_ok=True)
    for name, im in zip(PROPS, grid(Image.open(SRC / "sea_pp1.png"), 5, 4)):
        if name.startswith("pw_"):
            im = _pw_despill(im)
        if name in MESH:
            im = _unpink(im)
        im.save(pd / f"{name}.png")
        made[name] = im
    for name, im in zip(KELP_TILES, tiles(Image.open(SRC / "kt1_tiles.png"))):
        im.save(td / f"{name}.png")
        made[name] = im
    for name, im in zip(KELP_PROPS, grid(Image.open(SRC / "kp1_props.png"), 4, 4, KELP_PROPS)):
        im.save(pd / f"{name}.png")
        made[name] = im
    cd = ROOT / "assets/creatures"
    for name, im in zip(KELP_CREATURES, grid(Image.open(SRC / "kc1_creatures.png"), 5, 4, KELP_CREATURES)):
        im.save(cd / f"{name}.png")
        made[name] = im
    for name, im in zip(CORAL_TILES, tiles(Image.open(SRC / "ct1_tiles.png"), 4, 3)):
        im.save(td / f"{name}.png")
        made[name] = im
    for name, im in zip(CORAL_PROPS, grid(Image.open(SRC / "cp1_props.png"), 5, 4, CORAL_PROPS)):
        im.save(pd / f"{name}.png")
        made[name] = im
    for name, im in zip(CORAL_CREATURES, grid(Image.open(SRC / "cc1_creatures.png"), 5, 4, CORAL_CREATURES)):
        im.save(cd / f"{name}.png")
        made[name] = im
    for name, im in zip(ABYSS_TILES, tiles(Image.open(SRC / "at1_tiles.png"), 4, 3)):
        im.save(td / f"{name}.png")
        made[name] = im
    for name, im in zip(ABYSS_PROPS, grid(Image.open(SRC / "ap1_props.png"), 5, 4, ABYSS_PROPS)):
        im.save(pd / f"{name}.png")
        made[name] = im
    for name, im in zip(ABYSS_CREATURES, grid(Image.open(SRC / "ac1_creatures.png"), 4, 4, ABYSS_CREATURES)):
        im.save(cd / f"{name}.png")
        made[name] = im
    for src, names in (("ss1_hidden_bosses.png", HIDDEN_BOSSES_1), ("ss2_hidden_bosses.png", HIDDEN_BOSSES_2)):
        for name, im in zip(names, grid(Image.open(SRC / src), 3, 2, names)):
            im.save(cd / f"{name}.png")
            made[name] = im
    md = ROOT / "assets/mounts"
    for src, mounts in MOUNT_SHEETS.items():
        if (SRC / src).exists():
            names = [f"{m}_{f}" for f in FACINGS for m in mounts]
            cut = dict(zip(names, grid(Image.open(SRC / src), 4, 4, names)))
            for m in TURNED & set(mounts):
                front = cut[f"{m}_down"]
                cut[f"{m}_left"] = front.rotate(-90, expand=True)
                cut[f"{m}_right"] = front.rotate(90, expand=True)
            for name, im in cut.items():
                im.save(md / f"{name}.png")
                made[name] = im
    for src, names in CAVE_BOSS_SHEETS.items():
        if (SRC / src).exists():
            for name, im in zip(names, grid(Image.open(SRC / src), 4, 3, names)):
                im.save(cd / f"{name}.png")
                made[name] = im
    for src, names in LEVIATHAN_SHEETS.items():
        if (SRC / src).exists():
            for name, im in zip(names, grid(Image.open(SRC / src), 3, 1, names)):
                im.save(cd / f"{name}.png")
                made[name] = im
    for src, names in DUNGEON_SHEETS.items():
        if (SRC / src).exists():
            for name, im in zip(names, grid(Image.open(SRC / src), 4, 2, names)):
                im.save(cd / f"{name}.png")
                made[name] = im
    print(f"{len(TILES) + len(KELP_TILES) + len(CORAL_TILES) + len(ABYSS_TILES)} tiles, {len(BUILDINGS)} buildings, {len(PROPS) + len(KELP_PROPS) + len(CORAL_PROPS) + len(ABYSS_PROPS)} props, "
          f"{len(KELP_CREATURES) + len(CORAL_CREATURES) + len(ABYSS_CREATURES)} creatures")
    if preview:
        sheet = Image.new("RGBA", (8 * 160, 25 * 170), (50, 60, 70, 255))
        for i, (n, im) in enumerate(made.items()):
            t = im.convert("RGBA")
            s = 150 / max(t.size)
            t = t.resize((max(1, int(t.width * s)), max(1, int(t.height * s))))
            sheet.alpha_composite(t, ((i % 8) * 160 + 5, (i // 8) * 170 + 5))
        sheet.convert("RGB").save(preview)
        print("preview", preview)


if __name__ == "__main__":
    if "--pearlwatch" in sys.argv:
        pearlwatch()
    else:
        main(sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None)
