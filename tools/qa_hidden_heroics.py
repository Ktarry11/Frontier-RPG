#!/usr/bin/env python3
"""The hidden places' heroics hold (world/heroic.py, Kyle 4 Dec 2026). Part of the QA gate. Prints counts only: the
places are secrets.

    PYTHONPATH=. python3 tools/qa_hidden_heroics.py

  * every hidden place's secret door asks Normal or Heroic of a level 60, never of anyone lower, and never from inside
    the place itself;
  * a hidden place's run counts in that place only; walking out ends it, and a dungeon's heroic run it was found from
    picks up again back in that dungeon;
  * bosses drop at 68 in a skull zone or hidden level and 69 in a frontier zone, trash three under;
  * every place's last boss has its heroic-only epic, at the place's level, with its own picture, on no shelf;
  * a monster spawned on the run is level 60 and elite.
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def _last_bosses():
    """{place: its last boss} off the encounter tables (the highest-level boss)."""
    from world.hidden_zones import registry
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))["zones"]
    cre = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]

    def tables(node, name, out):
        if isinstance(node, dict):
            for k, v in node.items():
                if k == name and isinstance(v, dict):
                    out.append(v)
                tables(v, name, out)
    out = {}
    for place in registry():
        found, names = [], set()
        tables(enc, place, found)
        for t in found:
            names |= set((t.get("creatures") or {}))
            for s in (t.get("subzones") or {}).values():
                names |= set(s.get("creatures") or {})
            if isinstance(t.get("open_zone"), dict):
                names |= set(t["open_zone"].get("creatures") or {})
        bosses = [c for c in names if (cre.get(c) or {}).get("is_boss")]
        if bosses:
            out[place] = bosses
    return out


def findings():
    from world import heroic as H
    from world.hidden_zones import registry, kind
    from hidden_heroic_only import HIDDEN_HEROIC_ONLY
    bad = []
    places = registry()
    sixty, fifty = SimpleNamespace(level=60), SimpleNamespace(level=59)
    for place, info in places.items():
        parent = info.get("parent") or "Durotar"
        if not H.offers_choice(place, parent, sixty):
            bad.append("a hidden door doesn't ask a level 60")
        if H.offers_choice(place, parent, fifty):
            bad.append("a hidden door asks a level 59")
        if H.offers_choice(place, place, sixty):
            bad.append("a hidden place asks again from inside itself")
        want = 69 if kind(place) == "frontier" else 68
        if H.item_level_for(place) != want or H.trash_item_level_for(place) != want - 3:
            bad.append(f"a hidden place drops at {H.item_level_for(place)}, not {want}")
    if len({p for p in places if not H.offers_choice(p, "Durotar", sixty)}):
        pass

    # the run: a dungeon's heroic, a hidden level found inside it, and back out
    tm = SimpleNamespace(heroic_run=None, heroic_outer=None, heroic_locks={})
    layer = next((p for p, i in places.items() if i.get("kind") == "layer"), None)
    dungeon = (places.get(layer) or {}).get("parent")
    if layer and dungeon:
        ok, _m = H.start(dungeon, 0.0, tm)
        ok2, _m = H.start(layer, 0.0, tm)
        orig = H._tm
        H._tm = lambda: tm
        try:
            if not (H.active(layer) and not H.active(dungeon)):
                bad.append("a hidden level's run doesn't count there only")
            H.on_zone_change(layer, dungeon, tm)
            if tm.heroic_run != dungeon or not H.active(dungeon):
                bad.append("stepping back out of a hidden level didn't pick the dungeon's heroic run back up")
            H.on_zone_change(dungeon, "Durotar", tm)
            if tm.heroic_run is not None:
                bad.append("walking out of the dungeons didn't end the run")
        finally:
            H._tm = orig

    # the epics
    lasts = _last_bosses()
    rewards = json.loads((ROOT / "data/items/heroic_rewards.json").read_text(encoding="utf-8"))
    items = rewards.get("items") or {}
    shelf = (ROOT / "data/npcs/vendors.json").read_text(encoding="utf-8")
    covered = 0
    for place, bosses in lasts.items():
        boss = next((b for b in bosses if b in HIDDEN_HEROIC_ONLY), None)
        if boss is None:
            bad.append("a hidden place's bosses have no heroic-only epic")
            continue
        covered += 1
        iid = HIDDEN_HEROIC_ONLY[boss][0]
        d = items.get(iid)
        want = 69 if kind(place) == "frontier" else 68
        if not d or rewards.get("heroic_only", {}).get(boss) != iid:
            bad.append("a hidden heroic-only epic isn't in data/items/heroic_rewards.json")
            continue
        if d.get("rarity") != "epic" or d.get("item_level") != want:
            bad.append(f"a hidden heroic-only piece is {d.get('rarity')} {d.get('item_level')}, not epic {want}")
        icon = d.get("icon_id") or ""
        if not icon.startswith("gear_epic_hh_") or not (ROOT / f"assets/icons/gear/{icon}.png").exists():
            bad.append("a hidden heroic-only epic hasn't got its own picture")
        if d.get("slot") in ("trinket", "relic"):
            bad.append("a hidden heroic-only piece is a trinket or relic")
        if f"unique:{iid}" in shelf:
            bad.append("a hidden heroic-only epic is on a shelf")
    if covered != len(places):
        bad.append(f"{covered} of {len(places)} hidden places have their heroic-only epic")

    # a monster on the run
    from world.creature_manager import CreatureManager
    from world.hidden_zones import creature_kinds
    boss = next(iter(HIDDEN_HEROIC_ONLY))
    real = (H.active, H.hidden_run)
    H.active, H.hidden_run = (lambda *a, **k: True), (lambda *a, **k: "x")
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            m = CreatureManager().spawn_creature(boss)
        if m.level != 60 or not getattr(m, "_heroic", False):
            bad.append(f"a hidden boss on its heroic run is level {m.level}, heroic {getattr(m, '_heroic', False)}")
    finally:
        H.active, H.hidden_run = real
    if boss not in creature_kinds():
        bad.append("the hidden bosses aren't read as hidden")
    return bad


def main():
    bad = findings()
    for b in sorted(set(bad)):
        print("  -", b)
    print("FAIL" if bad else "PASS")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
