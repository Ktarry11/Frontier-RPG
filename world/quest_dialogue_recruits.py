"""
Topic content for the recruits' personal quests (world/recruit_quests.py). Written in tools/recruit_quests_content.py,
checked and built by tools/build_recruit_quests.py into data/quests/recruit_quests.json under "topics", and merged
into world/quest_dialogue.py by name like every zone's topics.
"""
import json
from pathlib import Path

_PATH = Path(__file__).resolve().parent.parent / "data" / "quests" / "recruit_quests.json"

try:
    QUEST_TOPICS = json.loads(_PATH.read_text(encoding="utf-8")).get("topics") or {}
except (OSError, ValueError):
    QUEST_TOPICS = {}
