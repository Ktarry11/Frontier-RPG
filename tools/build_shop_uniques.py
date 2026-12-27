"""Vendor uniques: the piece a gear shop sometimes has (claude/shop_revamp_design.md).

Kyle, 19 Dec 2026: "I know in wow it was fun to 'know' a vendor would sometimes sell a specific piece of gear that
would be unique to it, but having a limited supply." His answer: 1 or 2 per gear shop, in stock about one day in four,
blue, a bit better than a green of its level, its own name, one at a time.

Writes data/items/shop_uniques.json, {vendor_id: [unique, ...]}. A unique is the recipe for the piece, not the piece:
class, slot, weapon type, item level and a seed, so world/shops.py rolls the same stats every time it's made, and they
sit on the item-level curve like any blue of that level (tools/audit gear rules: no drip stats, nothing off curve). The
name is the shopkeeper's: "Trag's Bog-Tempered Battleaxe". The flavour line says where it comes from.

  python3 tools/build_shop_uniques.py           # report
  python3 tools/build_shop_uniques.py --write
"""
import json
import random
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
OUT = ROOT / "data" / "items" / "shop_uniques.json"

TITLES = {"smith", "weaponsmith", "armourer", "armorer", "armoursmith", "bowyer", "seamstress", "dealer", "gemcutter",
          "gem-trader", "trader", "forgemaster", "forgewright", "ironmonger", "crystalsmith", "forgeboss", "sentinel", "boilermaker", "tinsmith", "tinker",
          # the market rows' shopkeepers (tools/build_market_rows.py)
          "jeweller", "tanner", "hidemaster", "bladeseller", "furrier", "gunsmith", "tailor"}

#: the word in front of the piece's own noun, by shop
ADJ = {
    "weaponsmith": ["Bog-Tempered", "Notch-Edged", "Oil-Black", "Ember-Folded", "Rivet-Hilted", "Twice-Quenched",
                    "Hook-Bladed", "Grip-Wrapped", "Dusk-Forged", "Saw-Backed", "Brine-Blued", "Wedge-Tipped"],
    "armourer": ["Lapped", "Rivet-Studded", "Double-Riveted", "Hammer-Proofed", "Ridge-Backed", "Slag-Blacked",
                 "Ringwoven", "Clinch-Nailed", "Edge-Rolled", "Furnace-Bright"],
    "bowyer": ["Yew-Hearted", "Horn-Backed", "Silk-Strung", "Long-Drawn", "Wax-Strung", "Steady-Limbed",
               "Sight-Notched", "Quiet-Loosed"],
    "outfitter": ["Lamplit", "Fine-Stitched", "Moon-Hemmed", "Double-Lined", "Velvet-Cuffed", "Thread-Bright",
                  "Night-Dyed", "Pinked"],
    "leatherworker": ["Oil-Dressed", "Saddle-Stitched", "Smoke-Cured", "Supple", "Thong-Laced", "Boiled"],
    "jeweller": ["Cut-True", "Star-Set", "Clasp-Bright", "Facet-Cut", "Lantern-Clear", "Filigree"],
    "smithy": ["Anvil-True", "Coal-Kissed", "Bellows-Hot", "Spark-Struck", "Heavy-Hammered", "Plain-Honest",
               "Riveted", "Hearth-Forged", "Ash-Quenched", "Long-Worked", "Iron-Cored", "Scale-Proofed"],
}


def owner(name):
    """The shopkeeper's own name, or the first word of a sign that names only the trade ("Sentinel Weaponsmith" makes
    the Sentinel's)."""
    ws = [w for w in name.replace(",", "").split() if w.lower() not in TITLES]
    return ws[0] if ws else name.split()[0]


def main():
    from world import shops as S
    from entities.loot_generator import LootGenerator
    lg = LootGenerator()
    V = json.loads((ROOT / "data/npcs/vendors.json").read_text(encoding="utf-8"))["vendors"]
    T = json.loads((ROOT / "data/npcs/shop_types.json").read_text(encoding="utf-8"))["types"]
    out, names = {}, set()
    for v in V:
        t = v.get("shop_type") or T.get(v["vendor_id"]) or ("smithy" if v.get("sells_gear") and v["vendor_id"].endswith("_smith") else None)
        if t not in S.GEAR or t in ("black_market", "pedlar"):
            continue                    # the black market's and a pedlar's shelves are uniques enough
        rng = random.Random(zlib.crc32(("unique|" + v["vendor_id"]).encode("utf-8")))
        n = 1 + (rng.random() < 0.5)
        who = owner(v["name"])
        level = int(v.get("gear_level") or 10) + 2
        rules = S.GEAR[t]
        adjs = list(ADJ.get(t, ADJ["smithy"]))
        rng.shuffle(adjs)
        mine = []
        for k in range(n):
            classes, slots, wtypes = rules[rng.randrange(len(rules))]
            taken = {m["slot"] for m in mine}
            slot = rng.choice([x for x in slots if x not in taken or x == "main_hand" and wtypes] or slots)
            wt = rng.choice(wtypes) if wtypes else None
            cls = rng.choice(S.WIELDERS.get(wt) or classes or ["Warrior"])
            seed = rng.randrange(1 << 30)
            spec = {"cls": cls, "slot": slot, "weapon_type": wt, "level": level, "seed": seed}
            item = S.make_unique_piece(lg, spec)
            if item is None:
                continue
            noun = S.base_noun(item.name)
            for adj in adjs:
                name = (f"{who}'s {adj} {noun}" if who else f"{adj} {noun}")
                if name not in names:
                    break
            adjs.remove(adj)
            names.add(name)
            spec.update(id=f"{v['vendor_id']}_{k}", name=name,
                        flavor=f"Only {v['name']} sells these, and not every day.")
            mine.append(spec)
            print(f"  {v['vendor_id']:26s} {name:44s} {item.slot:9s} ilvl {item.item_level}")
        out[v["vendor_id"]] = mine
    print(f"  {sum(len(x) for x in out.values())} uniques across {len(out)} shops")
    if "--write" in sys.argv:
        OUT.write_text(json.dumps({"_about": "tools/build_shop_uniques.py; claude/shop_revamp_design.md",
                                   "uniques": out}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"  written {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
