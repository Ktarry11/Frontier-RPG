#!/usr/bin/env python3
"""Survival's tents and tracking (world/camp.py, world/tracking.py, ui/survival_panel.py). The bandages are tools/qa_first_aid.py's.

    PYTHONPATH=.:tools python3 tools/qa_survival.py [folder for pictures]
"""
import contextlib
import io
import os
import sys
import tempfile
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]


def main():
    import random

    import pygame
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    bad = []

    def check(ok, what):
        if not ok:
            bad.append(what)
    with contextlib.redirect_stdout(io.StringIO()):
        from core.game_state import GameStateManager
        from core.game_states import GameState
        from entities.character import Character
        from entities.consumable_manager import get_consumable_manager
        from world import atlas, camp, daylight, tracking
        from world.market import market as MK
        atlas.use_path(Path(tempfile.mkdtemp()) / "atlas.json")
        sm = GameStateManager(screen)
        hero = sm.player = Character(name="Kyle", char_class="Shaman", level=20)
        ow = sm.states[GameState.OVERWORLD]
        zm = ow.zone_manager
        party = sm.get_party()
        party.player = hero
        if hero not in party.members:
            party.members[:] = [hero]
        friend = Character(name="Ama", char_class="Warrior", level=60)
        party.members.append(friend)
        MK._LIVE.update(party=party, zone_manager=zm)
        zm.transition_to_zone("Durotar", 60, 60)
    cons = get_consumable_manager()
    clock = [108.0]
    daylight._real = lambda: clock[0]
    zone = zm.current_zone
    # stand somewhere open, in a part of the map with a name and rares if there's one
    spots = [(x, y) for y in range(8, zone.height - 8, 3) for x in range(8, zone.width - 8, 3) if zone.is_walkable(x, y) and camp._spot(zone, (x, y))]
    check(len(spots) > 50, f"only {len(spots)} places in Durotar have room for a tent")
    rare_spot = None
    for x, y in spots:
        zm.player_x, zm.player_y = x, y
        if any(r for _n, r, _k in tracking.here(zm)):
            rare_spot = (x, y)
            break
    check(rare_spot is not None, "nowhere in Durotar has a rare to track")
    zm.player_x, zm.player_y = rare_spot or spots[0]

    # ---- camp
    tent = cons.get_consumable("fa_wool_tent")
    hero.consumables.append(tent)
    hero.known_professions = list(getattr(hero, "known_professions", None) or []) + ["first_aid"]
    hero.profession_skills["first_aid"] = 60
    hero.current_health, friend.current_health = 5, 0
    check(tent.use(hero, party=party.members), f"the tent couldn't be pitched: {getattr(tent, 'last_said', '')}")
    check(tent.quantity == 1, "a tent's used up")
    check(hero.current_health == hero.health and friend.is_alive(), "a night in a tent doesn't put everybody right")
    check(hero.rested_xp > 0, "nobody under 60 wakes rested")
    check(any(e.effect_id == camp.RESTED for e in friend.active_effects), "somebody at 60 gets nothing for it")
    check(hero.profession_skills["first_aid"] == 60 + camp.SKILL, "the first camp in a country teaches nothing")
    check(atlas.record().count("camps") == 1, "the camp wasn't counted")
    check(camp.standing("Durotar") is not None, "the tent isn't on the map")
    check(not tent.use(hero, party=party.members) and "minute" in tent.last_said, "you can camp twice running")
    pics = sys.argv[1] if len(sys.argv) > 1 else None

    def shot(name):
        if pics:
            screen.fill((0, 0, 0))
            for _ in range(3):
                ow.update(.01)
            ow.render(screen)
            pygame.image.save(screen, f"{pics}/{name}.png")
    with contextlib.redirect_stdout(io.StringIO()):
        shot("camp")
    clock[0] += camp.WAIT + .1
    was = hero.rested_xp
    check(tent.use(hero, party=party.members) and hero.rested_xp > was and hero.profession_skills["first_aid"] == 60 + camp.SKILL, "the second camp in the same country is wrong")
    back = Character.from_dict(hero.to_dict())
    check(back.camps == hero.camps and any(c.consumable_id == "fa_wool_tent" for c in back.consumables), "a save forgets where you've camped, or your tent")
    # everywhere outdoors has room somewhere, and indoors and towns say no
    with contextlib.redirect_stdout(io.StringIO()):
        for name, want in (("Orgrimmar", "town"), ("Skull Rock", "outdoors")):
            z = zm.get_zone_by_name(name)
            if z is not None:
                zm.current_zone, keep = z, zm.current_zone
                check(want in camp.why_not(hero, zm), f"{name}, {getattr(z, 'is_town', None)}: {camp.why_not(hero, zm)!r}")
                zm.current_zone = keep
    open_maps = [m for m in (zm.get_zone_by_name(z) for z in zm.zones) if m is not None and not getattr(m, "is_town", False) and not getattr(m, "is_cave", False) and not getattr(m, "underwater", None)]
    none = [m.name for m in open_maps if not any(camp._spot(m, (x, y)) for y in range(4, m.height - 4, 5) for x in range(4, m.width - 4, 5) if m.is_walkable(x, y))]
    check(not none, f"no room to camp anywhere in {none[:6]}")

    # ---- tracks
    lives = tracking.here(zm)
    common = [n for n, r, _k in lives if not r]
    rare = next((n for n, r, _k in lives if r), None)
    check(len(common) >= 2, f"only {common} live here")
    pick = common[-1]
    random.seed(4)

    def share(name, n=1500):
        with contextlib.redirect_stdout(io.StringIO()):
            got = [zm.trigger_encounter(20, allow_hunt=False) for _ in range(n)]
        return sum(g is not None and g.name == name for g in got) / n
    before = share(pick)
    tracking.follow(pick, zone.name)
    after = share(pick)
    check(after > before * 1.6 + .01, f"tracking {pick} takes it from {before:.0%} of fights to {after:.0%}")
    with contextlib.redirect_stdout(io.StringIO()):
        from ui.survival_panel import SurvivalPanel
        ow._open_survival()
        shot("survival")
        panel = ow.survival
        check(isinstance(panel, SurvivalPanel) and len(panel.tracks) == len(lives), "the window doesn't open on what's here")
    if rare:
        check(panel._follow(rare, True, False)[2] is False, "a rare can be tracked at any skill")
        hero.profession_skills["first_aid"] = panel.skill = 150
        said = panel._follow(rare, True, False)[1]
        check(rare not in said, "tracking tells you the name of a rare you've never met")
        got = share(rare)
        check(.1 < got < .28, f"a tracked rare turns up {got:.0%} of the time")
    ow.survival = None
    with contextlib.redirect_stdout(io.StringIO()):
        zm.transition_to_zone("Razor Hill", 20, 20)
    check(tracking.following("Razor Hill") is None and camp.standing("Razor Hill") is None, "you're still tracking, or your tent's still up, on another map")
    for b in bad:
        print("  -", b)
    print(f"Survival: {len(spots)} places to camp in Durotar, {len(open_maps)} maps have room, {pick} from {before:.0%} to {after:.0%}. {'OK' if not bad else 'FAIL'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
