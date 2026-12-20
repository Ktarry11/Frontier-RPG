"""Group feats count for everyone, and count right (coop/fight.finish's "side", combat/combat_engine's boss record).

Kyle's answer #21: "Group feats count for everyone". A friend's game pays itself for a group fight with the ordinary
victory payout, which records each boss beaten in the Atlas for the dungeon clears and the Challenges. It used to see
only that friend's own characters, so a friend who brought only their hero was recorded as beating the boss Alone,
and Flawless ignored anyone else in the fight who went down. Checks, on the payout engine as coop/payout.settle builds
it: a group fight is never Alone; Flawless needs the whole side up; a fight with the whole side up is Flawless for the
friend too; and a solo fight with nobody else is still Alone (nothing changed outside co-op).

Run: python tools/qa_coop_feats.py
"""
import contextlib
import io
import os
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

FAILS = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        FAILS.append(what)


def main():
    with contextlib.redirect_stdout(io.StringIO()):
        from combat.combat_engine import CombatEngine
        from entities.character import Character
        from entities.party import Party
        from world import atlas
        from world.creature_manager import CreatureManager
        cm = CreatureManager()
    boss = next(n for n, d in cm.creatures.items() if d.get("is_boss") and not d.get("unmapped"))
    seen = []
    rec = atlas.record()
    real = rec.note_killed
    rec.note_killed = lambda b, heroic=False, flawless=False, solo=False: seen.append((b, flawless, solo)) or True

    def win(side, alone_hero=True):
        hero = Character(name="Marco", char_class="Shaman", level=30)
        party = Party(hero)
        if not alone_hero:
            party.add_member(Character(name="Brakka", char_class="Hunter", level=30))
        with contextlib.redirect_stdout(io.StringIO()):
            m = cm.spawn_creature(boss, level=30)
            eng = CombatEngine(hero, m, party=party, enemies=[m], zone=None)
            m.current_health = 0
            if side is not None:
                eng._coop_guest = True
                eng._coop_side = side
            seen.clear()
            eng._resolve_victory()
        return seen[-1] if seen else None

    try:
        got = win({"n": 4, "up": True})
        check(got and got[2] is False, f"a group fight is never Alone for the friend who brought only their hero {got}")
        check(got and got[1] is True, "with the whole side up, it's Flawless for the friend too")
        got = win({"n": 4, "up": False})
        check(got and got[1] is False, "someone else in the fight down: not Flawless for the friend")
        got = win(None)
        check(got and got[2] is True and got[1] is True, "a solo fight with nobody else is still Alone (unchanged)")
        got = win(None, alone_hero=False)
        check(got and got[2] is False, "and a solo party with a recruit isn't (unchanged)")
    finally:
        rec.note_killed = real

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
