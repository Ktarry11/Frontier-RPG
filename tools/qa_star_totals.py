#!/usr/bin/env python3
"""My Totals on the constellation (world/star_totals.py): every number any star can give has a name there, and every rule has a sentence."""
import os
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT)]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
from world import constellation as C, star_totals as T  # noqa: E402


def main():
    named = {k for rows in T.LABELS.values() for k in rows}
    pool, bad = {}, {}
    for sid, s in C.sky()["stars"].items():
        for o in s.get("options") or [s]:
            for eff in (o.get("effects") or {}, o.get("own") or {}, *(o.get("else") or {}).values()):
                for k, v in eff.items():
                    k = C.RAW_INTO.get(k[4:], (k[4:],))[0] if k.startswith("raw_") else k
                    pool.setdefault(k, (v, sid))
    for k, (v, sid) in pool.items():
        try:
            said = k in named or T._turned(k, v) or (T._ability(k) if k.startswith("ability_") else k.startswith("law_") and T._rule(k, v))
        except Exception as e:                                   # noqa: BLE001
            said, sid = None, f"{sid} {e!r}"
        if not said or (isinstance(said, str) and "{" in said):
            bad[k] = sid
    for k, sid in sorted(bad.items()):
        print("  no words for", k, "from", sid)
    print(f"star totals: {'FAILED (%d)' % len(bad) if bad else 'OK'} ({len(pool)} kinds of thing)")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
