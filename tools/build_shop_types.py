"""Give every vendor a shop type (Kyle, 19 Dec 2026: "I want variations ... food/drink shops, trade goods, etc. But
weapons, armor, bower, rare vendors. Exotic ones etc." claude/shop_revamp_design.md).

Writes data/npcs/shop_types.json, {vendor_id: type}, an overlay on vendors.json the way vendor_greetings/ is (the town
tools rewrite vendors.json, so nothing is written into it). world/shops.py reads it, and works a type out the same way
for any vendor the file doesn't name.

How a type is chosen, first match wins:
  1. a hidden seller (world/secrets.py) stays "hidden", and a barter shelf stays "barter": both are hand-made
  2. a shelf with its own tabs or lines, or a name with Quartermaster, is a "quartermaster" (reputation, heroics)
  3. the trade in the name: Weaponsmith, Armourer, Bowyer, Tailor, Leatherworker, Jeweller, Alchemist, Innkeeper...
  4. what the shelf holds: mostly food and drink is a provisioner, mostly potions an apothecary, mostly materials
     and patterns a trade goods shop; anything else is general goods

  python3 tools/build_shop_types.py           # report
  python3 tools/build_shop_types.py --write   # and write the overlay
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

OUT = ROOT / "data" / "npcs" / "shop_types.json"

#: name words -> type, checked in this order (the more particular trades first)
BY_NAME = [
    (("weaponsmith", "weapon-smith", "bladesmith", "swordsmith", "axesmith", "weapon"), "weaponsmith"),
    (("armourer", "armorer", "armoursmith", "platesmith", "shieldwright", "mailsmith", "armor", "armour"), "armourer"),
    (("bowyer", "fletcher", "gunsmith", "bowmaker", "gun-trader"), "bowyer"),
    (("tailor", "clothier", "seamstress", "weaver", "outfitter", "draper"), "outfitter"),
    (("leatherworker", "tanner", "leather"), "leatherworker"),
    (("jeweller", "jeweler", "gem-trader", "gemcutter", "gem"), "jeweller"),
    (("alchemist", "apothecary", "herbalist", "reagent-keeper", "reagents"), "apothecary"),
    (("innkeeper", "tavern", "brewer", "barkeep", "bartender"), "innkeeper"),
    (("cook", "baker", "butcher", "fishmonger", "provisioner", "grocer", "food", "grainkeeper"), "provisioner"),
    (("smith", "forgemaster", "blacksmith"), "smithy"),
    (("enchanter",), "enchanter"),
    (("curio", "oddities", "exotic"), "exotic"),
]

FOOD = ("cook", "meal", "drink", "roasted", "spiced", "bread", "cookx", "sea", "fish", "fruit", "cheese", "water",
        "ale", "wine", "juice", "milk", "jerky", "stew", "pie", "soup")
POTION = ("healing", "mana", "elixir", "vial", "potion", "flask", "antidote", "alch", "bomb")


def words(name):
    return [w.strip(".,'\"()").lower() for w in name.replace("'s", "").split()]


def by_name(name):
    ws = words(name)
    joined = " ".join(ws)
    for keys, kind in BY_NAME:
        for k in keys:
            if k in ws or (("-" in k or " " in k) and k in joined):
                return kind
    return None


def by_shelf(sells):
    """mostly food, mostly potions, mostly trade, or general."""
    if not sells:
        return "general"
    n = Counter()
    for s in sells:
        head = s.split("_")[0].split(":")[0].lower()
        if s.startswith(("unique:", "heroicdrop", "token:", "collection:")):
            n["special"] += 1
        elif head in FOOD:
            n["food"] += 1
        elif head in POTION:
            n["potion"] += 1
        else:
            n["trade"] += 1
    kind, k = n.most_common(1)[0]
    share = k / len(sells)
    if kind == "food" and share >= 0.5:
        return "provisioner"
    if kind == "potion" and share >= 0.5:
        return "apothecary"
    if kind == "trade" and share >= 0.6:
        return "trade"
    return "general"


def classify(v):
    if v.get("hidden"):
        return "hidden"
    if v.get("barter"):
        return "barter"
    if v.get("tabs") or v.get("tab_by_id") or v.get("lines") or "quartermaster" in v["name"].lower():
        return "quartermaster"
    # the trade in the name, then in the id (crossroads_weaponsmith is "Kagra Ironbind"), then the shelf
    return (by_name(v["name"]) or by_name(v["vendor_id"].replace("_", " "))
            or by_shelf(v.get("sells") or []))


def main():
    V = json.loads((ROOT / "data/npcs/vendors.json").read_text(encoding="utf-8"))["vendors"]
    out = {v["vendor_id"]: classify(v) for v in V}
    c = Counter(out.values())
    print(f"  {len(out)} vendors: " + ", ".join(f"{n} {k}" for k, n in c.most_common()))
    if "--list" in sys.argv:
        for v in V:
            print(f"  {out[v['vendor_id']]:13s} {v['vendor_id']:38s} {v['name']}")
    if "--write" in sys.argv:
        OUT.write_text(json.dumps({"_about": "tools/build_shop_types.py; claude/shop_revamp_design.md",
                                   "types": out}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"  written {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
