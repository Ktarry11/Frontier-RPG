"""Click where the journal says that something is, and the map opens with the place lit up (Kyle, 27 Dec 2026). Every quest's own places are asked for.

    PYTHONPATH=. python3 tools/qa_quest_map_links.py [out_dir]
"""
import os
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pygame  # noqa: E402

pygame.init()
from config import SCREEN_HEIGHT, SCREEN_WIDTH  # noqa: E402

surf = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
from core.game_states import GameState  # noqa: E402
from entities.character import Character  # noqa: E402
from entities.party import Party  # noqa: E402
from tools.shot_screen import StubSM  # noqa: E402
from ui.screens.map_screen import MapScreen  # noqa: E402
from ui.screens.quest_journal_screen import QuestJournalScreen  # noqa: E402
from world.quest import ObjectiveType, QuestStatus  # noqa: E402
from world.quest_manager import get_quest_manager  # noqa: E402
from world.quest_spots import look_at  # noqa: E402
from world.zone_manager import ZoneManager  # noqa: E402

zm = ZoneManager()
p = Character("Hero", "Tideweaver", 5)
sm = StubSM(p, Party(p))
sm.zone_manager = zm
went = []
sm.transition_to = lambda s, **k: went.append(s)
sm.states.update({GameState.MAP: MapScreen(sm), GameState.QUEST_JOURNAL: QuestJournalScreen(sm)})
journal, qm = sm.states[GameState.QUEST_JOURNAL], get_quest_manager()
bad, asked, lit, nowhere = [], 0, 0, []
for q in qm.quests.values():
    for o in q.objectives:
        if o.objective_type not in (ObjectiveType.KILL, ObjectiveType.KILL_BOSS, ObjectiveType.FETCH, ObjectiveType.FIGHT) or not journal._where_to_find(o):
            continue
        asked += 1
        got = look_at(zm, q, o)
        if got is None:
            nowhere.append(f"{q.quest_id}: {o.target}")
            continue
        tm = zm.zones[got["zone"]]["tilemap"]
        lit += bool(got["names"] or got["doors"])
        if got["names"] - {s["name"] for s in tm.subzones}:
            bad.append(f"{q.quest_id}: {got['zone']} has no {got['names'] - {s['name'] for s in tm.subzones}}")
print(f"{asked} places asked for, {lit} of them lit up, {len(nowhere)} that aren't on a map: {nowhere[:6]}")
if len(nowhere) > asked * .03:
    bad.append("too many that aren't on any map")

# the real click, in the journal
q = next(x for x in qm.quests.values() if any(o.objective_type == ObjectiveType.KILL and o.target == "Restless Grave-Dweller" for o in x.objectives))
q.status = QuestStatus.ACTIVE
journal.active_tab, journal.selected_quest_id = "active", q.quest_id
journal.render(surf)
if len(sys.argv) > 1:
    pygame.image.save(surf, sys.argv[1] + "/journal.png")
if not journal._map_links:
    bad.append("nothing to click in the journal")
else:
    journal.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, dict(pos=journal._map_links[-1][0].center, button=1)))
    m = sm.states[GameState.MAP]
    if went[-1:] != [GameState.MAP] or not m.looking or "Deathknell Graves" not in m.looking["names"]:
        bad.append(f"the click went to {went} {m.looking}")
    m.render(surf)
    if len(sys.argv) > 1:
        pygame.image.save(surf, sys.argv[1] + "/lit.png")
    m.handle_event(pygame.event.Event(pygame.KEYDOWN, dict(key=pygame.K_ESCAPE)))
    if went[-1] != GameState.QUEST_JOURNAL or m.looking:
        bad.append("shutting the map doesn't go back to the journal")
print("FAIL\n  " + "\n  ".join(bad[:20]) if bad else "PASS")
sys.exit(bool(bad))
