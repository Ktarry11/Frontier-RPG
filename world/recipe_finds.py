"""Recipes you find in a particular place: a rare's or a boss's own pattern, or one tucked into a hidden cache.

Kyle, 2 Dec 2026: "most of it is from open world, auction house maybe, hidden vendors...bosses dungeons, even quest
rewards" and "People should be rewarded for exploring!"

entities/recipe_drops.py hands a drop-source recipe to any mob of the right level, which is fair but anonymous: a
pattern found on a wolf in the Barrens could as well have come off a kobold in Elwynn. A recipe listed here belongs
to a place as well. A rare or a cave's boss carries its own pattern (RARE_CHANCE), a dungeon boss its own
(BOSS_CHANCE), and a third or so of the hidden caches hold a pattern beside their gear. The ones for rare and epic
gear leave the anonymous pool, so the place is where you get them, or now and then the auction house; the rest can
still turn up anywhere, at the anonymous pool's long odds.

data/professions/recipe_finds.json is written by tools/build_recipe_finds.py: {"creatures": {name: recipe id},
"caches": {secret id: recipe id}}, and "raids": {raid id: [recipe ids]} by tools/build_raid_crafting.py. Nothing here says where anything is to the player; the scroll simply drops.
"""
import json
import random
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "data" / "professions" / "recipe_finds.json"

#: a rare or a cave's boss: one kill in four (they respawn slowly, and nobody farms a rare for long)
RARE_CHANCE = 0.25
#: a dungeon boss: one run in eight, one in four on heroic
BOSS_CHANCE = 0.125

_DATA = None


def data():
    global _DATA
    if _DATA is None:
        try:
            _DATA = json.loads(PATH.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _DATA = {"creatures": {}, "caches": {}}
    return _DATA


def found_ids():
    """Every recipe that belongs to a place (a raid's pool counts: world/raid.roll_pattern)."""
    d = data()
    return set(d.get("creatures", {}).values()) | set(d.get("caches", {}).values()) \
        | {rid for ids in d.get("raids", {}).values() for rid in ids}


def raid_pool(raid_id):
    """The patterns a raid's bosses and trash drop now and then (tools/build_raid_crafting.py)."""
    return list(data().get("raids", {}).get(raid_id, []))


def exclusive_ids():
    """The placed patterns for rare and epic gear: only their places give them (and the auction house, now and then)."""
    return set(data().get("exclusive", []))


def roll_creature(enemy, heroic=False, rng=random):
    """The recipe id this creature's own pattern drops on this kill, or None."""
    rid = data().get("creatures", {}).get(getattr(enemy, "name", None))
    if not rid:
        return None
    from world.difficulty import dungeon_bosses
    chance = BOSS_CHANCE * (2 if heroic else 1) if enemy.name in dungeon_bosses() else RARE_CHANCE
    return rid if rng.random() < chance else None


def for_cache(secret_id):
    return data().get("caches", {}).get(secret_id)
