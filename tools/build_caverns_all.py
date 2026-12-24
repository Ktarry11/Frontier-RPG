#!/usr/bin/env python3
"""The Caverns of Time's builders in the one order that works, start to finish (as tools/build_silithus_all.py).

    PYTHONPATH=. python3 tools/build_caverns_all.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools import build_silithus_all as A  # noqa: E402

A.STEPS = [["build_caverns_content.py"], ["build_long_lodge.py"], ["build_long_hunt_shelf.py"], ["build_caverns_deeps.py"], ["build_caverns_bosses.py"], ["build_caverns_crafting.py"], ["reprice_materials.py"], ["price_intermediates.py"], ["build_caverns_towns.py"], ["build_sea_exalted.py"], ["build_caverns_quests.py"],
           ["spread_boss_loot.py", "--write"], ["vary_clones.py", "--write"], ["build_epic_drops.py"], ["build_item_effects.py"],
           ["build_atlas_abilities.py"], ["build_collection.py", "--write"], ["vary_clones.py", "--write"], ["build_dungeon_sets.py"], ["build_heroic_rewards.py"], ["build_late_gem_patterns.py"], ["build_raid_atlas_lore.py"]]

if __name__ == "__main__":
    sys.exit(A.main())
