#!/usr/bin/env python3
"""The legendary set pieces for your town, and the names of the zones whose quests earn them.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_legendary_setpieces.py

Kyle, 12 Dec 2026: "for 'legendary' external props we can have ones that are set pieces (one per zone)... Like
special trees or art", "that set piece could be earned from finishing quests", and "So if a zone has 100 quests, only
80 need to be done for set piece."

The pieces are one-off landmarks from the world (screened by counting every visible zone's landmarks, and picked by
eye: claude/legendary_setpieces_screen.md). Each belongs to the zone whose quests earn it: its own zone, or the zone a
cave or subzone hangs off. The first piece of a zone is earned at 80% of its quests, the second at all of them
(world/achievements.py). Pieces with a faction's symbols are left out (the town is factionless).

Writes data/achievements/zones.json: {"zones": {quest zone slug: display name}, "setpieces": {slug: [piece]}}.
Hidden zones are never named here.
"""
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

#: zone -> pieces, best first (the screen's picks; claude/legendary_setpieces_screen.md)
PICK = {
 "Moonglade": ["mg_blossom_tree", "mg_dreaming_arch", "mg_twisted_tree", "mg_moonstone_ring", "mg_moonstone",
               "mg_sunken_stone", "mg_shrine_of_remulos"],
 "Amberleaf Glade": ["dh_wardstone_lit"],
 "Ashenvale East": ["ashx_shattered_orc_statue", "ashx_twilight_stone"],
 "Ashenvale West": ["stone_archway"],
 "Astranaar": ["ash_sleeping_nightsaber"],
 "Aurelion": ["ae_crystal_tree", "ae_colossus", "ae_crystal_memorial"],
 "Badlands South": ["dino_skeleton"],
 "Central Barrens": ["den_sword_stone"],
 "Deadwind East": ["dw_elder_tree", "dw_sundial", "dw_ferris_wheel"],
 "Duskfall Woods": ["dh_lightwell_lit", "dh_rune_circle"],
 "Echo Isles": ["jungle_idol", "sunken_totem", "overgrown_ruin"],
 "Feathermoon Stronghold": ["fm_huntress_statue", "fe_bigleaf_maple", "fm_moon_garden", "fm_owl_pillar"],
 "Firstlight Spire": ["dh_runed_obelisk", "dh_garden_arch"],
 "Grom's Rest": ["ashx_corrupt_ancient_tree"],
 "Hearthglen": ["strat_fountain", "hg_organ"],
 "Kael's Bastion": ["bud_obelisk"],
 "Lastlight": ["ff_lit_shrine"],
 "Loftwood": ["cs_bough_swing", "cs_leaf_chimes", "cs_branch_shrine"],
 "Lumen Reach": ["cs_spell_pedestal", "cs_spiral_topiary", "cs_tub_tree", "cs_earthborn_garden"],
 "Narache": ["na_orchard_heart", "mu_floating_stones"],
 "Rootmother's Hollow": ["cs_root_heart", "cs_root_arch", "cs_amber_sap_pool"],
 "Rootwater Isle": ["wt_root_arch", "wt_root_coral"],
 "The Salt Road": ["si_tent_market", "si_camel_resting"],
 "The Drowned Dunes": ["si_buried_tower", "si_tent_large", "si_unjoined_mound"],
 "The Hivelands": ["si_word_wall", "si_hive_crystal_large", "si_hive_chimney"],
 "The Lakkari Basin": ["vy_rune_pillar_lit"],
 "The Terror Run": ["ent_runed_waygate"],
 "Fire Plume Ridge": ["st_cinder_cone"],
 "Stonetalon East": ["st_wind_spire", "st_sequoia_rootplate", "st_rim_cairn"],
 "The Celestial Expanse": ["sk_giant_sword", "kh_earth_core", "sk_float_ruin"],
 "The Fading Firmament": ["ff_giant_hand", "ff_last_tree", "ff_toy_bird"],
 "The Forgotten Coast": ["fe_sea_stack", "fe_fallen_column"],
 "The Gilded Canopy": ["cs_tree_shrine", "cs_stone_ring"],
 "The Glimmerpools": ["cs_sap_column", "cs_glow_moss_curtain"],
 "The Golem Vault": ["kh_ancestor_statue"],
 "The Hearthdeep": ["vy_storm_altar"],
 "The High Wilderness": ["fe_resin_tree", "fe_resin_spire", "st_grim_stone_circle"],
 "The Quillboar Ground": ["mu_red_rocks_spire", "mu_palemane_rock", "mu_rising_kodo", "mu_great_bramble"],
 "The Old Workings": ["cs_gem_aquamarine_blades"],
 "The Seam Heart": ["cs_gem_sapphire_pillar", "cs_gem_violet_burst", "cs_gem_amethyst_blades"],
 "The Sunward Crown": ["sk_wellspring", "vy_lightning_spire", "sk_rune_ring", "ae_dais"],
 "The Twin Colossals": ["fe_dream_sapling", "fe_dream_bough"],
 "The White Expanse": ["sk_ancient_arch", "cs_open_shrine", "cs_wayside_altar"],
 "Timbermaw Hold": ["tm_hive_tree", "tm_ancestor_shrine"],
 "Timbermaw Tunnel": ["ash_mossy_spire"],
 "Western Mulgore": ["wm_kodo_rock"],
 "Winterspring North": ["ps_frozen_dead_tree"],
}
#: a few pieces read better with a name of their own than with their file's
NAMES = {"mg_blossom_tree": "Moonglade Blossom Tree", "mg_dreaming_arch": "The Dreaming Arch",
         "den_sword_stone": "The Sword in the Stone", "dw_ferris_wheel": "The Stopped Wheel",
         "ff_giant_hand": "The Giant's Hand", "dino_skeleton": "Ancient Beast Skeleton",
         "fe_dream_bough": "The Dream Bough", "tm_hive_tree": "The Honey Tree", "mg_shrine_of_remulos": "Shrine of the Dreamer",
         "sk_giant_sword": "The Fallen Blade", "hg_organ": "The Chapel Organ", "strat_fountain": "Old Fountain",
         "si_tent_market": "Caravan Market Tent", "si_camel_resting": "The Resting Camel", "si_buried_tower": "The Drowned Tower",
         "si_tent_large": "The Long Tent", "si_unjoined_mound": "A Quiet Mound", "si_word_wall": "The Wall of First Words",
         "si_hive_crystal_large": "Hive Crystal", "si_hive_chimney": "Hive Chimney", "vy_rune_pillar_lit": "Lit Titan Pillar",
         "ent_runed_waygate": "Runed Waygate", "st_cinder_cone": "Little Fire Plume",
         "ash_sleeping_nightsaber": "The Sleeping Nightsaber", "ae_colossus": "The Colossus"}
PREFIX = re.compile(r"^(mg|dh|ashx|ash|ae|dw|fm|fe|hg|bud|ff|cs|na|mu|wt|st|sk|kh|vy|tm|wm|ps|strat|den)_")


def _name(pid):
    if pid in NAMES:
        return NAMES[pid]
    return PREFIX.sub("", pid).replace("_", " ").title()


def main():
    import pygame
    pygame.init()
    pygame.display.set_mode((10, 10))
    from tools.shot_world import _state
    from ui.screens.overworld_screen import OverworldScreen
    from world.zone_keys import zone_key
    from world.hidden_zones import is_hidden
    from world.quest_manager import get_quest_manager
    zm = OverworldScreen(_state(pygame.display.get_surface())).zone_manager
    quest_zones = {getattr(q, "zone", None) for q in get_quest_manager().quests.values()} - {None}
    names = {}
    for zname in zm.zones:
        k = zone_key(zname)
        if k in quest_zones and not is_hidden(zname):
            names.setdefault(k, zname)
    # where every landmark's art lives, and how big it's drawn there
    art = {}
    for zname in zm.zones:
        tm = zm.get_zone_by_name(zname)
        for lm in getattr(tm, "landmarks", []) or []:
            key = lm.get("sprite_key") or ""
            base = key.rsplit("/", 1)[-1].rsplit(".", 1)[0]
            art.setdefault(base, (key, lm.get("width_tiles"), lm.get("height_tiles")))
    pieces = {}
    for zname, ids in PICK.items():
        tm = zm.get_zone_by_name(zname)
        slug = zone_key(zname)
        if slug not in names:
            reg = getattr(tm, "region", None)
            slug = zone_key(reg) if reg else slug
        if slug not in names:
            print(f"  !! {zname}: no quest zone to earn it in")
            continue
        for pid in ids:
            if pid not in art:
                print(f"  !! {pid}: no art found")
                continue
            path, w, h = art[pid]
            # never drawn taller than its picture allows in town (34 px a tile, the catalogue's rule), however big the
            # world draws it
            from PIL import Image
            with Image.open(ROOT / path) as im:
                cap = im.height / 34.0
            pieces.setdefault(slug, []).append({"id": f"lg_{pid}", "name": _name(pid), "sprite": path,
                                                "height": round(min(float(h), cap), 1), "from": zname})
    out = ROOT / "data" / "achievements" / "zones.json"
    out.write_text(json.dumps({"_about": "Written by tools/build_legendary_setpieces.py.", "zones": names,
                               "setpieces": pieces}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(names)} quest zones, {sum(len(v) for v in pieces.values())} set pieces in {len(pieces)} zones -> {out}")


if __name__ == "__main__":
    main()
