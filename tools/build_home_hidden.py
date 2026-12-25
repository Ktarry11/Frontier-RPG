#!/usr/bin/env python3
"""The ways into the hidden maps that hang off the homebrew zones. Idempotent: replaces its own entries in data/world/secrets.json (tagged "home_hidden") and never touches anyone else's.
Placed blind, by the rules in docs/secret_rules.md and with Un'Goro's way of choosing (tools/build_ungoro_secrets.py). This prints counts only. Kyle is never told where.

    PYTHONPATH=.:tools python3 tools/build_home_hidden.py
"""
import contextlib
import importlib
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
import build_desolace_secrets as D      # noqa: E402
import build_secrets_pass3 as P3        # noqa: E402

TAG = "home_hidden"
#: hidden map -> (its parent, the parent's map module, what you see when you've found it)
HIDDEN = {"The Far Bank": ("The Old Herd", "tools.handbuilt_home_old_herd", "There's a dent in the floor of this, as big as a bed, and it's got a heel."),
          "April": ("The Winter Ground", "tools.handbuilt_home_winter_ground", "The snow's gone soft back here, and there's something green in it, and it's only the one leaf.")}


def main():
    from tools.handbuilt_skull_zones import PORTALS
    doc = json.loads(D.PATH.read_text(encoding="utf-8"))
    keep = [s for s in doc["secrets"] if not s.get(TAG)]
    out = []
    for to, (parent, name, found) in HIDDEN.items():
        mod = importlib.import_module(name)
        with contextlib.redirect_stdout(io.StringIO()):
            tm = mod.generate()
        taken = P3.taken_tiles(keep + out, parent)
        cands = P3.glades(tm, taken) or P3.nooks(tm, taken)
        cands = [c for c in cands if D._hinted(tm, mod, dict(c, kind="glade"), 11)] or cands
        if not cands:
            print(f"FAILED: no room for the way into {to}")
            return 1
        c = max(cands, key=lambda c: c["depth"])
        sx, sy = c["spot"]
        tx, ty = PORTALS[to]
        out.append({"id": "door_" + to.lower().replace(" ", "_"), "zone": parent, "kind": "glade", "passage": c["passage"], "area": c["area"], "mask": c.get("mask"), "cache": None, "vendor": None,
                    "door": {"x": sx, "y": sy + 1, "to": to, "tx": tx, "ty": ty}, "found_text": found, TAG: True, "added": "25 Dec 2026 (tools/build_home_hidden.py)"})
    doc["secrets"] = keep + out
    D.PATH.write_text(json.dumps(doc, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(out)} ways in")
    return 0


if __name__ == "__main__":
    sys.exit(main())
