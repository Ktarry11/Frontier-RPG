"""
The level 60 world epics (tools/build_world_epics.py; Kyle, 11 Dec 2026: "I know we have a lack of world drop epics
too", "general epics should feel different and fun", "dont forget we have many classes + specs").

  1. about 30 world epics at required level 59-60 (the standing target), and all 30 hand-built ones are in the pool
     (a rerun of tools/build_epic_drops.py rewrites the file; it runs build_world_epics.py after itself)
  2. every proc on a world or dungeon epic names its % chance and has a cooldown, and says what it does
  3. a hand-built caster piece boosts two schools a class casts together, never one alone
  4. every one of the 97 specs can wear and wants at least 3 of the level 59-60 world epics
"""
import contextlib
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))


def findings():
    bad = []
    d = json.loads((ROOT / "data/loot/epic_drops.json").read_text(encoding="utf-8"))
    import build_world_epics as B
    world = d["world"]
    mine = [i for i in world if str(i.get("item_id", "")).startswith(B.PREFIX)]
    if len(mine) != len(B.ROWS):
        bad.append(f"{len(mine)} of {len(B.ROWS)} hand-built level 60 world epics in the pool: run "
                   f"tools/build_world_epics.py")
    at60 = [i for i in world if i.get("required_level", 0) >= 59]
    if len(at60) < 30:
        bad.append(f"only {len(at60)} world epics at 59-60")
    for i in world + d.get("dungeon", []):
        pr = i.get("proc") or {}
        if pr and pr.get("trigger") != "on_kill" and not (pr.get("chance") and "icd" in pr and pr.get("describe")):
            bad.append(f"{i['name']}: a proc without its chance, cooldown or text")
    for i in mine:
        sch = [k for k in (i.get("secondary_stats") or {}) if k.endswith("_spell_power") and k != "spell_power"]
        if len(sch) == 1:
            bad.append(f"{i['name']}: boosts {sch[0]} alone")
    from build_sea_coral_quests import spec_audit
    with contextlib.redirect_stdout(io.StringIO()):
        _sb, fewest, _ns, _nc = spec_audit(at60)
    if fewest < 3:
        bad.append(f"a spec gets only {fewest} of the level 59-60 world epics")
    return bad


if __name__ == "__main__":
    b = findings()
    for x in b:
        print(" -", x)
    print("world epics OK" if not b else f"FAILED: {len(b)}")
    sys.exit(1 if b else 0)
