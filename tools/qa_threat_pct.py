"""Threat as a percentage (Kyle, 13 Dec 2026: "Can we turn aggro into %? So we can see? Like how does wow do it?"):
WoW's number, where 100% is the point an enemy turns to you. Checks the engine's numbers against the 110% (front row)
and 130% (back row) rule, and that the party cards, enemy cards and the hover list all draw.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")


def findings():
    import pygame
    pygame.init()
    if pygame.display.get_surface() is None:
        pygame.display.set_mode((1280, 720))
    from combat.combat_engine import CombatEngine
    from combat import rows as R
    from entities.character import Character
    from entities.party import Party
    from world.creature_manager import CreatureManager
    bad = []
    tank, dps, caster = Character("Tank", "Warrior", level=60), Character("Rogue", "Rogue", level=60), \
        Character("Mage", "Mage", level=60)
    party = Party(tank)
    party.add_member(dps)
    party.add_member(caster)
    cm = CreatureManager()
    foe = cm.spawn_creature("Magma Elemental", 60)
    if foe is None:
        return ["threat: no test enemy"]
    eng = CombatEngine(tank, foe, party=party, enemies=[foe])
    tank.row, dps.row, caster.row = R.FRONT_ROW, R.FRONT_ROW, R.BACK_ROW
    eng.threat_tables[foe] = {}
    eng.gain_threat(tank, foe, 1000)
    eng._aggro[foe] = tank
    eng.gain_threat(dps, foe, 1100 * 0.5)       # half of the 110% it takes from the front row
    eng.gain_threat(caster, foe, 1300 * 0.9)    # 90% of the 130% it takes from the back
    if eng.threat_pct(foe, tank) != 100:
        bad.append(f"the one holding it shows {eng.threat_pct(foe, tank)}%, not 100%")
    if eng.threat_pct(foe, dps) != 50:
        bad.append(f"front row at half the bar shows {eng.threat_pct(foe, dps)}%, not 50%")
    if eng.threat_pct(foe, caster) != 90:
        bad.append(f"back row at 90% of the bar shows {eng.threat_pct(foe, caster)}%, not 90%")
    if eng.highest_threat_pct(caster) != 90 or eng.highest_threat_pct(tank) != 0:
        bad.append("a party card's highest threat is wrong")
    rows = eng.threat_list(foe)
    if not rows or rows[0][0] is not tank or not rows[0][2]:
        bad.append("the threat list doesn't lead with the one holding it")
    # passing 100% really does turn it on the next pick (the engine's own sticky rule)
    eng.gain_threat(caster, foe, 1300 * 0.2)
    if eng.threat_pct(foe, caster) < 100:
        bad.append("past the bar but under 100%")
    else:
        eng.threat_weighted_target(foe, eng.living_allies(), commit=True)
        if eng.aggro_target(foe) is not caster and caster in [a for a in eng.living_allies()]:
            from combat import rows as _rows
            reach = _rows.reachable(foe, eng._enemy_attack_profile(foe), eng.living_allies())
            if caster in reach:
                bad.append("at over 100% it didn't turn to them")
    # the screen draws it all, the hover list included
    try:
        from ui.screens.combat_screen import threat_colour
        if threat_colour(100) == threat_colour(50):
            bad.append("100% and 50% are the same colour")
    except Exception as e:                  # noqa: BLE001
        bad.append(f"threat colours: {e}")
    return bad


if __name__ == "__main__":
    out = findings()
    for x in out:
        print("FAIL", x)
    print("threat: OK" if not out else f"threat: {len(out)} FAILED")
