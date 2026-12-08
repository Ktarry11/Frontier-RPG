#!/usr/bin/env python3
"""The rep quartermasters' weapons, varied (Kyle, 7 Dec 2026): "We should likely ensure that rep vendors don't all
default to the same str/stam/ap 2H weapons....". Idempotent.

    PYTHONPATH=. python3 tools/pass_rep_weapon_variety.py [--check]

What it found: 64 weapons on 21 quartermasters' shelves, and nine of them were strength two-handers, five with the very
same Strength and Stamina roll. Five rogue-crit swords, five healer staves, five hunter-crit bows and five tank shields
were the same weapon under different names. The builders that wrote them (build_faction_rewards and the zone shelves)
are drifted or broken (tools/BUILDERS.md), so this pass re-authors the clones in data/items/faction_rewards.json
through build_faction_rewards.author_unique, keeping each one's item level, rarity, price, flavour and faction, and
giving each a weapon and a stat mix that fits its faction. tools/qa_faction_rewards.py now holds the line: no weapon
type and stat mix sold by more than two quartermasters, and at most six strength two-handers in the world.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_faction_rewards as BFR  # noqa: E402

OUT = ROOT / "data/items/faction_rewards.json"

#: id -> (weapon type, identity, new name or None). Only the clones move; the rest keep what they were.
CHANGES = {
    # strength two-handers: nine, five of them the same roll, down to six with six different mixes
    "aet_spirewardens_maul": ("mace_2h", "strength_hit", "Spirewarden's Maul"),
    "pf_callahans_rivet_maul": ("mace_2h", "crusader", None),
    "tm_maul_of_the_elders": ("mace_2h", "feral", None),
    "hbt_bough_breaker_greataxe": ("axe_1h", "strength_crit", "Bough-Breaker Hatchet"),
    "ev_avalanche_cleaver": ("axe_1h", "strength_haste", None),
    "liq_liquidators_shovel": ("polearm", "strength", None),
    "horn_unbroken_greataxe": ("axe_2h", "strength_hit", None),
    # hunter-crit bows: five down to two
    "ad_light_hope_greatbow": ("bow", "hunter", None),
    "cc_nighthaven_longbow": ("bow", "hunter_precise", None),
    "fs_banshees_lament": ("crossbow", "hunter_precise", None),
    # rogue-crit daggers and swords: three and five down to one and one
    "fs_blade_of_the_wakened": ("dagger", "dark_haste", None),
    "liq_fence_runners_knife": ("dagger", "assassin", None),
    "cc_crimson_spellblade": ("sword_1h", "battlemage", None),
    "ad_argent_avengers_blade": ("sword_1h", "crusader", None),
    "fms_crescent_glaive": ("thrown", "rogue_crit", None),
    "wk_blade_of_the_wakeful": ("sword_1h", "strength_hit", None),
    # healer staves: five down to two, the rest to their factions' own magic
    "ds_kangaris_hexing_staff": ("staff", "hex", None),
    "fms_staff_of_the_watchful_moon": ("staff", "holy", None),
    "liq_staff_of_the_long_shift": ("staff", "spirit_healer", None),
    "sc_staff_of_the_last_spire": ("staff", "arcane_crit", None),
    # caster tomes
    "hbt_shadow_hunters_fetish": ("tome", "hex", None),
    "er_windcallers_bough": ("tome", "nature", None),
    # tank shields: five down to two, and three healers' and casters' shields
    "pf_shield_of_the_walkout": ("shield", "plate_healer", None),
    "sc_the_neutrality_clause": ("shield", "storm", None),
    "aet_aegis_of_the_rings": ("shield", "haste_caster", None),
    # the same roll under two names (plate_healer and tide_healer are one template; so were a few pairs)
    "er_glaive_of_the_fel_line": ("polearm", "physical", None),
    "tm_staff_of_the_hold": ("staff", "bear_weapon", None),
    "tb_spire_wardens_staff": ("staff", "tide_healer", None),     # "If you can hold them, I can heal you"
    "pf_staff_of_the_pale_flame": ("staff", "healer", None),
    "sc_tome_of_the_sunken_court": ("tome", "holy", None),
}
RANGED = {"bow", "gun", "crossbow", "thrown", "wand"}
OFF_HAND = {"shield", "tome", "totem", "idol", "libram", "orb"}


def slot_for(typ, old):
    if typ in RANGED:
        return "ranged"
    if typ in OFF_HAND:
        return "off_hand"
    return "main_hand" if old in ("ranged", "off_hand") else old


def main():
    import build_crafted_gear as C
    from crafted_icon_palette import Picker
    from tools.reward_icons import unclash
    from entities.item_budget import fit_to_curve
    from curve_pass import fix_armour
    C.PICKER = Picker()
    data = json.loads(OUT.read_text(encoding="utf-8"))
    items = data["items"]
    bad, n = [], 0
    for iid, (typ, ident, name) in CHANGES.items():
        old = items.get(iid)
        if old is None:
            bad.append(f"{iid}: not on any shelf")
            continue
        if old.get("weapon_type") == typ and old.get("identity") == ident and (name is None or old["name"] == name):
            continue
        new, b = BFR.author_unique(iid, name or old["name"], slot_for(typ, old["slot"]), "weapon", typ, ident,
                                   old["item_level"], old["rarity"], old.get("flavor_text", ""),
                                   old.get("price", 0) // BFR.G)
        bad += b
        for k in ("faction", "price", "sell_price"):
            if k in old:
                new[k] = old[k]
        unclash(new)
        fit_to_curve(new)
        fix_armour(new)
        items[iid] = new
        n += 1
    if bad:
        print(f"FAILED ({len(bad)}):")
        for x in bad:
            print("  -", x)
        return 1
    print(f"rep weapons: {n} re-authored of {len(CHANGES)}")
    if "--check" not in sys.argv:
        OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
