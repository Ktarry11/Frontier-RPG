#!/usr/bin/env python3
"""Can crafting gear every spec from 1 to 60? (read-only audit)

    PYTHONPATH=. python3 tools/audit_crafting_path.py [--detail]

Kyle, 2 Dec 2026, picking all four crafting directions: recipe hunting, a gearing path audit, specialisations and
profession quests. Standing vision: "crafting must be a full gearing path from 1 to 60 just like dungeons and the open
world, and fully viable endgame gear should be obtainable from either crafting or raids".

Every crafted piece of gear in every trade's recipe file is read for slot, armour type, weapon type, the item's OWN
stat template (item.stat_template, which is what the game rolls on), required level, item level and rarity. Specs come
from data/items/spec_gear.json and collapse into GEAR PROFILES (armour type + stat template), since a resto shaman and
an invention tinker want the same items. For each profile, each level band and each slot it reports whether a crafter
can make that player something to wear. Weapons count when the class can wield the type and the template matches.

It also reports: where the output's summary template disagrees with the item it makes (output.stat_template is
metadata; the item's own one is what drops on you), how the level-60 crafted best compares with the best dungeon and
raid pieces, and how each trade's recipes split between trainer, vendor and world sources.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

BANDS = [(1, 10), (11, 20), (21, 30), (31, 40), (41, 50), (51, 59), (60, 60)]
ARMOR_SLOTS = ["head", "shoulder", "chest", "wrist", "hands", "waist", "legs", "feet"]
ANY_SLOTS = ["back", "neck", "finger", "trinket"]
SLOT_ALIAS = {"cloak": "back", "ring": "finger", "ring1": "finger", "ring2": "finger", "trinket1": "trinket",
              "trinket2": "trinket", "shoulders": "shoulder", "bracers": "wrist", "gloves": "hands", "belt": "waist",
              "boots": "feet", "neck": "neck"}


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def recipe_files():
    """(trade, recipe) for every recipe in every trade."""
    d = load("data/crafting/recipes.json")["professions"]
    for trade, v in d.items():
        rs = v.get("recipes", v) if isinstance(v, dict) else v
        for r in (rs.values() if isinstance(rs, dict) else rs):
            if isinstance(r, dict):
                yield trade, r
    for f in sorted(ROOT.glob("data/*/recipes.json")):
        if f.parent.name == "crafting":
            continue
        doc = json.loads(f.read_text(encoding="utf-8"))
        rs = doc.get("recipes", doc) if isinstance(doc, dict) else doc
        for r in (rs.values() if isinstance(rs, dict) else rs):
            if isinstance(r, dict):
                yield r.get("profession") or f.parent.name, r


def crafted_gear():
    out, mismatch = [], []
    for trade, r in recipe_files():
        o = r.get("output") or {}
        it = o.get("item")
        if not isinstance(it, dict) or not it.get("slot"):
            continue
        slot = SLOT_ALIAS.get(it["slot"], it["slot"])
        tmpl = it.get("stat_template")
        if o.get("stat_template") and tmpl and o["stat_template"] != tmpl:
            mismatch.append((trade, r.get("name"), o["stat_template"], tmpl))
        out.append({"trade": trade, "name": r.get("name"), "slot": slot, "armor": it.get("armor_type"),
                    "weapon": it.get("weapon_type"), "tmpl": tmpl, "req": int(it.get("required_level") or 1),
                    "ilvl": int(it.get("item_level") or 0), "rarity": it.get("rarity"),
                    "source": r.get("source") or "trainer", "skill": int(r.get("skill_required") or 0),
                    # a specialisation's exclusive (world/specialisations.py): only that specialist can make it
                    "spec": r.get("specialisation")})
    return out, mismatch


def band_of(req):
    for lo, hi in BANDS:
        if lo <= req <= hi:
            return (lo, hi)
    return BANDS[-1]


def main():
    detail = "--detail" in sys.argv
    gear, mismatch = crafted_gear()
    specs = {k: v for k, v in load("data/items/spec_gear.json").items() if not k.startswith("_")}
    weapons = load("data/items/weapon_types.json")
    cwm = weapons["class_weapon_map"]

    profiles = defaultdict(list)          # (armor, template) -> [spec]
    for sid, s in specs.items():
        profiles[(s["armor_type"], s["stat_template"])].append(sid)

    print(f"{len(gear)} crafted pieces of gear across {len({g['trade'] for g in gear})} trades; "
          f"{len(specs)} specs in {len(profiles)} gear profiles\n")

    # ---- per profile x band x slot
    holes_total = Counter()
    rows = []
    for (armor, tmpl), sids in sorted(profiles.items()):
        classes = {specs[s]["class"] for s in sids}
        holes = []
        for band in BANDS:
            for slot in ARMOR_SLOTS:
                ok = any(g["slot"] == slot and g["armor"] == armor and g["tmpl"] == tmpl and band_of(g["req"]) == band
                         for g in gear)
                if not ok:
                    holes.append((band, slot))
            for slot in ANY_SLOTS:
                ok = any(g["slot"] == slot and g["tmpl"] == tmpl and band_of(g["req"]) == band for g in gear)
                if not ok:
                    holes.append((band, slot))
            can = set()
            for c in classes:
                can |= set(cwm.get(c, []))
            ok = any(g["slot"] in ("main_hand", "two_hand", "one_hand", "weapon") and g["weapon"] in can
                     and g["tmpl"] == tmpl and band_of(g["req"]) == band for g in gear)
            if not ok:
                holes.append((band, "weapon"))
        per_slot = len(ARMOR_SLOTS) + len(ANY_SLOTS) + 1
        filled = len(BANDS) * per_slot - len(holes)
        rows.append((filled / (len(BANDS) * per_slot), armor, tmpl, sids, holes))
        for b, sl in holes:
            holes_total[sl] += 1
    print("GEAR PROFILES: share of (level band x slot) a crafter can fill")
    for share, armor, tmpl, sids, holes in sorted(rows):
        print(f"  {share:5.0%}  {armor:8} {tmpl:16} ({len(sids)} specs)")
        if detail:
            by_band = defaultdict(list)
            for b, sl in holes:
                by_band[b].append(sl)
            for b in BANDS:
                if by_band[b]:
                    print(f"           {b[0]:>2}-{b[1]:<2} missing: {', '.join(by_band[b])}")
    print("\nMOST MISSED SLOTS (profile x band holes):", dict(holes_total.most_common()))

    # ---- by band, all profiles
    print("\nCRAFTED GEAR BY LEVEL BAND (pieces, best rarity mix)")
    for band in BANDS:
        gs = [g for g in gear if band_of(g["req"]) == band]
        print(f"  {band[0]:>2}-{band[1]:<2} {len(gs):5}  {dict(Counter(g['rarity'] for g in gs))}")

    # ---- endgame comparison
    top = sorted((g for g in gear if g["req"] >= 58), key=lambda g: -g["ilvl"])
    print(f"\nLEVEL 58-60 CRAFTED: {len(top)} pieces; item levels {Counter(g['ilvl'] for g in top).most_common(8)}")
    print("  rarity:", dict(Counter(g["rarity"] for g in top)))
    try:
        from collections import Counter as C
        heroic = load("data/items/heroic_rewards.json")
        ilv = [v.get("item_level") for v in (heroic.get("items", heroic).values() if isinstance(heroic, dict) else heroic)
               if isinstance(v, dict) and v.get("item_level")]
        if ilv:
            print(f"  heroic dungeon rewards: item levels {C(ilv).most_common(5)}")
    except Exception:
        pass

    # ---- sources
    print("\nRECIPE SOURCES BY TRADE (gear recipes)")
    for t in sorted({g["trade"] for g in gear}):
        c = Counter(g["source"] for g in gear if g["trade"] == t)
        n = sum(c.values())
        print(f"  {t:15} {n:4}  " + ", ".join(f"{k} {v / n:.0%}" for k, v in c.most_common()))

    print(f"\nSUMMARY TEMPLATE DISAGREES WITH THE ITEM: {len(mismatch)} recipes "
          f"(e.g. {mismatch[:3]})" if mismatch else "\nsummary templates all agree")


if __name__ == "__main__":
    main()
