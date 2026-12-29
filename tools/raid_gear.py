#!/usr/bin/env python3
"""A raid party in the game's own gear, for every raid sim (23 Dec 2026).

    PYTHONPATH=. python3 tools/raid_gear.py [--cap 69,72,75]        print what each member of the party wears and has

The raids were tuned with gear rolled by the loot generator at item level 66 and 75. Rolled gear is a lottery: the same
Holy Priest came out with 1,700 health on one roll and 5,200 on the next, so a fight's numbers were mostly about the
roll. Kyle, 23 Dec 2026: "this is scaled for peak T1 raiding. The players should have ilvl 69-75 gear".

So this dresses a character from what's really in the game: every hand-made piece on the raid ladder up to `cap`
(heroic and sea loot at 69, the Frontier quartermasters, crafted and rep pieces at 72 and 73, raid drops at 75), the
best one it can wear in each slot for its role. Two caps matter:
    69   the day a group walks in: heroic epics and nothing from a raid
    75   everything the four tier 1 raids drop
    78, 81, 84   the same from Uncharted, Untamed and Unbound
    85   the day a group walks into a tier 2 raid: Unbound's 84s, and what Thunvald's heroics give
    86 and up    what tier 2 drops, 3 higher for each difficulty
"""
import functools
import glob
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

FLOOR = 66
#: never in a raid party's bags: secret places' own things, and Cairne's 78s
SKIP = ("secret_uniques", "unnamed_rewards", "hidden", "quest")
SLOTS = ("main_hand", "off_hand", "ranged", "head", "neck", "shoulder", "back", "chest", "wrist", "hands", "waist",
         "legs", "feet", "ring_1", "ring_2", "trinket_1", "trinket_2")


@functools.lru_cache(maxsize=1)
def pool():
    """Every hand-made piece of gear from item level 66 up, once each by name."""
    out = {}

    def walk(o):
        if isinstance(o, dict):
            if o.get("slot") and (o.get("item_level") or 0) >= FLOOR and o.get("name") and "primary_stats" in o:
                out.setdefault(o["name"], o)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    for f in sorted(glob.glob(str(ROOT / "data/loot/*.json")) + glob.glob(str(ROOT / "data/items/*.json"))
                    + glob.glob(str(ROOT / "data/*/recipes.json"))):
        if any(s in os.path.basename(f) for s in SKIP):
            continue
        walk(json.load(open(f, encoding="utf-8")))
    return tuple(out.values())


#: what a point of each stat is worth to each role on a hand-made piece, where crit, hit, dodge and the rest are ratings
#: (10 a percent). Everyone wants some health: nobody walks into a raid with none
WORTH = {
    "tank": {"stamina": 2.0, "strength": 0.8, "agility": 1.0, "defense_rating": 1.6, "dodge_rating": 2.0,
             "parry_rating": 2.0, "block_rating": 1.2, "block_value": 0.5, "bonus_armor": 0.1, "armor": 0.08,
             "hit_rating": 0.5, "attack_power": 0.2, "threat": 1.0},
    "healer": {"healing_power": 1.0, "spell_power": 0.5, "intellect": 1.2, "spirit": 1.0, "mp5": 2.5, "stamina": 0.9,
               "crit_chance_spell": 1.0, "haste_rating": 1.0},
    "caster": {"spell_power": 1.0, "intellect": 0.9, "crit_chance_spell": 1.6, "hit_rating": 1.2, "haste_rating": 1.3,
               "stamina": 0.9, "spirit": 0.2, "spell_penetration": 0.4},
    "physical": {"attack_power": 0.5, "strength": 1.0, "agility": 1.4, "crit_chance_physical": 1.6, "hit_rating": 1.2,
                 "haste_rating": 1.3, "stamina": 0.9, "armor_penetration": 0.4},
}


def worth(row, w):
    s = 0.0
    for part in ("primary_stats", "secondary_stats"):
        for k, v in (row.get(part) or {}).items():
            if isinstance(v, (int, float)):
                s += v * w.get(k, 0)
    s += (row.get("armor_value") or 0) * w.get("armor", 0)
    if row.get("weapon_damage_max"):
        dps = (row.get("weapon_damage_min", 0) + row["weapon_damage_max"]) / 2 / max(0.5, row.get("attack_speed") or 2.0)
        s += dps * w.get("weapon_dps", 0)
    return s


def dress(char, role, cap):
    """Put the best real piece up to item level `cap` in every slot. -> {slot: name}"""
    import sim_viability as V
    from entities.boss_loot import _item_from_def
    from entities.spec_gear import profile
    base_w = V.consumable_weights(char, role)
    kind = next(k for k, v in V.WEIGHTS.items() if v is base_w)
    w = dict(WORTH[kind], weapon_dps=2.0 if kind in ("tank", "physical") else 0.0)
    weapons = (profile(getattr(char, "_matrix_spec", None)) or {}).get("weapons") or {}
    rows = [r for r in pool() if r["item_level"] <= min(cap, 75)]
    if cap > 75:                                         # out of a harder raid (world/raid_tiers.py): 78, 81 and 84 are everything at 75, raised
        from world.raid_tiers import STEP, TIERS, tier_def
        rows = [tier_def(r, TIERS[min(3, (cap - 75) // STEP)]) if r["item_level"] >= 75 else r for r in rows]
        if cap >= 85:                                    # tier 2: everything on Thunvald as well, and past 86 that's raised by its own difficulties
            up = TIERS[min(3, max(0, (cap - 86) // STEP))]
            rows += [tier_def(r, up) if r["item_level"] >= 86 else r for r in pool() if 75 < r["item_level"] <= min(cap, 89)]
    worn, used = {}, set()
    for slot in SLOTS:
        base = slot.rsplit("_", 1)[0] if slot[-1].isdigit() else slot
        want = weapons.get(slot)
        if slot in ("main_hand", "off_hand", "ranged") and weapons and not want:
            continue
        cand = [r for r in rows if r["slot"] in (slot, base) and r["name"] not in used
                and (want is None or r.get("weapon_type") == want or r.get("armor_type") == want)]
        if want and not cand:
            cand = [r for r in rows if r["slot"] in (slot, base) and r["name"] not in used]
        for r in sorted(cand, key=lambda r: -worth(r, w))[:12]:
            it = _item_from_def(r)
            it.required_level = min(it.required_level, char.level)
            char.inventory.append(it)
            if char.equip_item(it):
                worn[slot] = r["name"]
                used.add(r["name"])
                break
            if it in char.inventory:
                char.inventory.remove(it)
    char._recalculate_derived_stats()
    char.current_health = char.health
    if getattr(char, "mana", 0):
        char.current_mana = char.mana
    return worn


def make(spec, role, cap, gen):
    """A level 60 of this spec in real gear up to `cap`; anything with no real piece for it keeps a rolled one."""
    import sim_endgame  # noqa: F401  (registers the h66 tier)
    import sim_viability as V
    c = V.make(spec, role, 60, "h66", gen)
    dress(c, role, cap)
    return c


def main():
    import argparse
    import contextlib
    import io
    import random
    ap = argparse.ArgumentParser()
    ap.add_argument("--cap", default="69,72,75")
    a = ap.parse_args()
    import sim_endgame as SE
    from entities.loot_generator import LootGenerator
    gen = LootGenerator()
    print(len(pool()), "pieces")
    for cap in (int(x) for x in a.cap.split(",")):
        for role, spec in SE.PARTY:
            random.seed(1)
            with contextlib.redirect_stdout(io.StringIO()):
                c = SE.V.make(spec, role, 60, "h66", gen)
                worn = dress(c, role, cap)
            print(f"{cap} {spec:24s} health {c.health:6d} mana {getattr(c, 'mana', 0):6d}  worn {len(worn)}  "
                  + ", ".join(list(worn.values())[:5]))


if __name__ == "__main__":
    main()
