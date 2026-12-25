#!/usr/bin/env python3
"""The window at the end of a fight, and the rules for what gets picked up (ui/victory_window.py, world/loot_rules.py). In the QA gate.

    PYTHONPATH=. SDL_VIDEODRIVER=dummy python3 tools/qa_victory_window.py

Kyle, 24 Dec 2026: "options for auto loot or to ignore items below white/green/blue (include or exclude vendor trash). So if our inventory is full we don't just lose
shit we can toss garbage or items to pick up loot."
"""
import contextlib
import io
import os
import random
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
import pygame  # noqa: E402

BAD = []


def check(ok, what):
    if not ok:
        BAD.append(what)


def main():
    pygame.init()
    from config import SCREEN_HEIGHT, SCREEN_WIDTH
    surf = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    from combat.combat_engine import CombatEngine
    from entities.character import Character
    from entities.loot_generator import LootGenerator
    from entities.loot_item import LootItem
    from entities.monster import Monster
    from entities.party import Party
    from tools.shot_screen import StubSM
    from ui.renderer import Renderer
    from ui.victory_window import VictoryWindow
    from world import loot_rules as LR
    from world.mail import Mailbox
    gen = LootGenerator()
    green, blue = (gen.generate_item_for_class("Warrior", 40, rarity=r) for r in ("uncommon", "rare"))
    key = lambda k: pygame.event.Event(pygame.KEYDOWN, key=k, unicode="", mod=0)            # noqa: E731
    click = lambda r: pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=r.center)    # noqa: E731

    def fight(rules=None, fill=0, window=True, drops=(green, blue)):
        p = Character("Hero", "Warrior", 40)
        p.inventory[:] = []
        party = Party(p)
        party.mail = Mailbox()
        for k, v in (rules or {}).items():
            LR.set_rule(p, k, v)
        for i in range(fill):
            p.inventory.append(LootItem(f"junk_{i}", f"Old Boot {i}", category="trash", sell_price=3))
        foe = Monster("Mangy Wolf", "beast_basic", level=40)
        foe.current_health = 0
        import copy
        with contextlib.redirect_stdout(io.StringIO()):
            eng = CombatEngine(p, foe, party=party, enemies=[foe])
            eng.loot_window = window
            eng.loot_generator.generate_loot_for_creature = lambda **k: None
            random.seed(5)
            real = eng.loot_generator
            things = [copy.deepcopy(d) for d in drops]
            import combat.combat_engine as CE
            old, CE.shares_hoard = CE.shares_hoard, lambda n: False
            foe.is_boss, fixed, CE.get_fixed_boss_loot_all = True, CE.get_fixed_boss_loot_all, lambda n, **k: things
            try:
                eng._resolve_victory()
            finally:
                CE.shares_hoard, CE.get_fixed_boss_loot_all = old, fixed
            assert real is eng.loot_generator
        sm = StubSM(p, party)
        w = VictoryWindow(Renderer(), sm)
        w.render(surf, eng, "Victory!", (80, 200, 80), "")
        return p, party, eng, w

    has = lambda p, it: any(getattr(i, "name", None) == it.name for i in p.inventory)       # noqa: E731
    # 1. as it's always been: everything's in the bags, and Space moves on
    p, party, eng, w = fight()
    check(has(p, green) and has(p, blue) and not eng.loot_left, "with no rules, something wasn't picked up")
    check(w.handle_event(key(pygame.K_SPACE)) == "close", "Space doesn't move on")
    # 2. blue and up: the green's on the ground, it isn't lost until you go, and you can still have it
    p, party, eng, w = fight({"floor": "rare"})
    check(has(p, blue) and not has(p, green), "blue and up didn't leave the green")
    check([e.why for e in eng.loot_left if LR.answers_to_the_floor(e.item)] == ["rule"], "the green isn't shown as left by your own rule")
    row = next(r for r, e in w.rows if e is not None and e.item.name == green.name)
    w.handle_event(click(row))
    check(has(p, green), "you can't change your mind about the green")
    p, party, eng, w = fight({"floor": "rare"})
    check(w.handle_event(key(pygame.K_SPACE)) == "close", "a green that your rule leaves keeps the window open")
    w.finish()
    check(not has(p, green) and not party.mail.letters, "what your own rule left came by post")
    # 3. auto loot off: nothing's picked up until you say, and Space says so
    p, party, eng, w = fight({"auto": False})
    check(not has(p, green) and not has(p, blue), "auto loot's off, and it picked something up")
    check(w.handle_event(key(pygame.K_SPACE)) == "close" and has(p, green) and has(p, blue), "Space didn't take it all")
    # 4. full bags: nothing's lost. Space asks first, you can throw out rubbish and take it, and what's worth a stamp goes by post
    p, party, eng, w = fight(fill=200)
    p.inventory[:] = p.inventory[:p.inventory_capacity]
    check(not has(p, blue) and {e.item.name for e in eng.loot_left} >= {green.name, blue.name}, "a drop that didn't fit isn't on the ground")
    check(w.handle_event(key(pygame.K_SPACE)) == "used", "Space walked off and left it")
    w.render(surf, eng, "Victory!", (80, 200, 80), "")
    check("room" in w.rects, "there's no way to make room")
    w.handle_event(click(w.rects["room"]))
    w.render(surf, eng, "Victory!", (80, 200, 80), "")
    n = len(p.inventory)
    w.handle_event(click(w.cells[0][0]))
    w.render(surf, eng, "Victory!", (80, 200, 80), "")
    w.handle_event(click(w.rects["toss"]))
    check(len(p.inventory) == n - 1, "throwing something out didn't make room")
    w.render(surf, eng, "Victory!", (80, 200, 80), "")
    w.handle_event(click(w.rects["room"]))
    w.render(surf, eng, "Victory!", (80, 200, 80), "")
    w.handle_event(click(next(r for r, e in w.rows if e is not None and e.item.name == green.name)))
    check(has(p, green), "there's room, and it still can't be taken")
    check(w.handle_event(key(pygame.K_SPACE)) == "close", "the second Space doesn't go")
    w.finish()
    posted = [g["data"].get("name") for x in party.mail.letters for g in x.goods]
    check(posted == [blue.name], f"the blue should've come by post, and the post has {posted}")
    # 5. a quest thing can't be thrown out
    q = LootItem("q", "The Only Key", category="quest")
    p.inventory[0] = q
    w.open(eng)
    w.picked = q
    w._toss()
    check(q in p.inventory, "you can throw out a quest item")
    # 6. nobody watching (the sims, a co-op fight): straight to the post, as before
    p, party, eng, w = fight(fill=200, window=False)
    check(not eng.loot_left and eng.loot_posted == [blue.name], "with no window, the blue wasn't posted")
    # 7. the rules are kept in the save
    LR.set_rule(p, "floor", "uncommon")
    check(LR.rules_of(Character.from_dict(p.to_dict()))["floor"] == "uncommon", "a save forgets the rules")
    print("PASS  the window at the end of a fight" if not BAD else "FAIL")
    for b in BAD:
        print("  -", b)
    return 1 if BAD else 0


if __name__ == "__main__":
    sys.exit(main())
