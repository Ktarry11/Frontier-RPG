"""The quest tracker, your map pin (ui/quest_tracker.py) and who did what in a fight (combat/fight_meter.py).

    PYTHONPATH=. SDL_VIDEODRIVER=dummy python3 tools/qa_tracker_and_meter.py
"""
import os
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
sys.path[:0] = [".", "tools"]
import pygame  # noqa: E402

pygame.init()
pygame.display.set_mode((1280, 720))
from combat import fight_meter  # noqa: E402
from ui import quest_tracker as QT  # noqa: E402
from ui.renderer import Renderer  # noqa: E402
from world.quest import QuestStatus  # noqa: E402
from world.quest_manager import QuestManager  # noqa: E402

bad = []


def ok(what, good):
    if not good:
        bad.append(what)


qm = QuestManager()
some = [q for q in qm.quests.values() if q.objectives and not getattr(q, "callboard", None)][:400]
r, screen = Renderer(), pygame.Surface((1280, 720))


class Journal:
    _hand_in = staticmethod(lambda q: "Go back and hand it in.")
    _talk_label = staticmethod(lambda q, o: o.display_label())


# every quest can be drawn, and nothing's drawn outside the room it was given
area = pygame.Rect(835, 400, 236, 256)
for q in some:
    for status in (QuestStatus.ACTIVE, QuestStatus.READY_TO_TURN_IN):
        q.status = status
        t = QT.QuestTracker(r)
        screen.fill((1, 2, 3))
        t.draw(screen, qm, None, q.zone, area, Journal)
        ok(f"{q.quest_id}: isn't on the tracker", any(w == q.quest_id for _r, w in t.rects))
        ok(f"{q.quest_id}: a row runs out of its room", all(area.contains(b.clip(area)) and b.bottom <= area.bottom + 1 for b, _w in t.rects))
    q.status = QuestStatus.NOT_STARTED
for q in some[:12]:
    q.status = QuestStatus.ACTIVE
t = QT.QuestTracker(r)
t.draw(screen, qm, None, None, area, Journal)
ok("a full journal doesn't say there's more", t.rects[-1][1] == "")
ok("a click off it does something", t.click((3, 3)) is False)
ok("a click on the heading isn't the heading", t.click(t.rects[0][0].center) is None)
ok("a row's click isn't its quest", t.click(t.rects[1][0].center) == t.rects[1][1])

# taking one off, the fold and the pin all go in the save and come back
qm.untracked = {some[0].quest_id}
ok("a quest that's been taken off is still there", some[0] not in QT.tracked(qm))
qm.tracker_folded = True
ok("a click didn't leave a pin", QT.toggle_pin(qm, "Durotar", 40, 50) == {"zone": "Durotar", "x": 40, "y": 50})
again = QuestManager()
again.load_from_dict(qm.to_dict())
ok("it doesn't come back from a save", again.untracked == qm.untracked and again.tracker_folded and again.map_pin == qm.map_pin)
QuestManager().load_from_dict({})                               # an old save has none of it
ok("a click on the pin doesn't take it out", QT.toggle_pin(qm, "Durotar", 41, 50) is None)


class Cam:
    world_to_screen = staticmethod(lambda x, y, ts: ((x - 40) * ts, (y - 40) * ts))


view = pygame.Rect(20, 20, 800, 600)
for x, y in ((0, 0), (300, 40), (40, 300), (44, 44), (0, 41)):
    qm.map_pin = {"zone": "Durotar", "x": x, "y": y}
    QT.draw_pin(screen, r, qm, "Durotar", 45, 46, Cam, 64, view)
    ok(f"the pin at {x},{y} went", qm.map_pin is not None)
QT.draw_pin(screen, r, qm, "Durotar", 1, 41, Cam, 64, view)
ok("reaching the pin leaves it there", qm.map_pin is None)

# the meter: what it says the party did is what the enemies lost
from combat.combat_engine import CombatEngine  # noqa: E402
from entities.character import Character  # noqa: E402
from entities.monster import Monster  # noqa: E402

p = Character("Kyle", "Warrior", 20)
foe = Monster("Crag Boar", "beast_large", level=18)
eng = CombatEngine(p, foe)
fight_meter.start(eng)
was = foe.current_health
foe.take_damage(60, "physical", attacker_level=20, attacker=p)
foe.take_damage(10 ** 6, "fire", attacker_level=20, attacker=p)
row = eng.fight_meter.table()[0]
ok(f"it says {row[1]} damage, and the boar lost {was}", row[1] == int(was) and row[0] == "Kyle")
p.current_health = p.health - 5
p.heal(500)
ok("overhealing's counted", eng.fight_meter.table()[0][2] <= 5)
fight_meter.stop()
ok("it's still counting with nobody watching", fight_meter.LIVE is None)

print("\n".join("  - " + b for b in bad[:20]))
print("FAIL" if bad else "PASS  the tracker, the pin and the meter")
sys.exit(bool(bad))
