"""
Topic content for the world chains (quest chains that leave their zone). Written in tools/world_chains_content.py,
checked and built by tools/build_world_chains.py into data/quests/world_chains.json under "topics", and merged
into world/quest_dialogue.py by name like every zone's topics.
"""
import json
from pathlib import Path

_PATH = Path(__file__).resolve().parent.parent / "data" / "quests" / "world_chains.json"

try:
    QUEST_TOPICS = json.loads(_PATH.read_text(encoding="utf-8")).get("topics") or {}
except (OSError, ValueError):
    QUEST_TOPICS = {}
