#!/usr/bin/env python3
"""What companions turn up with (world/pockets.py): they come with something, they get on with things at home, and nothing you gave them is touched.

    PYTHONPATH=.:tools python3 tools/qa_pockets.py [--show]
"""
import contextlib
import io
import os
import random
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def main():
    from world import enchanting as E, pockets as P, runes as R
    from world.recruit_manager import get_recruit_manager
    rm, bad, tally = get_recruit_manager(), [], {"food": 0, "enchant": 0, "rune": 0, "n": 0}
    for rid, rec in list(rm.recruits.items()):
        with contextlib.redirect_stdout(io.StringIO()):
            c = rm.build_or_restore(rec, 40)
        if c is None:
            continue
        tally["n"] += 1
        tally["food"] += bool(c.consumables)
        tally["enchant"] += any(getattr(i, "enchant_id", None) for i in c.equipment.slots.values() if i)
        tally["rune"] += any(R.soul(c))
        if not c.consumables:
            bad.append(f"{rid} came with nothing")
        for i in c.equipment.slots.values():
            if i is not None and getattr(i, "enchant_id", None) and not E.fits(i, i.enchant_id):
                bad.append(f"{rid}: {i.enchant_id} doesn't go on {i.name}")
        for x in c.consumables:
            if (x.required_level or 1) > c.level:
                bad.append(f"{rid} (level {c.level}) can't use {x.name}")
        # what they've got is kept, and a while at home adds to it
        had, soul = {s: i.enchant_id for s, i in c.equipment.slots.items() if i is not None and getattr(i, "enchant_id", None)}, [r for r in R.soul(c) if r]
        P.meanwhile(c, 6, random.Random(4))
        if any(c.equipment.slots[s].enchant_id != e for s, e in had.items()) or any(r not in R.soul(c) for r in soul):
            bad.append(f"{rid} threw something away")
        n = sum(x.quantity for x in c.consumables)
        P.meanwhile(c, 0)
        if sum(x.quantity for x in c.consumables) != n:
            bad.append(f"{rid} fills their bags without going anywhere")
        if "--show" in sys.argv and tally["n"] <= 12:
            P.meanwhile(c, 4)
            print(" ", P.said(c))
    # and you can get at it: it's in the hero's bags as soon as they've joined, and an old save's comes over when it's loaded
    from entities.character import Character
    from entities.party import Party
    with contextlib.redirect_stdout(io.StringIO()):
        hero = Character("Hero", "Warrior", 40)
        party, c = Party(hero), next(c for c in (rm.build_or_restore(r, 40) for r in rm.recruits.values()) if c is not None and c.consumables)
    n = sum(x.quantity for x in c.consumables)
    party.add_member(c)
    if c.consumables or sum(x.quantity for x in hero.consumables) != n or not n:
        bad.append("what they bring isn't in the hero's bags")
    c.consumables, hero.consumables = hero.consumables, []
    with contextlib.redirect_stdout(io.StringIO()):
        saved = party.to_dict()
        again = Party.from_dict(saved, hero)
    if again.members[1].consumables or sum(x.quantity for x in hero.consumables) != n:
        bad.append("an old save's food is still in a recruit's own bags")
    print(tally)
    if tally["enchant"] < tally["n"] * .2 or tally["rune"] < tally["n"] * .1:
        bad.append("hardly anybody's got an enchantment or a rune")
    for b in bad[:20]:
        print("  -", b)
    print("pockets:", "FAILED" if bad else "OK")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
