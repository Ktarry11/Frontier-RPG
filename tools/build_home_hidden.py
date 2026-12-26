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
          "April": ("The Winter Ground", "tools.handbuilt_home_winter_ground", "The snow's gone soft back here, and there's something green in it, and it's only the one leaf."),
          "Noon": ("Darkshore South", "tools.handbuilt_home_darkshore_south", "It's warm in here. There's a bar of light on the ground, and it's got an edge to it, and there's sand in it."),
          "The Shady Rest": ("The Drowned Road", "tools.handbuilt_home_dustwallow_road", "There's a flagstone, and it's black, and it's still hot. You can smell woodsmoke, and somebody's supper."),
          "The Old Bed": ("The Headwaters", "tools.handbuilt_home_headwaters", "The ground's all round stones back here, and they're bone dry, and they go off downhill in a line."),
          "Low Water": ("The Standing Sea", "tools.handbuilt_home_standing_sea", "There's a wet footprint, and it's going down, and there's another one in front of it."),
          "The Turlough": ("The Undelivered", "tools.handbuilt_home_undelivered", "It's bare grey stone back here, and it's been washed. There's a small blue flower in the crack, and it's never seen a sorting office."),
          "The Garden Under the Roof": ("The Dark Quarter", "tools.handbuilt_home_dark_quarter", "There's a rope, and it goes down. There's a warm wind coming up, and you can smell leaves."),
          "The Wet Season": ("The Slack Tide", "tools.handbuilt_home_slack_tide", "There's white sand on the ground here, as fine as flour. Somebody's left their shoes."),
          "The Black Beach": ("The Giant's Hall", "tools.handbuilt_home_mantelpiece", "There's a draft down here at the level of your knees, and it's salt. There's a pinch of black sand on the boards."),
          "The Sixteen Lakes": ("The Quiet Kingdom", "tools.handbuilt_home_quiet_kingdom", "You can hear water, and there isn't any. There's one yellow leaf lying here, and it's wet."),
          "The Crater Floor": ("The Open Cage", "tools.handbuilt_home_open_cage", "It smells of warm grass and cattle in here. The ground goes down, and it goes on going down."),
          "The Skeleton Coast": ("The Falling Star", "tools.handbuilt_home_falling_star", "There's fog coming out of this, and it's cold, and there's orange sand in the bottom of it."),
          "The Valley of Doves": ("The Red Lagoon", "tools.handbuilt_home_red_lagoon", "There's a feather on the ground here, and it's gray, and it isn't off anything that lives by that lake. Somebody's painted a small red border on the rock."),
          "Eighteen Floors Down": ("The Valley of Doves", None, "There's a round stone, as tall as you are, and it's been rolled to one side. There's a draft, and it smells of old suppers."),
          "The Painted Dark": ("The Last Lamp: Under the Oil", "tools.handbuilt_home_hush_deeps", "There's a handprint on the wall in here, and it's red. It's small. Somebody's come down this way in a hurry, and there isn't any oil on the floor."),
          "The Tsingy": ("The Skeleton Coast", None, "The rock's got an edge to it here. There's a bit of blue rope tied around the first one."),
          "The Flooded Forest": ("The Wet Season", None, "There's black water in the sand, and there's a leaf floating on it that's as big as a door."),
          # the two that are behind one of those: the parent's a hidden map itself (tools/handbuilt_skull_zones.py)
          "The Tickle": ("Noon", None, "There's a cold wind coming out of this, and there's snow in it, and it smells of frying bread."),
          "The Batad Terraces": ("Low Water", None, "Somebody's cut a step here. It's green on the top, and there's another one above it.")}


def main():
    from tools.handbuilt_skull_zones import PORTALS as SKULL_PORTALS
    from tools.handbuilt_hidden_layers import PORTALS as LAYER_PORTALS
    PORTALS = {**LAYER_PORTALS, **SKULL_PORTALS}
    doc = json.loads(D.PATH.read_text(encoding="utf-8"))
    keep = [s for s in doc["secrets"] if not s.get(TAG)]
    out = []
    for to, (parent, name, found) in HIDDEN.items():
        mod = importlib.import_module(name or "tools.handbuilt_skull_zones")
        with contextlib.redirect_stdout(io.StringIO()):
            tm = mod.generate_floor(parent) if name and hasattr(mod, "generate_floor") else mod.generate() if name else mod.build_zone(parent)
        taken = P3.taken_tiles(keep + out, parent)
        cands = P3.glades(tm, taken) or P3.nooks(tm, taken)
        cands = [c for c in cands if name and D._hinted(tm, mod, dict(c, kind="glade"), 11)] or cands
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
