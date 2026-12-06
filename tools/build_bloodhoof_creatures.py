#!/usr/bin/env python3
"""The Bloodhoof Approach's creatures (Mulgore Act 4, docs/mulgore_act4_plan.md), and Joel's House Jerky.

    PYTHONPATH=. python3 tools/build_bloodhoof_creatures.py

REUSE (Kyle, 5 Dec 2026: "Lets reuse"). Every creature on this map is one Narache or the Quillboar Ground already has,
with its own kit and its own fit (tools/build_narache_creatures.py, tools/build_mulgore_creatures.py). The one new
creature is the Hearth-Taker, the demon in Bloodhoof's chieftain's seat (Kyle's BH2), the act's boss, fought as a
scripted quest fight (tools/mulgore_act4_quests.py mq4_the_hearth_taker) and fitted with it (tools/sim_quest_fight.py).

Writes data/creatures/creatures.json, ability_kits.json and encounters.json (its own entries only), and House Jerky
into data/consumables/consumable_types.json.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from build_mulgore_creatures import A, enrage, summon  # noqa: E402

ZONE = "The Bloodhoof Approach"

CREATURES = {
    # ---- Act 5 (docs/mulgore_act5_plan.md). Kyle, 6 Dec 2026: "Lol Kyle can be a rare boss", "No ahab". Ahab
    # Wheathoof's dog, from classic Mulgore, who waited on Stonebull Lake's shore for three years. He wears the
    # Palemane Howler's sprite (reuse).
    "Kyle the Frenzied": ("beast_fast", [61, 61], "bh_rare_kyle_the_frenzied", [
        A("Fetch", "damage", 300),
        A("Who's a Good Boy", "buff", 0, 5, duration=3, self_only=True, stat_mods={"attack_power": 16}),
        A("Shake It Off", "damage", 210, 3, is_aoe=True),
        A("Won't Let Go", "dot", 70, 3, duration=3, authored_mechanic="bleed"),
        enrage("Waited Too Long", 24),
    ], {"is_boss": True, "boss_multiplier": 2.2}),
    # the use path's breaches (docs/mulgore_act3_plan.md, Use It): what follows the power through Velanthe's door
    # once you've held it (mq5_hold_the_door). It wears the Unfinished Hulk's sprite (reuse).
    "The Breach-Born": ("elemental_bruiser", [61, 61], "bh_rare_breach_born", [
        A("Through the Door", "damage", 300),
        A("Spill", "damage", 220, 3, school="shadow", is_aoe=True),
        summon("Shed", "Pitborn Spawnling", "vermin_swarm", "na_pitborn_spawnling", 2, cd=5),
        enrage("Hungry for the Light", 24),
    ], {"is_boss": True, "boss_multiplier": 2.2, "needs_quest": "mq5_hold_the_door"}),
    "The Hearth-Taker": ("demon_caster", [62, 62], "bh_boss_hearth_taker", [
        A("Hooked Poker", "damage", 330),
        A("The Hearth Flares", "damage", 240, 3, school="fire", is_aoe=True),
        A("Drag to the Fire", "damage", 260, 4, rider={"effect": "debuff", "duration": 1,
                                                        "stat_mods": {"attack_power": 20}, "is_stun": True},
          authored_mechanic="stun"),
        summon("Call the Penitents", "Penitent Brave", "undead_warrior", "na_penitent_brave", 1, cd=6, max_alive=2),
        enrage("The Chief's Fury", 28),
    ], {"is_boss": True, "boss_multiplier": 3.0}),
}

#: fitted with its quest fight (tools/sim_quest_fight.py mq4_the_hearth_taker, 16 fights a point, 5 Dec 2026): at
#: damage 5.6 an item level 66 party won 94% and fresh 60s 25%, at 6.0 they won 75% and 12%; 5.8 sits between, about
#: the Midwife's 81% and 19%. Its penitents are Penitent Braves: Leashed ones (fitted at 63, for pairs) wiped the room.
TUNE = {"The Hearth-Taker": {"health": 0.9, "damage": 5.8},
        # Act 5's rares: the Quillboar Ground's and Narache's rare fit (h66 alone about 82%) until tune_mulgore runs
        "Kyle the Frenzied": {"health": 1.0, "damage": 19.0}, "The Breach-Born": {"health": 1.0, "damage": 10.9}}

#: subzone -> creature weights. Every name here but the Hearth-Taker is reused.
ENCOUNTERS = {
    "open_zone": {"Seam Hound": 2, "Stitched Brute": 2, "Penitent Brave": 2, "Thornback Prairie Wolf": 2,
                  "Splithorn Kodo": 1, "Hollowed Plainstrider": 1},
    "The Approach": {"Seam Hound": 3, "Stitched Brute": 2, "Penitent Brave": 2, "Patchwork Kodo": 2, "Hookwright": 2,
                     "Pitborn Wretch": 1, "The Breach-Born": 0},
    "Stonebull Lake": {"Hollowed Plainstrider": 3, "Thornback Prairie Wolf": 2, "Seam Hound": 2,
                       "Kyle the Frenzied": 0},
    "Bloodhoof": {"Hookwright": 3, "Chainwarden": 2, "Iron Confessor": 2, "Penitent Brave": 2, "Kennel-Keeper": 2,
                  "Leashed Penitent": 2, "Choir Cantor": 2},
    "The Market": {"Hookwright Pilgrim": 3, "Hookwright": 2, "Leashed Penitent": 2},
    "The Chieftain's Hall": {"Choirmaster": 2, "Chainwarden": 2, "Iron Confessor": 2},
    "The Gorge": {"Riftlit Scavenger": 4, "Hollowed Plainstrider": 2},
}
#: the bridgehead is the army's: nothing rolls there (creature_manager.is_safe_subzone)
SAFE = ("The Bridgehead",)
TOWN = ("Bloodhoof", "The Market", "The Chieftain's Hall")

#: Joel's stall (tools/mulgore_act4_quests.py mq4_joels_stall): the stall's own recipe, very good and cheap. Nobody
#: says what's in it.
HOUSE_JERKY = {
    "consumable_id": "meal_house_jerky", "name": "House Jerky", "consumable_type": "meal",
    "description": "The stall's own recipe, dark and well peppered, and better than anything else in camp. Joel won't "
                   "say what's in it. Restores health over 38 seconds while you rest. Taking damage stops it.",
    "effect_value": 1300, "effect_duration": 38, "level_multiplier": 0.0, "required_level": 55,
    "cooldown_seconds": 2, "stack_limit": 20, "vendor_price": 300, "sell_price": 75, "buff_category": None,
}


def build():
    cpath = ROOT / "data/creatures/creatures.json"
    kpath = ROOT / "data/creatures/ability_kits.json"
    epath = ROOT / "data/creatures/encounters.json"
    C = json.loads(cpath.read_text(encoding="utf-8"))
    K = json.loads(kpath.read_text(encoding="utf-8"))
    E = json.loads(epath.read_text(encoding="utf-8"))
    for name, (template, levels, kit_id, kit, extra) in CREATURES.items():
        d = {"template": template, "level_range": levels, "is_boss": bool(extra.get("is_boss")),
             "ability_kit": kit_id, "zone_tag": "mulgore"}
        for key in ("boss_multiplier", "needs_quest"):
            if extra.get(key):
                d[key] = extra[key]
        if name in TUNE:
            d["tune"] = TUNE[name]
        C["creatures"][name] = d
        K["kits"][kit_id] = kit
    for wts in ENCOUNTERS.values():
        for n in wts:
            assert n in C["creatures"], f"{n} isn't a creature"
    t = {"name": ZONE, "open_zone": {"name": ZONE, "creatures": ENCOUNTERS["open_zone"]}, "subzones": {}}
    for sub, weights in ENCOUNTERS.items():
        if sub != "open_zone":
            t["subzones"][sub] = {"name": sub, "creatures": weights}
    for sub in SAFE:
        t["subzones"][sub] = {"name": sub, "creatures": {}, "safe": True}
    # Bloodhoof's streets are safe once the last demons are cleared out of them (Act 5, mq5_a_town_again)
    for sub in TOWN:
        t["subzones"][sub]["safe_after_quest"] = "mq5_a_town_again"
    E["zones"][ZONE] = t
    for p, d in ((cpath, C), (kpath, K), (epath, E)):
        p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tp = ROOT / "data/consumables/consumable_types.json"
    td = json.loads(tp.read_text(encoding="utf-8"))
    td["meals"] = [m for m in td["meals"] if m.get("consumable_id") != HOUSE_JERKY["consumable_id"]] + [HOUSE_JERKY]
    tp.write_text(json.dumps(td, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(CREATURES)} new creature, {len(ENCOUNTERS) - 1} subzones -> {ZONE}; House Jerky")


if __name__ == "__main__":
    sys.exit(build())
