#!/usr/bin/env python3
"""What the Gordok give whoever beats their king without fighting his guards. Writes data/items/gordok_tribute.json.

    PYTHONPATH=. python3 tools/build_gordok_tribute.py

world/gordok_tribute.py says when. The court's six are heroic blues (item level 66); the crown's four are epics (69), for
all five guards left standing. Nothing else drops any of them. Pictures: sheet CB3, icons 27 to 36.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
OUT = ROOT / "data/items/gordok_tribute.json"
A, W = "armor", "weapon"

#: (id, name, slot, kind, type, its stats, stat template, stand-in picture, flavour)
COURT = [
    ("gt_handshake", "Gordok Handshake", "hands", A, "plate",
     {"attack_power": .35, "strength": .3, "hit_rating": .2, "stamina": .15}, "str_physical", "gear_epic_hands_plate_1",
     "It's how the Gordok say hello, and it's how they say most other things."),
    ("gt_good_boots", "Mol'dar's Good Boots", "feet", A, "mail",
     {"attack_power": .4, "agility": .25, "intellect": .2, "haste": .15}, "agi_int_hybrid", "gear_epic_feet_mail_1",
     "He only wears them for company, and he's never had any before. The bows took him all morning."),
    ("gt_clean_shirt", "Kreeg's Clean Shirt", "chest", A, "leather",
     {"healing_power": .45, "spirit": .2, "intellect": .15, "haste": .2}, "spi_healer", "gear_epic_chest_leather_1",
     "There's only one stain on it, and he's told everybody about it."),
    ("gt_dog_whistle", "Fengus's Dog Whistle", "neck", A, "accessory",
     {"attack_power": .4, "agility": .2, "crit_chance_physical": .4}, "agi_physical", "gear_epic_neck_1",
     "The mastiffs come when it's blown. So does Fengus."),
    ("gt_woolly_socks", "Slip'kik's Woolly Socks", "feet", A, "cloth",
     {"spell_power": .4, "intellect": .15, "stamina": .2, "crit_chance_spell": .25}, "int_caster", "gear_epic_feet_cloth_1",
     "He knitted them himself, after the third time he froze to the floor."),
    ("gt_second_best_belt", "Kromcrush's Second-Best Belt", "waist", A, "plate",
     {"stamina": .4, "strength": .15, "defense_rating": .25, "parry_rating": .2}, "str_physical", "gear_epic_waist_plate_1",
     "He's wearing the best one. You're welcome to try for it."),
]
CROWN = [
    ("gt_unbeaten_crown", "The Unbeaten Crown", "head", A, "leather",
     {"attack_power": .4, "agility": .25, "stamina": .1, "haste": .25}, "agi_physical", "gear_epic_head_leather_1",
     "It was a door-ring off the palace gate until somebody large needed a hat. Every king it's had was beaten by the next "
     "one, so they've started a new count for you."),
    ("gt_treaty", "Treaty of the Five Guards", "off_hand", W, "tome",
     {"healing_power": .5, "intellect": .2, "spirit": .1, "mp5": .2}, "spi_healer", "gear_epic_tome_2",
     "It says that they won't hit you, and you won't hit them. All five signed it with a thumb, and Slip'kik signed it twice."),
    ("gt_kingmaker", "Barrel-Stave Kingmaker", "main_hand", W, "mace_2h",
     {"attack_power": .4, "strength": .3, "crit_chance_physical": .3}, "str_physical", "gear_epic_mace_2h_1",
     "It's still half full. That's where the weight comes from, and it's why nobody's allowed to swing it near Kreeg."),
    ("gt_chair_leg", "The King's Own Chair Leg", "main_hand", W, "staff",
     {"spell_power": .5, "intellect": .2, "stamina": .1, "spell_hit_rating": .2}, "int_caster", "gear_epic_staff_1",
     "It's off the throne of Eldre'Thalas. The Gordok use a pile of doors now, because the throne kept falling over."),
]


def main():
    import build_crafted_gear as C
    from build_class_books import on_the_line, stand_in
    from build_faction_rewards import author_unique
    from build_item_effects import slug
    from crafted_icon_palette import Picker
    C.PICKER = Picker()
    _wid = C.weapon_identity
    C.weapon_identity = lambda wt, ident: ident
    items, bad = {}, []
    for rows, ilvl, rarity in ((COURT, 66, "rare"), (CROWN, 69, "epic")):
        for iid, name, slot, kind, typ, line, template, pic, flavour in rows:
            C.IDENTITIES[iid] = (line, template)
            d, b = author_unique(iid, name, slot, kind, typ, iid, ilvl, rarity, flavour, 0)
            bad += b
            d.pop("price", None)
            on_the_line(d)
            d["icon_id"] = ("gear_epic_cb_" if rarity == "epic" else "gear_cb_") + slug(name)
            stand_in(d["icon_id"], pic)
            d.update(bound=True, never_drops=True, tribute="court" if rows is COURT else "crown")
            items[iid] = d
    C.weapon_identity = _wid
    if bad:
        print("\n".join(bad))
        return 1
    OUT.write_text(json.dumps({"_about": "Built by tools/build_gordok_tribute.py: edit that, not this.", "items": items,
                               "court": [r[0] for r in COURT], "crown": [r[0] for r in CROWN]}, indent=1,
                              ensure_ascii=False) + "\n", encoding="utf-8")
    for i in items.values():
        print(i["name"], i["item_level"], {**i["primary_stats"], **i["secondary_stats"]})
    return 0


if __name__ == "__main__":
    sys.exit(main())
