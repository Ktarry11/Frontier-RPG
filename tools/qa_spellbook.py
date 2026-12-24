#!/usr/bin/env python3
"""The spellbook works with a hand on it: every class, every ribbon, every page (ui/screens/skills_screen.py).

    PYTHONPATH=. python3 tools/qa_spellbook.py

Kyle, 23 Dec 2026: "I want skill spellbook to actually look like a spellbook. Also option to see all spell ranks."
For every class at 60: each spell learned is on a page exactly once, nothing's drawn off its leaf, every rank of a picked
spell can be read with its own numbers, a rank looked at leaves the ability at the rank it was, both boxes add entries, a
drag puts a spell on a bar, bar slots change places, and a spell not learned yet can't be put anywhere.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def main():
    import pygame
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    from shot_screen import StubSM, build
    from ui.screens.skills_screen import SkillsScreen
    bad, books, ranked = [], 0, 0
    at = [0, 0]
    pygame.mouse.get_pos = lambda: tuple(at)

    def mouse(scr, kind, pos, button=1):
        at[:] = pos
        data = {"pos": tuple(pos)}
        if kind != pygame.MOUSEMOTION:
            data["button"] = button
        scr.handle_event(pygame.event.Event(kind, **data))

    classes = sorted(" ".join(w.capitalize() for w in p.stem.split("_")).replace(" Of ", " of ")
                     for p in (ROOT / "data/abilities").glob("*.json") if not p.stem.startswith(("_", "asher", "witch_hunter")))
    for cls in classes:
        try:
            hero, party = build(cls, 60)
        except Exception as e:                                  # noqa: BLE001
            bad.append(f"{cls}: {type(e).__name__} {e}")
            continue
        hero.enable_training(grandfather=True)
        scr = SkillsScreen(StubSM(hero, party))
        scr.TURN = 0
        books += 1
        seen = []
        for page in range(scr._pages(hero)):
            scr.page = page
            scr.render(screen)
            leaf = scr._book(hero).leaf_l
            for kind, what, _r, box in scr._item_rects:
                if not leaf.contains(box):
                    bad.append(f"{cls}: {getattr(what, 'name', what)} hangs off the page")
                if kind == "spell":
                    seen.append(what.ability_id)
        want = [a.ability_id for a in hero.get_learned_abilities()]
        if sorted(seen) != sorted(want):
            bad.append(f"{cls}: {len(want)} spells learned, {len(seen)} on the pages")
        for a in hero.get_learned_abilities():
            was = a.current_rank_index
            lines = scr._rank_lines(a, hero)
            if a.current_rank_index != was:
                bad.append(f"{cls}: reading {a.name} moved it to rank {a.current_rank_index + 1}")
            if len(lines) != len(a.ranks):
                bad.append(f"{cls}: {a.name} has {len(a.ranks)} ranks and {len(lines)} are shown")
            if len(a.ranks) > 1:
                ranked += 1
                if a.effect_type in ("damage", "spell_damage", "heal") and a.effect_value and not any(scr._what_changes(lines)):
                    bad.append(f"{cls}: {a.name}'s ranks all read the same")
            scr.selected_ability, scr.shown_rank = a, None
            scr.render(screen)
            if len(a.ranks) > 1 and not any(k == was for k, _r in scr._rank_rects):
                bad.append(f"{cls}: {a.name}'s own rank isn't in sight in its table")
        plain = len(scr._entries(hero))
        scr.every_rank = True
        if any(len(a.ranks) > 1 for a in hero.get_learned_abilities()) and len(scr._entries(hero)) <= plain:
            bad.append(f"{cls}: 'Every rank' adds nothing")
        scr.every_rank = False
        # a drag, a swap, and a spell nobody's learned
        scr.page, scr.selected_ability = 0, None
        hero.hotbar[28] = hero.hotbar[29] = None
        scr.render(screen)
        kind, what, _r, box = scr._item_rects[1]
        slot, other = scr._hotbar_slot_rect(28), scr._hotbar_slot_rect(29)
        mouse(scr, pygame.MOUSEBUTTONDOWN, box.center)
        mouse(scr, pygame.MOUSEMOTION, slot.center)
        scr.render(screen)
        mouse(scr, pygame.MOUSEBUTTONUP, slot.center)
        if hero.hotbar[28] != what.ability_id:
            bad.append(f"{cls}: dragging {what.name} to a bar put {hero.hotbar[28]} there")
        mouse(scr, pygame.MOUSEBUTTONDOWN, slot.center)
        mouse(scr, pygame.MOUSEBUTTONUP, other.center)
        if hero.hotbar[29] != what.ability_id or hero.hotbar[28] is not None:
            bad.append(f"{cls}: dragging one slot to another didn't move it")
        mouse(scr, pygame.MOUSEBUTTONDOWN, other.center, 3)
        if hero.hotbar[29] is not None:
            bad.append(f"{cls}: a right-click didn't empty the slot")
        young, yparty = build(cls, 10)
        young.enable_training(grandfather=True)
        scr = SkillsScreen(StubSM(young, yparty))
        scr.TURN, scr.unlearned = 0, True
        scr.page = scr._pages(young) - 1
        scr.render(screen)
        late = [e for e in scr._item_rects if e[0] == "later"]
        if not late:
            bad.append(f"{cls}: nothing to come at level 10")
        else:
            young.hotbar[28] = None
            mouse(scr, pygame.MOUSEBUTTONDOWN, late[0][3].center)
            scr.render(screen)
            mouse(scr, pygame.MOUSEBUTTONUP, slot.center)
            mouse(scr, pygame.MOUSEBUTTONDOWN, slot.center)
            if young.hotbar[28] is not None:
                bad.append(f"{cls}: {late[0][1].name} isn't learned and went on a bar")
    if books < 28:
        bad.append(f"only {books} books opened")
    print(f"{books} spellbooks read, {ranked} spells with ranks")
    for b in bad[:30]:
        print("  - " + b)
    print("spellbook OK" if not bad else f"FAIL {len(bad)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
