#!/usr/bin/env python3
"""The Party screen's Who's Around page (world/whos_around.py): this zone and the ones next to it, nobody hidden, and everybody on it is where it says.

    PYTHONPATH=.:tools python3 tools/qa_whos_around.py
"""
import contextlib
import io
import sys


def main():
    bad = []
    with contextlib.redirect_stdout(io.StringIO()):
        from entities.character import Character
        from entities.party import Party
        from world import whos_around as W
        from world.hidden_zones import is_hidden
        from world.recruit_manager import get_recruit_manager
        from world.zone_gates import min_prestige, sealed
        rm = get_recruit_manager()
        met = set()
        for level in (1, 20, 60):
            me = Character("Hero", "Warrior", level)
            party = Party(me)
            for home in list(W._next_to()):
                for p in W.everybody(me, party, home):
                    met.add(p["id"])
                    r = rm.recruits[p["id"]]
                    if p["zone"] != home and (p["zone"] not in W._next_to()[home] or is_hidden(p["zone"]) or sealed(p["zone"]) or min_prestige(p["zone"])):
                        bad.append(f"from {home} it tells you about {p['zone']}")
                    if p["id"] not in {q.recruit_id for q in rm.get_recruits_in_zone(p["zone"])}:
                        bad.append(f"{p['name']} isn't in {p['zone']}")
                    if bool(rm.block_reason(r, level)) != bool(p["needs"]):
                        bad.append(f"{p['name']} says the wrong thing at level {level}")
            if me.level != level:
                bad.append(f"looking at the page changed a level {level} character")
    for b in sorted(set(bad))[:20]:
        print("  -", b)
    print(f"Who's Around: {len(met)} people can turn up on it; {'OK' if not bad else 'FAIL'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
