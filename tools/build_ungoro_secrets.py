#!/usr/bin/env python3
"""Un'Goro Crater's hidden caches, on its four open maps. Idempotent; replaces its own entries in data/world/secrets.json
(tagged "ungoro") and never touches anyone else's. The rules and the choosing are Desolace's
(tools/build_desolace_secrets.py): a spot the eye goes to, placed blind, clear of every road, person and giant's walk.
This prints counts only. Kyle is never told where.

    PYTHONPATH=. python3 tools/build_ungoro_secrets.py
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_desolace_secrets as D      # noqa: E402

D.TAG = "ungoro"
D.MAPS = {"The Lakkari Basin": ("tools.handbuilt_ungoro_basin", 3, 49),
          "The Terror Run": ("tools.handbuilt_ungoro_run", 3, 51),
          "Fire Plume Ridge": ("tools.handbuilt_ungoro_ridge", 3, 53),
          "The Understory": ("tools.handbuilt_ungoro_understory", 3, 54)}
D.FOUND = {
    "glade": ["The leaves close up again behind you.", "Something small has been sleeping in here.",
              "Nothing big could ever have fitted through that.", "Somebody was here before the jungle was."],
    "behind": ["Somebody's been hiding back here.", "You can't be seen from the path at all."],
    "island": ["There's solid ground out here."],
}


def main():
    doc, secrets, bad = D.build()
    if bad:
        print("FAILED - fix the maps, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    for s in secrets:
        s["added"] = "22 Dec 2026 (tools/build_ungoro_secrets.py)"
    doc["secrets"] = [s for s in doc["secrets"] if not s.get(D.TAG)] + secrets
    D.PATH.write_text(json.dumps(doc, ensure_ascii=False) + "\n", encoding="utf-8")
    c = Counter(s["zone"] for s in secrets)
    print(f"{len(secrets)} Un'Goro caches: " + ", ".join(f"{z} {c[z]}" for z in D.MAPS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
