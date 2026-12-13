#!/usr/bin/env python3
"""Windwool and Imperial Silk come into the pre-60 ladder, with their bolts and two bags.

    PYTHONPATH=. python3 tools/build_windwool_silk.py \\
        && PYTHONPATH=. python3 tools/build_cloth_set_pieces.py && PYTHONPATH=. python3 tools/build_crafted_sets.py \
        && PYTHONPATH=. python3 tools/curve_pass.py

Kyle, 12 Dec 2026, on the fourteen tailoring patterns (skill 280 to 300) that used these two cloths while the cloths
themselves were parked above the cap: "feel free to use them now and expand out uses with them to more patterns".

  * the cloths take their bolts' skill, 280 and 290, so entities/material_tiers' pre-60 bands hand them out from
    level-55-ish humanoids, between Felcloth and Voidweave (tools/reanchor_gathering_ladders.py keeps them there);
  * each gets its bolt recipe, three cloth to a bolt like every other bolt in the ladder;
  * two bags, the biggest a tailor makes: a Windwool pack of 20 and an Imperial Silk bag of 22;
  * six more pieces (tools/build_cloth_set_pieces.py's ADD), so each cloth dresses nine slots.

Additive and safe to run twice.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MATS = ROOT / "data/gathering/materials.json"
RECIPES = ROOT / "data/crafting/recipes.json"
BAGS = ROOT / "data/items/bags.json"

#: cloth -> (skill range, sell price)
CLOTH = {"cloth_windwool": ([280, 300, 315, 330], 412), "cloth_imperial_silk": ([290, 315, 335, 365], 430)}

BOLTS = {
    "p300_bolt_windwool": dict(name="Bolt of Windwool", skill_required=280, skill_range=[285, 295, 305, 315],
                               source="trainer", inputs={"cloth_windwool": 3},
                               output={"kind": "material", "material_id": "bolt_windwool"}),
    "p300_bolt_imperial_silk": dict(name="Bolt of Imperial Silk", skill_required=290, skill_range=[295, 305, 315, 325],
                                    source="trainer", inputs={"cloth_imperial_silk": 3},
                                    output={"kind": "material", "material_id": "bolt_imperial_silk"}),
}

BAG_ITEMS = [
    dict(item_id="windwool_wayfarers_pack", name="Windwool Wayfarer's Pack", icon_id="bag_inv_misc_bag_09_blue",
         bag_capacity=20, rarity="rare", required_level=55, sell_price=60000, vendor_price=240000,
         flavor_text="It weighs almost nothing, whatever you put in it."),
    dict(item_id="imperial_silk_courtiers_bag", name="Imperial Silk Courtier's Bag", icon_id="bag_inv_misc_bag_10_red",
         bag_capacity=22, rarity="epic", required_level=58, sell_price=120000, vendor_price=480000,
         flavor_text="Made for a court that kept everything, and lost it anyway."),
]
BAG_RECIPES = {
    "tail_windwool_pack": dict(name="Windwool Wayfarer's Pack", inputs={"bolt_windwool": 10, "thread_silken": 2},
                               skill_required=290, skill_range=[295, 305, 315, 325], source="trainer",
                               output={"kind": "bag", "bag_id": "windwool_wayfarers_pack"}),
    "tail_imperial_silk_bag": dict(name="Imperial Silk Courtier's Bag",
                                   inputs={"bolt_imperial_silk": 12, "thread_silken": 3, "mob_leyline_essence": 2},
                                   skill_required=300, skill_range=[305, 315, 325, 335], source="drop",
                                   output={"kind": "bag", "bag_id": "imperial_silk_courtiers_bag"}),
}


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


def save(p, d):
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    mats = load(MATS)
    for mid, (rng, price) in CLOTH.items():
        mats["materials"][mid]["skill_range"] = rng
        mats["materials"][mid]["sell_price"] = price
    save(MATS, mats)
    doc = load(RECIPES)
    book = doc["professions"]["tailoring"]["recipes"]
    book.update(BOLTS)
    book.update(BAG_RECIPES)
    save(RECIPES, doc)
    bags = load(BAGS)
    have = {b.get("item_id") for b in bags["bags"]}
    bags["bags"] += [b for b in BAG_ITEMS if b["item_id"] not in have]
    save(BAGS, bags)
    print(f"  2 cloths into the ladder, {len(BOLTS)} bolts, {len(BAG_RECIPES)} bags")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
