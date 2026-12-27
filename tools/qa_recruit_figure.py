"""The Gear screen draws every recruit as the person who walks the map, not as a stock body (Kyle, 27 Dec 2026: "recruit inventory should be their overworld sprite").

    PYTHONPATH=. python3 tools/qa_recruit_figure.py
"""
import os
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pygame  # noqa: E402

pygame.init()
pygame.display.set_mode((64, 64))
from ui import figure  # noqa: E402
from ui.sprite_loader import get_npc_sprite  # noqa: E402
from world.asher import picture  # noqa: E402
from world.recruit_manager import get_recruit_manager  # noqa: E402

bad = []
for rid, r in get_recruit_manager().recruits.items():
    who = type("Who", (), {"recruit_id": rid, "race": "human", "gender": r.gender, "appearance_variant": 0})()
    folder = f"assets/npcs/recruits/{rid}"
    want, got = get_npc_sprite(picture(folder) if rid == "asher" else folder, "down", tile_height=96), figure.figure(who, 96)
    if want is None or got is None or pygame.image.tobytes(want, "RGBA") != pygame.image.tobytes(got, "RGBA"):
        bad.append(rid)
print("FAIL " + ", ".join(bad) if bad else f"PASS: {len(get_recruit_manager().recruits)} recruits stand there as themselves")
sys.exit(bool(bad))
