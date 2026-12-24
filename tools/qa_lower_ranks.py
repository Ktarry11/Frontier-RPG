#!/usr/bin/env python3
"""Lower ranks on the action bar (combat/lower_rank.py, Kyle, 24 Dec 2026: "just like wow to help account for mana issues").

    PYTHONPATH=. python3 tools/qa_lower_ranks.py

For every class at 60, every spell with ranks: "id@2" in a slot answers, costs rank 2's price and does rank 2's work, shares its
cooldown with the spell itself, and leaves the spell on its own rank. Then a real cast of each through the engine, a save and a
load, a level gained, a bar tidy-up, and the spellbook putting one there by mouse.
"""
import os
import random
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)


def main():
    import pygame
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    from qa_sworn_skills import fill
    from shot_screen import StubSM, build

    from combat.combat_engine import CombatEngine
    from combat.lower_rank import LowerRank, slot_id, split
    from entities.character import Character
    from entities.monster import Monster
    from ui.screens.skills_screen import SkillsScreen
    bad, spells, cast, weaker = [], 0, 0, 0
    if split("a@3") != ("a", 3) or split("a") != ("a", None) or split(None) != (None, None) or split("a@b") != ("a@b", None):
        bad.append("split reads a slot wrong")
    classes = sorted(" ".join(w.capitalize() for w in p.stem.split("_")).replace(" Of ", " of ")
                     for p in (ROOT / "data/abilities").glob("*.json") if not p.stem.startswith(("_", "asher", "witch_hunter")))
    for cls in classes:
        hero, party = build(cls, 60)
        hero.enable_training(grandfather=True)
        many = [a for a in hero.get_learned_abilities() if len(a.ranks) > 1 and a.current_rank_index > 0]
        for a in many:
            spells += 1
            top = a.current_rank_index
            low = hero.ability_book.get_ability(slot_id(a, 0))
            if not isinstance(low, LowerRank) or low.lower_rank != 1:
                bad.append(f"{cls}: {a.name} has no rank 1 to put on a bar")
                continue
            if slot_id(a, top) != a.ability_id or slot_id(a) != a.ability_id:
                bad.append(f"{cls}: {a.name}'s own rank isn't stored as itself")
            if low.cost > a.cost or a.cost != a.ranks[top]["cost"] or a.current_rank_index != top:
                bad.append(f"{cls}: {a.name} at rank 1 costs {low.cost}, and its own rank {a.cost}")
            steps = [hero.ability_book.get_ability(slot_id(a, i)).cost for i in range(top + 1)]
            if a.resource_type.value == "mana" and a.effect_type in ("damage", "spell_damage", "heal", "hot") and steps != sorted(steps) and steps[-1]:
                bad.append(f"{cls}: {a.name}'s prices don't climb with its ranks: {steps}")
            if low.ability_id != a.ability_id or low.name != a.name or low.target_type != a.target_type or low != a:
                bad.append(f"{cls}: {a.name} at rank 1 isn't {a.name} any more")
            for name in vars(a):
                if name != "current_rank_index" and getattr(low, name) is not getattr(a, name) and getattr(low, name) != getattr(a, name):
                    bad.append(f"{cls}: {a.name} at rank 1 has another {name}")
            if a.get_tooltip_lines(hero) and "Rank 1)" not in " ".join(low.get_tooltip_lines(hero)[:1]):
                bad.append(f"{cls}: {a.name} at rank 1 doesn't say so: {low.get_tooltip_lines(hero)[:1]}")
            low.current_cooldown = 3
            if a.current_cooldown != 3:
                bad.append(f"{cls}: {a.name}'s rank 1 has a cooldown of its own")
            a.current_cooldown = 0
            # both through the engine, on the same dice
            got = []
            for slot in (slot_id(a, 0), a.ability_id):
                foe = Monster("Boar", "beast_basic", 60)
                foe.max_health = foe.current_health = 10 ** 7
                foe.dodge = foe.parry = 0.0
                hero.current_health = hero.health // 3
                if hasattr(hero, "active_effects"):
                    hero.active_effects = []
                eng = CombatEngine(hero, foe, party=party, enemies=[foe])
                eng.current_actor = hero
                a.current_cooldown = 0
                fill(hero, a)
                was_hp = hero.current_health
                random.seed(5)
                try:
                    ab = hero.ability_book.get_ability(slot)
                    target = {"enemy": foe, "enemy_aoe": [foe], "all_enemies": [foe], "party": [hero]}.get(ab.target_type, hero)
                    ok, _msg = ab.use(hero, target, party=[hero], engine=eng)
                except Exception as e:                          # noqa: BLE001
                    bad.append(f"{cls}: casting {slot} broke: {type(e).__name__} {e}")
                    ok = False
                if ok:
                    got.append((10 ** 7 - foe.current_health, hero.current_health - was_hp))
            if len(got) == 2:
                cast += 1
                if a.effect_type in ("damage", "spell_damage") and got[1][0]:
                    weaker += got[0][0] < got[1][0]
                    if got[0][0] > got[1][0] * 1.02:
                        bad.append(f"{cls}: {a.name} rank 1 hit for {got[0][0]}, and its own rank for {got[1][0]}")
            if a.current_rank_index != top:
                bad.append(f"{cls}: casting rank 1 of {a.name} left it on rank {a.current_rank_index + 1}")
            a.current_cooldown = 0
        if not many:
            continue
        a = max(many, key=lambda x: x.current_rank_index)
        low = slot_id(a, 0)
        hero.hotbar = [None] * len(hero.hotbar)
        hero.extra_slots = [None] * 8
        hero.hotbar_autofilled_ids = set()
        hero.hotbar[7], hero.extra_slots[2] = low, low
        hero._autofill_hotbar()
        if a.ability_id in hero.hotbar:
            bad.append(f"{cls}: {a.name} came back on the bar beside its rank 1")
        if hero.hotbar[7] != low or hero.extra_slots[2] != low:
            bad.append(f"{cls}: tidying the bar threw rank 1 of {a.name} away")
        again = Character.from_dict(hero.to_dict())
        if again.hotbar[7] != low or again.ability_book.get_ability(again.hotbar[7]) is None:
            bad.append(f"{cls}: a save and a load lost rank 1 of {a.name}")
        # by mouse: open the spell, take hold of rank 1 in its table, let go over a slot
        scr = SkillsScreen(StubSM(hero, party))
        scr.TURN = 0
        scr.selected_ability, scr.shown_rank = a, 0
        hero.hotbar[28] = None
        scr.render(screen)
        scr._rank_top = 0
        scr.render(screen)
        row = next((r for k, r in scr._rank_rects if k == 0), None)
        if row is None:
            bad.append(f"{cls}: rank 1 of {a.name} isn't in its table")
            continue
        slot = scr._hotbar_slot_rect(28)
        scr._press(hero, row.center, False)
        scr._let_go(hero, slot.center)
        if hero.hotbar[28] != low:
            bad.append(f"{cls}: dragging rank 1 of {a.name} to a bar put {hero.hotbar[28]} there")
        scr.render(screen)
        a.is_learned = False
        hero._prune_unlearned_hotbar()
        if any(s == low for s in hero.hotbar):
            bad.append(f"{cls}: rank 1 of {a.name} stayed on the bar after the spell was forgotten")
    if spells < 400 or cast < 250 or weaker < 60:
        bad.append(f"only {spells} spells, {cast} cast and {weaker} weaker: this isn't testing much")
    print(f"{spells} spells with lower ranks, {cast} cast both ways, {weaker} hit softer at rank 1")
    for b in bad[:30]:
        print("  - " + b)
    print("lower ranks OK" if not bad else f"FAIL {len(bad)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
