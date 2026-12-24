#!/usr/bin/env python3
"""The Dungeon Atlas holds up (world/atlas.py, ui/screens/atlas_screen.py, docs/dungeon_atlas_design.md).

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/qa_atlas.py

  1. Every dungeon boss is in exactly one run; every visible run has a parent zone and a level range.
  2. A hidden dungeon is never listed before it's discovered, and once it is it says where it hangs off.
  3. The record learns, and saves, account-wide: fights, abilities, drops, rules, discoveries.
  4. THE NUMBERS ARE EXACT (Kyle: "abilities need to be exact damage"). A kit ability's Atlas number is what the
     ability really sends into take_damage when it's used in the same fight, and data/atlas/abilities.json is fresh
     (rebuilt for a sample of bosses, it matches the file). If a balance change lands, rebuild it:
     tools/build_atlas_abilities.py.
"""
import contextlib
import io
import json
import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

SAMPLE = ("Baron Rivendare", "Thane Morrun the Unmade", "Herod", "Lady Sarevess", "The Wound's Heart")


def findings():
    from world import atlas
    from world.hidden_zones import registry
    from combat.encounters.base import _boss_dungeons
    bad = []
    atlas.reset_caches()
    cat = atlas.catalogue()

    # 1. the catalogue
    where = {}
    for d in cat:
        for b in d["bosses"]:
            if b in where:
                bad.append(f"atlas: {b} is in two runs ({where[b]}, {d['run']})")
            where[b] = d["run"]
        where.update({b: d["run"] for b in d.get("mythic", [])})       # the wing that only opens on a mythic run (world/mythic.py)
        if not d["hidden"] and not d["parent"]:
            bad.append(f"atlas: {d['run']} has no parent zone")
        if not d["levels"] or not d["levels"][0]:
            bad.append(f"atlas: {d['run']} has no level range")
    for b in _boss_dungeons():
        if b not in where:
            bad.append(f"atlas: dungeon boss {b} isn't in the Atlas")
    # 1b. the lore is where the screen reads it (ui/screens/atlas_screen.py: lore["dungeons"][run], lore["bosses"][boss]).
    # From 14 to 17 Dec 2026 seven builders wrote theirs at the file's top level, where nothing shows it
    # (tools/atlas_lore.py). Hidden places keep their lore back on purpose, so only the visible runs are held to it.
    L = atlas.lore()
    stray = [k for k, v in L.items() if isinstance(v, str) and k != "_notes"]
    if stray:
        bad.append(f"atlas: {len(stray)} lore entries at the top of lore.json, where the Atlas can't see them "
                   f"(e.g. {stray[0]}): run tools/atlas_lore.py")
    # 1c. a dungeon rule that declares its Atlas text gets it (17 Dec 2026: rules written on the plain Encounter base,
    # and every wing's rule but the last, were dropped by tools/build_atlas_abilities.py)
    from combat.encounters import RULES, _load
    _load()
    book = atlas.ability_text().get("_rules") or {}
    for d in atlas.catalogue():
        want = {line[0] for p in d.get("parts") or [] if p in RULES for line in (getattr(RULES[p], "ATLAS", None) or ())}
        have = {e["name"] for e in (book.get(d["run"]) or {}).get("normal", []) + (book.get(d["run"]) or {}).get(
            "heroic", [])}
        if want - have:
            bad.append(f"atlas: {d['run']}'s rule text is missing ({sorted(want - have)}): run "
                       f"tools/build_atlas_abilities.py")
    for d in atlas.book():
        if d.get("hidden"):
            continue
        if d["run"] not in (L.get("dungeons") or {}):
            bad.append(f"atlas: {d['run']} has no story in lore.json's dungeons")
        bad += [f"atlas: {b} ({d['run']}) has no lore in lore.json's bosses" for b in d["bosses"]
                if b not in (L.get("bosses") or {})]

    # 1d. the raids and the leviathans have a page each, with every boss's fight on it, and nothing that reads the
    # catalogue as "every dungeon" sees them (24 Dec 2026)
    if any(d.get("kind") == "raid" for d in cat):
        bad.append("atlas: a raid is in catalogue(), so the callboards and the speedruns think it's a dungeon")
    for d in atlas.raid_runs():
        for b in d["bosses"]:
            n = len((atlas.ability_text().get(b) or {}).get("normal") or [])
            if n < 5:
                bad.append(f"atlas: {b} ({d['run']}) has {n} abilities written up: run tools/build_atlas_abilities.py")
            if atlas.page_of_boss(b) != d["run"] or not atlas.possible_drops(b, "normal"):
                bad.append(f"atlas: {b} ({d['run']}) has no page or no drops")

    # 2 and 3. hidden stays hidden; the record learns
    real = atlas.PATH
    tmp = Path(tempfile.mkdtemp()) / "account_atlas.json"
    try:
        atlas.use_path(tmp)
        rec = atlas.record()
        shown = {d["run"] for d in atlas.visible(rec)}
        hidden_runs = [d for d in cat if d["hidden"]]
        if any(d["run"] in shown for d in hidden_runs):
            bad.append("atlas: a hidden dungeon is listed before it's been discovered")
        if hidden_runs:
            h = hidden_runs[0]
            atlas.on_zone_entered(h["run"])
            if h["run"] not in {d["run"] for d in atlas.visible(atlas.record())}:
                bad.append("atlas: a discovered hidden dungeon doesn't appear")
            from ui.screens.atlas_screen import AtlasScreen
            loc = AtlasScreen._location(AtlasScreen.__new__(AtlasScreen), h)
            if not loc.startswith("Beneath"):
                bad.append("atlas: a hidden dungeon's location doesn't say what it's beneath")
        boss = next(b for d in cat if not d["hidden"] for b in d["bosses"])
        rec = atlas.record()
        rec.note_fought(boss)
        rec.note_ability(boss, "Test Ability", heroic=True)
        drop = (atlas.possible_drops(boss, "normal") or ["x"])[0]
        rec.note_drop(boss, drop)
        atlas.use_path(tmp)                          # read it back from the file
        again = atlas.record()
        if not (again.has_fought(boss, "normal") and "Test Ability" in again.seen_abilities(boss, "heroic")
                and drop in again.seen_drops(boss, "normal")):
            bad.append("atlas: the record didn't save and load")
        if again.has_fought(boss, "heroic"):
            bad.append("atlas: a normal fight counted as heroic")
    finally:
        atlas.use_path(real)

    # 4. exact numbers, and a fresh file
    import build_atlas_abilities as B
    from entities.loot_generator import LootGenerator
    from world.creature_manager import CreatureManager
    with contextlib.redirect_stdout(io.StringIO()):
        cm, gen = CreatureManager(), LootGenerator()
    book = atlas.ability_text()
    cre = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    for boss in SAMPLE:
        if boss not in where:
            continue
        lv = cre[boss]["level_range"][-1]
        for diff, level, heroic in (("normal", lv, False), ("heroic", 60, True)):
            eng, foe = B.setup(cm, gen, boss, level, heroic)
            fresh, _ = B.describe(eng, foe)
            if fresh != (book.get(boss) or {}).get(diff):
                bad.append(f"atlas: abilities.json is stale for {boss} ({diff}): run tools/build_atlas_abilities.py")
            # a real use of a single-target damage ability sends exactly the Atlas number
            ab = next((a for a in foe.abilities if a.kind == "damage" and not a.is_aoe and not a.hp_below), None)
            if ab is None:
                continue
            listed = next((e["text"] for e in fresh if e["name"] == ab.name), "")
            m = re.search(r"Deals ([\d,]+) ", listed)
            target = eng.allies[0]
            sent = []
            real_take = target.take_damage

            def take(amount, *a, **k):
                sent.append(int(amount))
                return real_take(amount, *a, **k)
            target.take_damage = take
            ab.turns_remaining = 0
            with contextlib.redirect_stdout(io.StringIO()):
                ab.use(foe, target, engine=eng)
            target.take_damage = real_take
            if not m or not sent or int(m.group(1).replace(",", "")) != sent[0]:
                bad.append(f"atlas: {boss} {ab.name} ({diff}) lists {m.group(1) if m else '?'} but sends "
                           f"{sent[0] if sent else 'nothing'}")
    return bad


def main():
    bad = findings()
    if bad:
        for b in bad:
            print("  -", b)
        return 1
    print("atlas OK - every boss filed, hidden stays hidden, the record keeps, the numbers are the real ones")
    return 0


if __name__ == "__main__":
    sys.exit(main())
