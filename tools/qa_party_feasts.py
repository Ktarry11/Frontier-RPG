#!/usr/bin/env python3
"""Party feasts feed the party (tools/build_party_feasts.py, entities/consumable.Consumable.use(party=...)).

    PYTHONPATH=. python3 tools/qa_party_feasts.py

One use of a feast or a shared drink buffs every living member; an ordinary meal or drink buffs only the user; a
fallen member isn't fed; the description says it's shared.
"""
import contextlib
import io
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")


def findings():
    bad = []
    from entities.character import Character
    from entities.consumable_manager import get_consumable_manager
    cm = get_consumable_manager()

    def party():
        with contextlib.redirect_stdout(io.StringIO()):
            return [Character(name=n, char_class=c, level=60) for n, c in (("A", "Warrior"), ("B", "Priest"),
                                                                            ("C", "Mage"))]

    def fed(m):
        return bool(getattr(m, "food_buff", None) or getattr(m, "drink_buff", None))

    feasts = [cid for cid, d in cm.consumables_db.items() if d.get("party")]
    if len(feasts) < 10:
        bad.append(f"only {len(feasts)} party feasts")
    for cid in feasts:
        if "whole party" not in cm.consumables_db[cid]["description"]:
            bad.append(f"{cid}: its description doesn't say it's shared")
    # one of each at every level (tools/build_feasts.py)
    for kind in ("meal", "drink"):
        levels = sorted(cm.consumables_db[c]["required_level"] for c in feasts if cm.consumables_db[c]["consumable_type"] == kind)
        if not levels or levels[0] > 12 or max(b - a for a, b in zip(levels, levels[1:])) > 7:
            bad.append(f"party {kind}s: there's a gap in {levels}")
    for cid in feasts:
        p = party()
        p[2].current_health = 0
        cm.get_consumable(cid).use(p[0], party=p)
        pic = cm.consumables_db[cid].get("picture")
        if pic and not (ROOT / pic).is_file():
            bad.append(f"{cid}: nothing to put on the map")
        if [fed(m) for m in p] != [True, True, False]:
            bad.append(f"{cid}: fed {[fed(m) for m in p]}, wanted the two living members")
    p = party()
    cm.get_consumable("drink_glowwater_cordial").use(p[0], party=p)
    if [fed(m) for m in p] != [True, False, False]:
        bad.append("an ordinary drink fed the whole party")
    return bad


if __name__ == "__main__":
    b = findings()
    print("\n".join(f"  - {x}" for x in b) or "party feasts OK")
    sys.exit(1 if b else 0)
