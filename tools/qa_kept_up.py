#!/usr/bin/env python3
"""The Claim and the Unmapped keep up with the rest of the game.

    PYTHONPATH=.:tools python3 tools/qa_kept_up.py

Kyle, 26 Dec 2026: "are we keeping updates on props and loot for The Claim and the Unmapped?" They weren't: the Unmapped's maps were three days behind and
the town's props two weeks. So this fails when either of them is behind, and says what to run.
  props   tools/build_town_catalog.py: look at each new picture, leave it out by name (EXCLUDE) or let it in
  maps    tools/build_unmapped_clips.py
  loot    world/unmapped/gear.py takes it from the game's own loot files, so there's only its size to look at
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]


def main():
    bad = []
    import build_town_catalog as T
    new = T.waiting()
    if new:
        bad.append(f"{len(new)} new props that The Claim hasn't got and nobody's left out, {', '.join(Path(f).stem for f in new[:6])}...: tools/build_town_catalog.py")
    import build_unmapped_clips as U
    with contextlib.redirect_stdout(io.StringIO()):
        from world.unmapped.gear import pool
        from world.zone_manager import ZoneManager
        zm = ZoneManager()
        n = len(pool())
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))
    d = json.loads(U.OUT.read_text(encoding="utf-8"))
    late = set(U.maps(zm, enc)) - set(d.get("looked") or [])
    if late:
        bad.append(f"{len(late)} maps that the Unmapped's never been cut from: tools/build_unmapped_clips.py")
    gone = {c["zone"] for c in d["clips"]} - set(zm.zones)
    if gone:
        bad.append(f"the Unmapped's cut from {len(gone)} maps that aren't there any more")
    if n < 5000:
        bad.append(f"the Unmapped only drops {n} different things")
    for b in bad:
        print("  -", b)
    print(f"kept up: {'OK' if not bad else f'{len(bad)} behind'} ({len(d['clips'])} pieces of {len({c['zone'] for c in d['clips']})} maps in the Unmapped, {n} things it can drop)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
