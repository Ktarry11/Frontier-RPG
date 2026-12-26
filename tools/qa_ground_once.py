#!/usr/bin/env python3
"""A map's painted ground is loaded once and held once, and what's in your log isn't worked out again on every frame (25 Dec 2026).

    PYTHONPATH=. python3 tools/qa_ground_once.py
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import pygame  # noqa: E402

pygame.init()
pygame.display.set_mode((1280, 720))
from world.zone_manager import TILE_SIZE  # noqa: E402
from ui import sprite_loader as L  # noqa: E402
from world.quest import QuestStatus  # noqa: E402
from world.quest_manager import get_quest_manager  # noqa: E402
from world.zone_manager import ZoneManager  # noqa: E402

bad = []
zm = ZoneManager()
for name in ("Durotar", "Orgrimmar", "The Sunken Queen"):
    t = zm.get_zone_by_name(name)
    L.clear_cache()
    loads, real = [], pygame.image.load
    pygame.image.load = lambda p, *a: (loads.append(str(p)), real(p, *a))[1]
    try:
        L.prewarm_chunk_sprites(t, TILE_SIZE)
    finally:
        pygame.image.load = real
    pieces = {c["sprite_key"] for k in ("ground_chunks", "water_chunks", "obstacle_chunks") for c in getattr(t, k, []) or []}
    held = {id(s) for s in [*L._sheet_cache.values(), *L._sprite_cache.values()] if s is not None}
    if len(loads) > len(pieces) or len(held) > len(pieces):
        bad.append(f"{name}: {len(pieces)} pieces of ground, {len(loads)} loads, {len(held)} pictures held")

qm = get_quest_manager()
plain = lambda: [q for q in qm.quests.values() if q.status in (QuestStatus.ACTIVE, QuestStatus.READY_TO_TURN_IN)]  # noqa: E731
some = list(qm.quests.values())[:6]
for status in (QuestStatus.ACTIVE, QuestStatus.READY_TO_TURN_IN, QuestStatus.COMPLETED, QuestStatus.NOT_STARTED):
    for q in some:
        q.status = status
        if qm.get_active_quests() != plain():
            bad.append(f"the log's out of date after {q.quest_id} went {status}")
qm.get_active_quests().append("rubbish")
if "rubbish" in qm.get_active_quests():
    bad.append("somebody can spoil the kept log")
print("\n".join("  - " + b for b in bad) or "OK: every piece of ground is loaded once and held once, and the log's kept up to date")
sys.exit(bool(bad))
