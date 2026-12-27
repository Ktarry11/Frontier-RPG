"""The loot window says how many you GOT, and beside it how many you've got (Kyle, 27 Dec 2026: "this reads as me getting 4 quest items not as getting 1 and having 4").
And who a piece of gear is for is on its card, and a starting zone's rare isn't a dungeon.

    PYTHONPATH=. python3 tools/qa_loot_counts.py [out_dir]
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
from entities.loot_generator import LootGenerator  # noqa: E402
from entities.loot_item import add_loot_item, held_stacks  # noqa: E402
from entities.party import Party  # noqa: E402
from tools.shot_screen import StubSM  # noqa: E402
from ui import gear_fit  # noqa: E402
from ui.screens.inventory_screen import InventoryScreen  # noqa: E402
from ui.victory_window import VictoryWindow  # noqa: E402
from world import conversations, quest_manager  # noqa: E402
from world.gathering_manager import get_gathering_node_manager  # noqa: E402
from world.recruit_manager import get_recruit_manager  # noqa: E402

bad = []


def check(ok, what):
    if not ok:
        bad.append(what)


p = Character("Hero", "Tideweaver", 5)
party = Party(p)
for rid in ("diego_tinker", "ama_priest"):
    party.add_member(get_recruit_manager().recruits[rid].build_character(5))
sm = StubSM(p, party)
sm.states[GameState.INVENTORY] = InventoryScreen(sm)
gm = get_gathering_node_manager()


def cloth(n):
    m = gm.make_material_instance("cloth_linen")
    m.quantity = n
    return m


add_loot_item(p, "qa_shroud", "Tattered Burial Shroud", category="quest", amount=3)
p.add_material(cloth(10))
eng = type("Eng", (), dict(exp_earned=40, copper_earned=12, trash_gained=0, loot_left=[], loot_missed=[], victory=True))()
eng.held_before = held_stacks(p)
add_loot_item(p, "qa_shroud", "Tattered Burial Shroud", category="quest", amount=1)
shroud = next(i for i in p.inventory if getattr(i, "item_id", None) == "qa_shroud")
new = [cloth(1), cloth(2)]
for m in new:
    p.add_material(m)
gear = next(g for g in (LootGenerator().generate_item_for_class("Tideweaver", 5) for _ in range(40)) if g is not None and gear_fit.who_wants(g, party.members)[1])
eng.loot_gained = [shroud, *new, gear]
quest_manager.get_quest_manager().item_wanted = lambda _i: 8
w = VictoryWindow(sm.states[GameState.INVENTORY].renderer, sm)
w.open(eng)
check(w._how_many(shroud) == (1, "4 of 8"), f"quest item: {w._how_many(shroud)}")
check(w._how_many(new[0]) == (3, "13 in bags"), f"cloth: {w._how_many(new[0])}")
check(sum(1 for e in w._entries() if getattr(e[0], "material_id", None)) == 1, "two drops of the same cloth make two rows")
check(w._how_many(gear) == (1, ""), "gear got a count")
said = gear_fit.says(gear, party)
check(said and said[0][2][1] > 200, "nobody's told that it's an upgrade")
warrior = Character("W", "Warrior", 60)
caster = type("I", (), dict(is_gear=True, stat_template="int_caster", item_level=70, required_level=1, slot="neck", armor_type=None, weapon_type=None, name="x"))()
check(not gear_fit.who_wants(caster, [warrior])[1], "a caster's necklace is an upgrade for a warrior")

asked = []
c = conversations.get_conversations()
c.want = lambda rid, kind, sub, **k: asked.append(sub) or True
c.on_fight_won(["diego_tinker"])
check("first_clear" not in asked, "any boss at all counts as a dungeon")
c.on_fight_won(["diego_tinker"], cleared=True)
check("first_clear" in asked, "a dungeon's last boss doesn't count")

if len(sys.argv) > 1:
    w.render(surf, eng, "Victory!", (80, 200, 80), "")
    for _ in range(3):
        pygame.time.wait(150)
        w.render(surf, eng, "Victory!", (80, 200, 80), "")
    from tools.icon_help import helper
    sm.icon_ui_helper = sm.states[GameState.INVENTORY].icon_ui_helper = helper()
    row = [r for r, _e in w.rows][[e[0] for e in w._entries()].index(gear)]
    pygame.mouse.get_pos = lambda: (row.x + 90, row.centery)
    for _ in range(4):
        surf.fill((10, 10, 20))
        w.render(surf, eng, "Victory!", (80, 200, 80), "")
        pygame.time.wait(150)
    pygame.image.save(surf, sys.argv[1] + "/loot.png")
print("FAIL\n  " + "\n  ".join(bad) if bad else "PASS: what you got, what you've got, and who it's for")
sys.exit(bool(bad))
