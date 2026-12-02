#!/usr/bin/env python3
"""Level 60 health and mana potions: a vendor pair and an alchemy pair. Idempotent.

    PYTHONPATH=. python3 tools/add_level60_potions.py

Kyle, 1 Dec 2026: "we should get lvl 60 mana/hp pots." The ladder stopped at the Supreme potions (level 55), so every
level 60 zone, Mulgore's war camp included, sold level 55 potions to level 60 players, and alchemy's best were the
level 42 and 44 Major potions.

  Sovereign Healing / Mana Potion      level 60, the usual potion of its level, sold in every zone that reaches 60
                                       from 55 or higher (alongside the Supreme pair below 58, instead of it above)
  Lotus-Heart Healing / Mana Potion    level 60, alchemy at 295 from the trainer, the better potion of its level (as
                                       Sansam and Dreamfoil are at theirs), from pre-60 herbs only (the pure-60 rule:
                                       no raid-tier materials outside pure-60 zones, and this recipe isn't one)
What each restores is entities/consumable.potion_amount's, set by the potion's own level, and the tooltip says it.
Icons are recoloured from the Supreme and Major bottles (each item keeps one icon of its own) until bespoke art lands.
"""
import colorsys
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

CONS = ROOT / "data/consumables/consumable_types.json"
RECIPES = ROOT / "data/crafting/recipes.json"
VENDORS = ROOT / "data/npcs/vendors.json"
ICONS = ROOT / "assets/icons/consumables"

POTIONS = {
    "health_potions": [
        dict(consumable_id="healing_potion_sovereign", name="Sovereign Healing Potion", consumable_type="health_potion",
             description="Restores health.", effect_value=1190, effect_duration=0, level_multiplier=2.0,
             required_level=60, cooldown_seconds=5, stack_limit=20, vendor_price=980, sell_price=245,
             buff_category=None),
        dict(consumable_id="healing_potion_lotus_heart", name="Lotus-Heart Healing Potion",
             consumable_type="health_potion", description="Brewed around a sliver of golden sansam root.",
             effect_value=1600, effect_duration=0, level_multiplier=2.4, required_level=60, cooldown_seconds=5,
             stack_limit=20, vendor_price=0, sell_price=700, buff_category=None),
    ],
    "mana_potions": [
        dict(consumable_id="mana_potion_sovereign", name="Sovereign Mana Potion", consumable_type="mana_potion",
             description="Restores mana.", effect_value=1190, effect_duration=0, level_multiplier=2.0,
             required_level=60, cooldown_seconds=5, stack_limit=20, vendor_price=980, sell_price=245,
             buff_category=None),
        dict(consumable_id="mana_potion_lotus_heart", name="Lotus-Heart Mana Potion", consumable_type="mana_potion",
             description="Dreamfoil steeped cold until the water turns the colour of deep sea.",
             effect_value=1600, effect_duration=0, level_multiplier=2.2, required_level=60, cooldown_seconds=5,
             stack_limit=20, vendor_price=0, sell_price=700, buff_category=None),
    ],
}

RECIPE_ROWS = {
    "alch_lotus_heart_healing": {
        "name": "Lotus-Heart Healing Potion", "skill_required": 295, "source": "trainer",
        "inputs": {"herb_golden_sansam": 2, "herb_icecap": 1, "herb_sungrass": 1, "vial_crystal": 1},
        "output": {"kind": "consumable", "consumable_id": "healing_potion_lotus_heart"},
        "skill_range": [300, 310, 320, 330]},
    "alch_lotus_heart_mana": {
        "name": "Lotus-Heart Mana Potion", "skill_required": 295, "source": "trainer",
        "inputs": {"herb_dreamfoil": 2, "herb_icecap": 1, "herb_blindweed": 1, "vial_crystal": 1},
        "output": {"kind": "consumable", "consumable_id": "mana_potion_lotus_heart"},
        "skill_range": [300, 310, 320, 330]},
}

#: new icon <- (source icon, hue shift in turns, hue band it applies to, saturation x, value x)
ICON_FROM = {
    "healing_potion_sovereign": ("healing_potion_supreme", -0.06, ((0.9, 1.0), (0.0, 0.08)), 1.1, 0.92),
    "mana_potion_sovereign": ("mana_potion_supreme", 0.11, ((0.5, 0.75),), 1.05, 1.0),
    "healing_potion_lotus_heart": ("mana_potion_dreamfoil", 0.42, ((0.5, 0.75),), 1.1, 0.95),
    "mana_potion_lotus_heart": ("mana_potion_dreamfoil", -0.1, ((0.5, 0.75),), 1.1, 1.0),
}


def recolour(src, dst, shift, bands, sat, val):
    from PIL import Image
    im = Image.open(src).convert("RGBA")
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            if s < 0.25 or not any(lo <= h <= hi for lo, hi in bands):
                continue
            h = (h + shift) % 1.0
            r2, g2, b2 = colorsys.hsv_to_rgb(h, min(1.0, s * sat), min(1.0, v * val))
            px[x, y] = (int(r2 * 255), int(g2 * 255), int(b2 * 255), a)
    im.save(dst)


def main():
    cons = json.loads(CONS.read_text(encoding="utf-8"))
    for group, rows in POTIONS.items():
        have = {r.get("consumable_id") for r in cons[group]}
        for r in rows:
            if r["consumable_id"] in have:
                for i, old in enumerate(cons[group]):
                    if old.get("consumable_id") == r["consumable_id"]:
                        cons[group][i] = r
            else:
                cons[group].append(r)
    CONS.write_text(json.dumps(cons, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    rec = json.loads(RECIPES.read_text(encoding="utf-8"))
    rec["professions"]["alchemy"]["recipes"].update(RECIPE_ROWS)
    RECIPES.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    for new, (src, shift, bands, sat, val) in ICON_FROM.items():
        dst = ICONS / f"{new}.png"
        if not dst.exists():
            recolour(ICONS / f"{src}.png", dst, shift, bands, sat, val)

    # the shelves: wherever a zone's band starts at 58 or higher, the Supreme pair gives way to the Sovereign pair
    from world.zone_keys import zone_key
    z = json.loads((ROOT / "data/zones/zone_levels.json").read_text(encoding="utf-8"))["zones"]
    band = {zone_key(n): tuple(b) for n, b in z.items()}
    doc = json.loads(VENDORS.read_text(encoding="utf-8"))
    moved = 0
    swap = {"healing_potion_supreme": "healing_potion_sovereign", "mana_potion_supreme": "mana_potion_sovereign"}
    for v in doc["vendors"]:
        lo, hi = band.get(zone_key(v.get("zone", "")), (0, 0))
        sells = v.get("sells") or []
        if hi < 60 or lo < 55 or not any(s in swap for s in sells):
            continue
        new = []
        for s in sells:
            # a band reaching 60 from 55-57 keeps the Supreme pair for the players still levelling, and adds these
            for s2 in ([swap[s]] if lo >= 58 else [s, swap[s]]) if s in swap else [s]:
                if s2 not in new:
                    new.append(s2)
        if new != sells:
            v["sells"] = new
            moved += 1
    VENDORS.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"4 level 60 potions, 2 alchemy recipes, {moved} vendors moved to the Sovereign pair")
    return 0


if __name__ == "__main__":
    sys.exit(main())
