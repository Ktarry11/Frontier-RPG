#!/usr/bin/env python3
"""Build the town's prop catalogue (data/town/catalog_props.json) from the game's own prop art.

    PYTHONPATH=. python3 tools/build_town_catalog.py

Kyle, 11 Dec 2026: "Most of these we already have" (props), and "Don't use low quality building art either". So a
prop is taken only if its picture is at least as tall as it'll be drawn (DRAW tiles x PX_PER_TILE), never stretched
past its own resolution, and only if it carries no faction, gore or corruption (BAD). Kyle's eye went over the rest
on 11 Dec 2026; EXCLUDE drops the ones that read wrong in a settler's town. The order is stable: same input, same
catalogue.

Each prop: {"id", "name", "sprite", "height" (tiles drawn), "solid", "tab", "style": None, "mirror": bool}.
Signs with lettering don't mirror (it would come out backwards).
"""
import glob
import json
import os
import re
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)

PX_PER_TILE = 34
#: keyword -> (tiles drawn, tab, solid share)
DRAW = {"lamp": (2.5, "street", 0.2), "lantern": (2, "street", 0.2), "bench": (1.2, "street", 0.6),
        "fence": (1.5, "street", 0.5), "well": (3, "street", 0.4), "cart": (2, "street", 0.5),
        "stall": (3, "street", 0.4), "sign": (2, "street", 0.2), "statue": (3.5, "street", 0.3),
        "crate": (1.2, "street", 0.6), "barrel": (1.3, "street", 0.6), "brazier": (2, "street", 0.3),
        "fountain": (3, "street", 0.5), "trough": (1.2, "street", 0.6), "haystack": (2, "street", 0.5),
        "woodpile": (1.5, "street", 0.5), "anvil": (1.2, "street", 0.6), "bridge": (2, "street", 0.0),
        "post": (2, "street", 0.2), "tree": (7, "nature", 0.15), "bush": (1.8, "nature", 0.4),
        "flower": (1, "nature", 0.0), "boulder": (2, "nature", 0.5), "rock": (2.2, "nature", 0.5),
        "fern": (1.5, "nature", 0.0), "hedge": (1.5, "nature", 0.6), "log": (1.5, "nature", 0.5),
        "stump": (1.5, "nature", 0.5), "mushroom": (1.5, "nature", 0.3), "shroom": (2, "nature", 0.3),
        "reed": (2, "nature", 0.0), "lil": (1, "nature", 0.0), "grass": (1, "nature", 0.0), "vine": (2, "nature", 0.0),
        "crystal": (2.5, "nature", 0.4),
        # 26 Dec 2026
        "table": (1.5, "street", 0.6), "chair": (1.3, "street", 0.4), "basket": (1, "street", 0.4), "boat": (2.2, "street", 0.6), "skiff": (2.2, "street", 0.6),
        "kiln": (2.4, "street", 0.6), "loom": (2, "street", 0.6), "telescope": (2.4, "street", 0.4), "clock": (2.8, "street", 0.4), "shelf": (2.2, "street", 0.6),
        "arch": (3.5, "street", 0.2), "garden": (2, "nature", 0.4), "topiary": (2.4, "nature", 0.4), "palm": (5, "nature", 0.15), "cactus": (2.6, "nature", 0.4),
        "candle": (1.4, "street", 0.2), "jar": (1.2, "street", 0.5), "pot": (1.2, "street", 0.5), "net": (1.6, "street", 0.4), "bell": (2.2, "street", 0.4)}
BAD = (r"orc|horde|scourge|fel|curse|blood|skull|ritual|mask|naga|satyr|codex|^mu_|bone|corrupt|charred|burn|"
       r"overturned|fallen_light|web|void|drowned|totem|gore|tendril|sinew|stain|chain|fibre|dead|plague|blight|"
       r"cult|kodo|grim|ogre|furbolg|troll|demon|banner")
NO_MIRROR = r"sign"
#: picked out by eye on 11 and 26 Dec 2026: faction colours, gore, menace, wrecks, things that only mean something where they came from, and Lost
#: Property's things from Earth, which stay in Lost Property. By name, so that new art can't shift what's left out (it used to be by number, and did)
EXCLUDE = set("""
ab_dark_lightpost ab_interrogation_chair ab_lantern_door ab_vent_rock bh_fire_basket bs_grass_fire_a bs_grass_fire_b bs_grass_fire_c cen_arch
cen_fallen_palm cv_court_fountain cv_lighthouse_lamp cv_tide_rocks dc_guard_post dc_sythara_statue dh_boat_stair dh_lightwell_lit dh_wrecked_skiff
dw_eye_mushrooms dw_floating_rock dw_glow_crater dw_stable_ruin dw_stopped_rockslide dw_teeth_flower ek_scarlet_crates ff_artillery_post
ff_crystal_crater ff_wrecked_skiff gob_dynamite_crate gob_rocket_crates kw_lamp_house lk_lightbridge_h lk_lightbridge_pylon lk_lightbridge_v
loot_crate_barrel lp_grandfather_clock lp_rocking_horse lp_street_lamp lp_teddy_shelf na_barrel_brazier na_candle_ring na_dark_brazier na_hook_tree
na_tool_table ps_fallen_lantern sg_blackrock_gate st_rim_thorn_fence st_venture_sign stv_boat_wreck stv_tusk_arch sun_crushed_statue sun_silenced_bell
tau_hitching_post tf_drift_haystack tiragarde_war_table twisted_root_arch uc_bench uc_operating_table uc_stall_bottles
""".split())


def candidates():
    out = []
    for f in glob.glob("assets/tiles/*/props/*.png"):
        n = f.split("/")[-1].lower()
        if re.search(BAD, n):
            continue
        k = next((k for k in DRAW if k in n), None)
        if not k:
            continue
        try:
            with Image.open(f) as im:
                h = im.height
        except OSError:
            continue
        if h >= DRAW[k][0] * PX_PER_TILE:
            out.append((k, f, h))
    out.sort()
    return out


#: names the file's own name doesn't make
NAMES = {"dm_bench_r": "Cracked Bench", "dm_bench_w": "Draped Bench", "dm_lamp_r": "Broken Moon Lamp", "dm_lamp_w": "Moon Lamp", "dm_fountain_r": "Dry Garden Fountain", "dm_fountain_w": "Garden Fountain",
         "palm_cluster": "Palm Clump", "palm_lean_a": "Leaning Palm", "palm_lean_b": "Leaning Palm, the Other Way", "stv_palm_young": "Young Palms", "uf_ilvane_anvil": "Mason's Anvil", "gz_crystal_crewman": "Crystal Crewman",
         "sea_table_coral": "Table Coral", "stv_ships_bell": "Ship's Bell", "ash_archery_butts": "Row of Archery Butts", "ds_jars_baskets": "Clay Jars", "cs_mismatched_chairs": "Chairs Round a Fire", "cv_boat_on_swell": "Boat on a Swell",
         "murloc_hut_basket": "Fisher's Hut", "murloc_hut_net": "Net-Mender's Hut", "dh_lightwell_dark": "Quiet Lightwell", "kw_stub_fence": "Candle Fence", "kw_stub_shelf": "Candle Shelf", "ab_officer_chair": "Officer's Chair",
         "cv_antler_chair": "Antler Chair", "dm_chair": "Tall Chair", "ps_elven_arch": "Pale Arch", "fw_highborne_arch": "Violet Arch", "fe_highborne_arch": "White Arch", "kw_lamp_house": "Lamp House", "wt_fork_boulders": "Boulder in a Fork"}


def nice(path):
    if Path(path).stem in NAMES:
        return NAMES[Path(path).stem]
    stem = Path(path).stem
    stem = re.sub(r"^[a-z]{1,4}_", "", stem)
    stem = re.sub(r"_(a|b|c|\d+)$", "", stem)
    return stem.replace("_", " ").title()


def waiting():
    """New art that nobody's looked at yet: neither in the catalogue nor left out of it (tools/qa_kept_up.py)."""
    have = {p["sprite"] for p in json.loads((ROOT / "data/town/catalog_props.json").read_text(encoding="utf-8"))["props"]}
    return [f for _k, f, _h in candidates() if f not in have and Path(f).stem not in EXCLUDE]


def build():
    out = ROOT / "data/town/catalog_props.json"
    was = {p["id"]: p["name"] for p in json.loads(out.read_text(encoding="utf-8"))["props"]} if out.exists() else {}
    props, seen = [], {}
    for k, f, _h in candidates():
        if Path(f).stem in EXCLUDE:
            continue
        tiles, tab, solid = DRAW[k]
        name = was.get("p_" + Path(f).stem)                         # what it's called already, so that nothing's renamed under anybody
        if name is None or Path(f).stem in NAMES:
            base = nice(f)
            name, n = base, 1
            while name in seen or name in was.values():
                n += 1
                name = f"{base} {n}"
        seen[name] = 1
        props.append({"id": "p_" + Path(f).stem, "name": name, "sprite": f, "height": tiles, "solid": solid,
                      "tab": tab, "style": None, "mirror": not re.search(NO_MIRROR, f.split("/")[-1])})
    out.write_text(json.dumps({"_about": "Built by tools/build_town_catalog.py; don't edit by hand.",
                               "props": props}, indent=1) + "\n", encoding="utf-8")
    return props


if __name__ == "__main__":
    p = build()
    from collections import Counter
    print(len(p), Counter(x["tab"] for x in p))
