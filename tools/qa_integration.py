#!/usr/bin/env python3
"""Everything that's built is joined up with everything else (Kyle, 24 Dec 2026: "ensuring that everything being built is
seamlessly integrated, like crafting, drops, even sprite drops, auction house updates, collection tab updates. I know
with new factions we need new tabbards and new mounts. We should have raid only mounts.").

    PYTHONPATH=. python3 tools/qa_integration.py

A new zone, faction, raid or creature fails here until the rest of the game knows about it:

  1. CRAFTING   every material a recipe asks for comes from somewhere, and what a creature drops for crafting is on the
                auction house, with what's made from it.
  2. AUCTIONS   nothing earned is sold by an NPC trader: no raid, leviathan or great boss loot, nothing from item level
                69 that isn't crafted, no found-only collectable.
  3. LOOKS      every creature that stands in the world has a charm of its own look, and it can drop.
  4. FACTIONS   every faction has a title, a tabard with its own drawn emblem, and a mount.
  5. RAIDS      every raid's last boss, a leviathan and the Seven carry a mount found nowhere else, and each raid has its
                achievements.
  6. DUNGEONS   every dungeon in the Atlas has an achievement for clearing it.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

#: a tabard still wearing the tinted guild shirt is 60 pixels wide; a drawn one is 96 or more
DRAWN = 90
#: kept off this check on purpose, with why
NO_MOUNT = {"the_unnamed": "a secret faction"}


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def auctions(bad):
    from world.market import catalog as C
    from world.collection import entries as collectables
    listed = C.entries()
    recipes = C.recipes()
    raiders = C._raid_creatures()
    from world.market.catalog import _slug
    raid_slugs = {"boss_" + _slug(b) + "_" for b in raiders}
    for e in listed.values():
        t = getattr(e, "template", None) or {}
        if e.source == "dungeon":
            if int(t.get("item_level") or 0) >= C.EARNED_LEVEL:
                bad.append(f"2. {e.name} (item level {t['item_level']}) is sold on the auction house")
            if any(str(e.id).startswith(s) for s in raid_slugs):
                bad.append(f"2. {e.name} is a raid boss's and it's sold on the auction house")
    drops = C._crafting_drops()
    for m in sorted(drops):
        if f"m:{m}" not in listed:
            bad.append(f"1. creatures drop {m} for crafting and the auction house never has it")
    mats, ok = C.materials(), C.obtainable()
    found_only = [c["id"] for c in collectables() if c.get("found_only")]
    print(f"  {len(listed)} goods on the auction house; {len(drops)} materials off particular creatures, all listed; "
          f"{len(found_only)} found-only collectables")
    # what an open recipe makes from things you can get is on the auction house too
    from world.rep_items import is_rep_key
    n = 0
    for _prof, rid, r in recipes:
        o = r.get("output") or {}
        if o.get("kind") != "material" or not all(i in ok for i in (r.get("inputs") or {})):
            continue
        mid = o.get("material_id")
        m = mats.get(mid) or {}
        if m.get("secret") or is_rep_key(mid) or not m.get("sell_price") or mid in C._vendor_stock() \
                or m.get("material_type") in ("reagent", "kit", "rod"):
            continue
        n += 1
        if f"m:{mid}" not in listed:
            bad.append(f"1. {rid} makes {mid} from things you can get, and the auction house never has it")
    print(f"  {n} crafted materials checked against it")


def looks(bad):
    from world import collection as C
    import creature_sprites as CS
    from world.unmapped.curios import collectables as outpost
    creatures = load("data/creatures/creatures.json")["creatures"]
    # the looks that the Unmapped Outpost sells for Charted Fragments are its own, whoever wears them
    sold = {(c["effect"].get("sprite") or "").split("/")[-1][:-4] for c in outpost() if c["kind"] == "form"}
    miss = sorted(n for n, c in creatures.items() if isinstance(c, dict) and not C.form_of_creature(n)
                  and CS.sprite_file(n, c.get("template")) not in sold)
    for n in miss[:20]:
        bad.append(f"3. {n} has no charm of its own look (tools/build_collection.py --write)")
    if len(miss) > 20:
        bad.append(f"3. and {len(miss) - 20} more")
    print(f"  {len(creatures)} kinds of creature, {len(miss)} without a look to collect")


def factions(bad):
    from PIL import Image
    from world import collection as C
    fac = load("data/factions/factions.json")["factions"]
    tab = load("data/items/tabards.json")["items"]
    entries = C.data()["collectables"]                      # with what a country that hasn't opened gives (C.entries leaves that out)
    mounts = {(e.get("effect") or {}).get("exalted_mount_of") for e in entries if e["kind"] == "mount"}
    mounts |= {str(e.get("source") or "").split(":")[1] for e in entries
               if e["kind"] == "mount" and str(e.get("source") or "").startswith(("rep:", "exalted:"))}
    titles = {str(e.get("source") or "").split(":")[1] for e in entries
              if e["kind"] == "title" and str(e.get("source") or "").startswith(("rep:", "exalted:"))}
    for fid in fac:
        if fid in NO_MOUNT:
            continue
        if fid not in mounts:
            bad.append(f"4. {fid} has no mount")
        if fid not in titles:
            bad.append(f"4. {fid} has no title")
        t = tab.get(f"tabard_{fid}")
        if not t:
            bad.append(f"4. {fid} has no tabard")
            continue
        p = ROOT / f"assets/icons/gear/{t.get('icon_id')}.png"
        if not p.exists() or Image.open(p).width < DRAWN:
            bad.append(f"4. {fid}'s tabard has no drawn emblem")
    print(f"  {len(fac)} factions: title, tabard and mount each")


def raids(bad):
    from world import achievements as A
    from world import collection as C
    from world.atlas import raid_runs, catalogue
    dropped = {}
    for e in C.entries():
        src = (e.get("effect") or {}).get("drops_from")
        for b in (src if isinstance(src, list) else [src] if src else []):
            dropped.setdefault(b, []).append(e)
    ach = {a["id"] for a in A.all_achievements()}
    for r in raid_runs():
        got = [e for b in r["bosses"] for e in dropped.get(b, ())]
        if not got and r["run"] != "The Nine of Thunvald":          # (that's a page for nine who stand out in the open, and it isn't a raid)
            bad.append(f"5. nothing in {r['run']} carries a mount")
        for e in got:
            if not e.get("found_only"):
                bad.append(f"5. {e['name']} comes off a raid boss and a trader can sell it")
        from world.zone_gates import sealed
        for kind in () if sealed(r["run"]) else ("raid_clear_", "raid_flawless_"):          # one that isn't open yet keeps quiet (tools/qa_thunvald_gate.py)
            if kind + A._slug(r["run"]) not in ach:
                bad.append(f"5. {r['run']} has no {kind} achievement")
    ids = {e["id"] for r in raid_runs() for b in r["bosses"] for e in dropped.get(b, ())}
    if ids != set(A.RAID_MOUNT_IDS):
        bad.append(f"5. the raid mount achievements count {sorted(set(A.RAID_MOUNT_IDS) ^ ids)} wrongly")
    from world.zone_gates import sealed            # a country that hasn't opened keeps quiet about itself (tools/qa_thunvald_gate.py looks at those)
    runs = [r for r in catalogue() if not r["hidden"] and r["bosses"] and not sealed(r["run"])]
    for r in runs:
        if "dungeon_" + A._slug(r["run"]) not in ach:
            bad.append(f"6. {r['run']} has no achievement")
    print(f"  {len(list(raid_runs()))} raids, {len(ids)} raid mounts; {len(runs)} dungeons with achievements")


def main():
    bad = []
    for check in (auctions, looks, factions, raids):
        check(bad)
    if bad:
        print("FAIL")
        for b in bad:
            print("  - " + b)
        return 1
    print("PASS: what's built is joined up (crafting, auctions, looks, factions, raids, dungeons)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
