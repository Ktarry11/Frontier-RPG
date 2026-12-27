"""Every row of the character sheet says what it does, and what gives it (Kyle, 27 Dec 2026: "why do only some of these have hover over effects to show what each
stat gives? like i have 15 sp, how?").

    PYTHONPATH=. python3 tools/qa_sheet_tooltips.py
"""
import os
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pygame  # noqa: E402

pygame.init()
from config import SCREEN_HEIGHT, SCREEN_WIDTH  # noqa: E402

surf = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
from entities.character import Character  # noqa: E402
from qa_profession_subtabs import SM  # noqa: E402
from ui.screens.character_sheet_screen import CharacterSheetScreen  # noqa: E402
from ui.stat_tooltips import COMES_FROM, comes_from, stat_tooltip  # noqa: E402

bad = []
for cls, level in (("Tideweaver", 3), ("Warrior", 30), ("Hunter", 60), ("Shaman", 60)):
    p = Character("Tester", cls, level)
    scr = CharacterSheetScreen(SM(p))
    rows, real = [], scr._row

    def spy(screen, x, y, wide, name, value, *a, **kw):
        rows.append((name.strip(), kw.get("tip")))
        return real(screen, x, y, wide, name, value, *a, **kw)
    scr._row = spy
    scr.render(surf)
    for name, tip in rows:
        said = stat_tooltip(p, tip) if tip else []
        if len(said) < 2:
            bad.append(f"{cls}: nothing to say about {name}")
        if tip in COMES_FROM and not callable(getattr(p, tip, 0)) and round(float(getattr(p, tip, 0) or 0)) >= 1 and not comes_from(p, tip):
            bad.append(f"{cls}: {name} doesn't say where it comes from")
    if len(rows) < 30:
        bad.append(f"{cls}: only {len(rows)} rows")
print("FAIL\n  " + "\n  ".join(bad) if bad else "PASS: every row says what it does, and where it comes from")
sys.exit(bool(bad))
