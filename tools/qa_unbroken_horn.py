"""
QA for the Unbroken Horn's quartermaster, shelf and recipes (tools/build_unbroken_horn.py).

Holds it to what Kyle asked for: the quartermaster stands in Bloodhoof once the town is whole (mq6_a_full_town); the
shelf climbs Friendly supplies, Honored item level 70 blues, Revered 72 epics, Exalted 75 epics, all worn at 60; every
crafting trade has four or more Horn recipes, the gear trades' making 72 and 75 epics and alchemy, enchanting and
cooking making raid consumables; every recipe is the Horn's (source vendor, faction unbroken_horn), wants skill 315 to
325, and is made of materials that exist; every consumable has its art and every enchantment its scroll; and through
the real faction code, a player at Honored is sold the Honored stock and sees the Revered and Exalted stock locked.
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

TRADES = ("blacksmithing", "leatherworking", "tailoring", "engineering", "woodworking", "jewelcrafting", "alchemy",
          "enchanting", "cooking")
LADDER = {"honored": ("rare", 70), "revered": ("epic", 72), "exalted": ("epic", 75)}


def findings():
    bad = []
    import build_unbroken_horn as H
    with contextlib.redirect_stdout(io.StringIO()):
        from world.recipe_manager import _load_all_recipes
        from world.faction_manager import get_faction_manager
        from world.vendor_stock import resolve_vendor_item
    vend = {v["vendor_id"]: v for v in json.loads((ROOT / "data/npcs/vendors.json").read_text(encoding="utf-8"))["vendors"]}
    qm = vend.get(H.QM)
    if qm is None or qm.get("zone") != "bloodhoof_approach" or "mq6_a_full_town" not in (qm.get("appears_after") or []):
        bad.append("the Horn's quartermaster doesn't stand in Bloodhoof once the town is whole")
    fd = json.loads((ROOT / "data/factions/factions.json").read_text(encoding="utf-8"))["factions"][H.FID]
    stock = ((fd.get("rewards") or {}).get("vendor_stock") or {}).get(H.QM) or {}
    if sorted(stock) != ["exalted", "friendly", "honored", "revered"]:
        bad.append(f"the shelf's standings are {sorted(stock)}")
    for tier, (rarity, ilvl) in LADDER.items():
        uniques = [s for s in stock.get(tier, []) if s.startswith("unique:")]
        if len(uniques) < 6:
            bad.append(f"{tier}: only {len(uniques)} pieces on the shelf")
        for sid in uniques:
            item = resolve_vendor_item(sid)
            if item is None:
                bad.append(f"{sid}: doesn't resolve")
            elif (item.rarity, item.item_level, item.required_level) != (rarity, ilvl, 60):
                bad.append(f"{sid}: {item.rarity} {item.item_level} worn at {item.required_level}, not {rarity} {ilvl}")
    for sid in stock.get("friendly", []):
        if resolve_vendor_item(sid) is None:
            bad.append(f"friendly {sid}: doesn't resolve")
    # the recipes
    recipes = _load_all_recipes()
    mine = {rid: (p, r) for rid, (p, r) in recipes.items() if rid.startswith("rep_horn_")}
    shelf = {s for v in stock.values() for s in v}
    mats = json.loads((ROOT / "data/gathering/materials.json").read_text(encoding="utf-8"))["materials"]
    cd = json.loads((ROOT / "data/consumables/consumable_types.json").read_text(encoding="utf-8"))
    cons = {r.get("consumable_id"): r for c in cd.values() if isinstance(c, list) for r in c if isinstance(r, dict)}
    en = json.loads((ROOT / "data/enchanting/enchants.json").read_text(encoding="utf-8"))["enchants"]
    by_trade = {}
    for rid, (p, r) in mine.items():
        by_trade[p] = by_trade.get(p, 0) + 1
        if rid not in shelf:
            bad.append(f"{rid}: not on the quartermaster's shelf")
        if r.get("source") != "vendor" or r.get("faction") != H.FID:
            bad.append(f"{rid}: not the Horn's pattern")
        if not 315 <= (r.get("skill_required") or 0) <= 325:
            bad.append(f"{rid}: skill {r.get('skill_required')}")
        for i in r.get("inputs") or {}:
            if i not in mats:
                bad.append(f"{rid}: {i} isn't a material")
        out = r.get("output") or {}
        if out.get("kind") in ("armor", "weapon"):
            it = out.get("item") or {}
            if it.get("rarity") != "epic" or it.get("item_level") not in (72, 75) or it.get("required_level") != 60:
                bad.append(f"{rid}: {it.get('rarity')} {it.get('item_level')}, not a 72 or 75 epic")
            if p not in ("blacksmithing", "leatherworking", "tailoring", "engineering", "woodworking",
                         "jewelcrafting"):
                bad.append(f"{rid}: gear from {p}")
        elif out.get("kind") == "consumable":
            if out.get("consumable_id") not in cons:
                bad.append(f"{rid}: makes {out.get('consumable_id')}, which isn't a consumable")
            elif not (ROOT / f"assets/icons/consumables/{out['consumable_id']}.png").exists():
                bad.append(f"{rid}: {out['consumable_id']} has no art")
        elif out.get("kind") == "material":
            if out.get("material_id") not in en or out.get("material_id") not in mats:
                bad.append(f"{rid}: {out.get('material_id')} isn't an enchantment with a scroll")
    for t in TRADES:
        if by_trade.get(t, 0) < 4:
            bad.append(f"{t}: {by_trade.get(t, 0)} Horn recipes, not four or more")
    # through the faction code: Honored is sold Honored's, and sees the rest locked
    fm = get_faction_manager()
    f = fm.factions.get(H.FID)
    if f is None:
        return bad + ["the Horn isn't a faction"]
    saved = f.standing
    try:
        f.standing = 9000
        sold = set(fm.vendor_unlocks(H.QM))
        if not set(stock["honored"]) <= sold or sold & set(stock["revered"] + stock["exalted"]):
            bad.append("at Honored the quartermaster doesn't sell exactly the Honored stock and below")
        if hasattr(fm, "vendor_locked"):
            locked = {e for e, _f, _t in fm.vendor_locked(H.QM)}
            if not set(stock["revered"] + stock["exalted"]) <= locked:
                bad.append("the Revered and Exalted stock isn't shown locked at Honored")
        f.standing = 42000
        if not set(stock["exalted"]) <= set(fm.vendor_unlocks(H.QM)):
            bad.append("at Exalted the Exalted stock isn't sold")
    finally:
        f.standing = saved
    # the tabard: sold at Friendly, a third of a tabard's guild rate, nothing in a heroic
    from world import tabards as T
    from world import callboard as CB
    if "unique:tabard_unbroken_horn" not in stock.get("friendly", []):
        bad.append("the Horn's tabard isn't on the Friendly shelf")
    item = resolve_vendor_item("unique:tabard_unbroken_horn")
    if item is None or T.faction_of(item) != H.FID or not T.guild_only(H.FID):
        bad.append("the Horn's tabard doesn't champion the Horn for the guild only")
    else:
        class _Q:
            commendations_week = None
        hero = type("_Hero", (), {"equipment": type("_E", (), {"slots": {"tabard": item}})(),
                                  "add_material": lambda self, m: None})()
        saved = f.standing
        try:
            f.standing = 12000
            CB.pay_commendations(_Q(), 4, hero)
            if f.standing - 12000 != round(4 * CB.REP_PER_COMMENDATION * T.guild_rate(H.FID)) or \
                    f.standing - 12000 >= 4 * CB.REP_PER_COMMENDATION:
                bad.append(f"4 Commendations in the Horn's tabard paid {f.standing - 12000} rep")
            f.standing = 12000
            fm.award_for_kill("nobody", zone=next(iter(fm.factions["orgrimmar"].dungeons)), is_boss=True,
                              heroic=True, tabard=H.FID)
            if f.standing != 12000:
                bad.append("the Horn's tabard moved a heroic kill's rep")
        finally:
            f.standing = saved
    return bad


def main():
    bad = findings()
    if bad:
        print(f"FAILED ({len(bad)}):")
        for b in bad:
            print("  -", b)
        return 1
    print("Unbroken Horn OK: the quartermaster, the 70/72/75 shelf, every trade's patterns, art, and the standing gates")
    return 0


if __name__ == "__main__":
    sys.exit(main())
