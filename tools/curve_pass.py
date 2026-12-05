#!/usr/bin/env python3
"""Every item in the game on one curve: stats, armour, shield block and weapon damage. Idempotent.

    PYTHONPATH=. python3 tools/curve_pass.py --dry-run [--list 40]
    PYTHONPATH=. python3 tools/curve_pass.py

Kyle, 1 Dec 2026, after Cavern Silt-Knuckles (Wailing Caverns' first boss, item level 22, 21 agility and 5 hit, twice
what its level allows) turned out to be one of 28 weapons stamped from a flat "about 22 of one stat plus 5 hit"
template at every level from 19 to 36: "I'd like the full audit to be honest bro. Theres no sense of progress when
things are all over."

THE AUTHORITY is the one the game already has, unchanged:
  stats         entities/item_budget (budget_ratio: the 1.5 / 2-3 norm, the fitted stat costs, the slot lines, the
                bend past 60). The band tightens from tools/audit_item_curve's 0.65-1.45, which only caught the
                wildest items, to 0.90-1.10 of the item's own line. Anything outside goes to the line, keeping its
                stat mix (Kyle, 29 Oct: change the numbers, never the identity), the same move as fit_to_curve.
  armour        LootGenerator's formula (item level x 1.5 x armour type x slot weight x rarity), exact.
  shield        LootGenerator's SHIELD_ARMOR_K and SHIELD_BLOCK_K, exact.
  weapon damage LootGenerator's average hit ((item level x 1.1 + 6.4) x rarity x damage tier), outside +/-10%, with
                the generator's own +/-15% spread. Speed doesn't move.

WHAT IS CAREFUL HERE
  * Sockets are paid for out of stats (world/jewelcrafting.charge_sockets), so an item stored with sockets sits the
    socket price below 1.0 (never under 0.8), not on 1.0 itself. Hand-made items get theirs when they drop, from the
    stats stored here, so those are fitted to 1.0 like everything else.
  * A proc or on-use item pays for its effect out of its stats, so it's brought down to the line but only raised as
    far as 0.85 of it, and only when it's under 0.8.
  * Only priced stats scale. An unpriced stat (spell penetration, armour penetration, resistances) is left alone,
    because scaling it can't move the item toward its line, only inflate it.
  * Ratings stay whole and at least 5 (entities/item_budget.MIN_RATING). A stat that shrinks into a drip
    (tools/drip_stats.drips, Kyle's rule) is dropped and the rest re-fitted.
  * Low-level items can't always reach the band in whole points. An item only changes if the change brings it
    closer to its line.
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from entities.item_budget import RARITY_MULT, STAT_MOD, MIN_RATING, budget_ratio, budget_level  # noqa: E402
from entities.power_scale import RATING_KEYS  # noqa: E402
import audit_item_budgets as A  # noqa: E402  (the generator's armour and damage formulas, read from its data)

DIRS = ["data/loot", "data/items", "data/crafting", "data/leatherworking", "data/blacksmithing", "data/quests",
        "data/jewelcrafting", "data/gathering"]
LOW, HIGH = 0.90, 1.10
DMG_TOL = 0.10

_W = A._WEAPONS["weapon_types"]
SHIELD_ARMOR_K, SHIELD_BLOCK_K = A._SHIELD_ARMOR_K, 0.7
try:
    from entities.loot_generator import LootGenerator as _LG
    SHIELD_BLOCK_K = _LG.SHIELD_BLOCK_K
except Exception:  # pragma: no cover
    pass


def is_item(o):
    return isinstance(o, dict) and o.get("item_level") and o.get("rarity") in RARITY_MULT and (
        o.get("primary_stats") or o.get("secondary_stats") or o.get("armor_value") or o.get("weapon_damage_max"))


def gen_budget(item):
    """The generator's plain-sum stat budget, which sockets are priced against."""
    rm = A._RARITY[item["rarity"]]["stat_budget_multiplier"]
    lv = budget_level(item["item_level"], item["rarity"])
    wt = item.get("weapon_type")
    if wt and wt in _W:
        tier = "weapon_two_hand" if _W[wt]["hand"] == "two_hand" else "weapon_medium"
        return lv * 0.36 * rm * A._SLOTS["weight_tiers"][tier] * _W[wt]["budget_multiplier"]
    sd = A._SLOTS["slots"].get(item.get("slot"))
    if not sd:
        return None
    return lv * 0.36 * rm * A._SLOTS["weight_tiers"][sd["weight_tier"]]


def target_for(item):
    socks = [s for s in (item.get("sockets") or []) if isinstance(s, dict) and s.get("color") != "meta"]
    if not socks:
        return 1.0
    # the hand-made rule (world/jewelcrafting.charge_sockets): each socket takes back 0.6 of a gem's worth, and the item
    # always keeps at least 0.8 of its stats (Kyle, 14 Nov: "a small stat reduction")
    from world.jewelcrafting import gem_budget, AUTHORED_COST, AUTHORED_KEEP_FLOOR
    gb = gen_budget(item)
    if not gb:
        return 1.0
    # an epic keeps a little more, so its sockets never leave it reading as a blue (tools/qa_epic_superiority.py)
    floor = 0.85 if item.get("rarity") == "epic" else AUTHORED_KEEP_FLOOR
    return max(floor, 1.0 - len(socks) * gem_budget(item["item_level"]) * AUTHORED_COST / gb)


def has_effect(item):
    return bool(item.get("proc") or item.get("on_use") or item.get("use_effect"))


#: what a stat-less item gets when it has to be raised (tools/fit_rares_to_curve.LEAD, the generator's template leads)
LEAD = {"str_physical": "strength", "agi_physical": "agility", "int_caster": "intellect", "spi_healer": "intellect",
        "str_int_hybrid": "strength", "agi_int_hybrid": "agility", "tank": "stamina"}
TANKY = {"parry_rating", "dodge_rating", "defense_rating", "block_rating", "block_value", "armor"}
CASTER = {"spell_power", "healing_power", "crit_chance_spell", "spell_hit_rating", "mp5"}


def _lead_for(item):
    if item.get("stat_template") in LEAD:
        return LEAD[item["stat_template"]]
    sec = set((item.get("secondary_stats") or {}))
    if sec & TANKY:
        return "stamina"
    if sec & CASTER or any(k.endswith("_spell_power") for k in sec):
        return "intellect"
    return "agility" if item.get("weapon_type") in ("dagger", "fist_weapon", "bow", "gun", "crossbow", "thrown") \
        else "stamina"


def _raise_primaries(item, t):
    """Raise an under-line item through its primary stats, so a cheap rating (parry costs a fifth of a point) isn't
    blown up five-fold. A stat-less item first gets its lead stat. False if primaries alone can't get there."""
    prim = item.get("primary_stats")
    if not isinstance(prim, dict):
        prim = {}
        item["primary_stats"] = prim
    if not any(isinstance(v, (int, float)) and v > 0 for v in prim.values()):
        prim[_lead_for(item)] = 1
    for _ in range(400):
        r = budget_ratio(item) or 0
        if r >= t * 0.97:
            break
        k = max(prim, key=lambda s: prim[s] if isinstance(prim[s], (int, float)) else -1)
        for s in prim:
            if isinstance(prim[s], (int, float)) and prim[s] > 0:
                prim[s] = prim[s] + (1 if s == k or prim[s] * 2 >= prim[k] else 0)
    r = budget_ratio(item) or 0
    if r > t * HIGH:                     # a whole point overshot a tiny budget; step back once
        k = max(prim, key=lambda s: prim[s])
        if prim[k] > 1:
            prim[k] -= 1
    return LOW * t <= (budget_ratio(item) or 0) <= HIGH * t


def _scale(item, f):
    for group in ("primary_stats", "secondary_stats"):
        stats = item.get(group) or {}
        for stat, amount in list(stats.items()):
            if stat not in STAT_MOD or not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
                continue
            v = amount * f
            if stat in RATING_KEYS:
                stats[stat] = max(MIN_RATING, int(round(v)))
            elif isinstance(amount, int) or float(amount).is_integer():
                stats[stat] = max(1, int(round(v)))
            else:
                stats[stat] = round(v, 1)


def _drop_drips(item):
    """The game's own drip rule (tools/drip_stats.drips, in the QA gate): a stat under the size that reads as real AND
    worth under a tenth of the item. Shrinking an item can make one, so it comes off and the rest is re-fitted."""
    from drip_stats import drips
    dropped = []
    for g, k, _v in drips(item):
        (item.get(g) or {}).pop(k, None)
        dropped.append(k)
    return dropped


def fit_stats(item):
    """Returns (before, after, note) if the item's stats changed, else None."""
    before = budget_ratio(item)
    if not before:
        return None
    t = target_for(item)
    low = 0.97 if item.get("rarity") == "epic" else LOW      # an epic never sits under its own line
    if low * t <= before <= HIGH * t:
        return None
    if has_effect(item) and before < t:
        # an effect pays for some of the stats, but never so much the item reads as a lower tier (an epic must still
        # beat a blue, tools/qa_epic_superiority.py); under 0.8 of its line it comes up to 0.85
        if before >= 0.8 * t:
            return None
        t = 0.85 * t
    snap = (json.dumps(item.get("primary_stats")), json.dumps(item.get("secondary_stats")))
    note = ""
    if before < t and _raise_primaries(item, t):
        after = budget_ratio(item) or 0.0
        if abs(after - t) < abs(before - t):
            return before, after, "raised through primaries"
    item["primary_stats"] = json.loads(snap[0]) if snap[0] != "null" else item.get("primary_stats")
    item["secondary_stats"] = json.loads(snap[1]) if snap[1] != "null" else item.get("secondary_stats")
    for _ in range(3):
        r = budget_ratio(item)
        if not r:
            break
        _scale(item, t / r)
        d = _drop_drips(item)
        if d:
            note = "dropped " + ", ".join(d)
        r2 = budget_ratio(item)
        if r2 and LOW * t <= r2 <= HIGH * t:
            break
    after = budget_ratio(item) or 0.0
    # Ratings can't go under 5, so at low levels two of them alone overfill the budget and squeeze the main stat down
    # to a single point (an item level 17 belt at agility 1, hit 5, crit 5). Drop floor ratings, cheapest first,
    # while that's still the case, and let the main stat take the room back.
    while after > HIGH * t:
        sec = item.get("secondary_stats") or {}
        floor = [k for k, v in sec.items() if k in RATING_KEYS and k in STAT_MOD and v == MIN_RATING]
        prim = item.get("primary_stats") or {}
        if not floor or not any(isinstance(v, (int, float)) and v > 0 for v in prim.values()):
            break
        del sec[min(floor, key=lambda k: STAT_MOD[k])]
        note = (note + "; " if note else "") + "dropped a floor rating"
        r = budget_ratio(item) or 0
        if r:
            _scale(item, t / r)
        after = budget_ratio(item) or 0.0
        if after < LOW * t:
            _raise_primaries(item, t)
            after = budget_ratio(item) or 0.0
    if after < LOW * t and before > t:
        # lowering in whole points undershot a small budget; climb back through the primaries
        _raise_primaries(item, t)
        after = budget_ratio(item) or 0.0
    if abs(after - t) >= abs(before - t):
        item["primary_stats"] = json.loads(snap[0])
        item["secondary_stats"] = json.loads(snap[1])
        return None
    if before < t and after > 0:
        note = (note + "; " if note else "") + "raised through every stat"
    return before, after, note


#: a shield that isn't a tank's carries less armour and block (Kyle, 4 Dec 2026: "Give tank shields higher armor
#: than caster ones"): a caster's, a healer's, a crusader's or a tinker's shield is held for its stats
NON_TANK_SHIELD = 0.6
TANK_SHIELD_STATS = {"block_value", "defense_rating", "dodge_rating", "parry_rating", "block_rating"}
TANK_IDENTS = {"tank", "tank_any", "shield_tank", "bear", "tank_weapon", "bear_weapon", "feral_guard"}


#: files the shield rule leaves exactly as they were: Kyle's hidden content is never touched (standing rule)
PROTECTED = {"secret_uniques.json", "azshara.json"}
_FILE = [None]


def shield_role_mult(item):
    """1.0 for a tank's shield, NON_TANK_SHIELD for anyone else's. A tank's shield says so in its stats (block,
    defense, dodge, parry) or its identity, or is all stamina and strength with nothing for a caster or a striker."""
    if _FILE[0] in PROTECTED or item.get("identity") in TANK_IDENTS:
        return 1.0
    stats = {k for k, v in {**(item.get("primary_stats") or {}), **(item.get("secondary_stats") or {})}.items()
             if isinstance(v, (int, float)) and v > 0}
    if stats & TANK_SHIELD_STATS:
        return 1.0
    if not stats or stats <= {"stamina", "strength"}:
        return 1.0
    return NON_TANK_SHIELD


def fix_armour(item):
    """Returns a list of (what, old, new)."""
    out = []
    budget, armor, dmg = A.budget_for(item)
    rm = A._RARITY[item["rarity"]]["stat_budget_multiplier"]
    if item.get("weapon_type") == "shield":
        role = shield_role_mult(item)
        from entities.item_budget import gear_level     # bends past 60 like everything else
        gl = gear_level(item["item_level"], item["rarity"])
        want_a = int(gl * SHIELD_ARMOR_K * rm * role)
        want_b = int(gl * SHIELD_BLOCK_K * rm * role)
        if item.get("armor_value") and item["armor_value"] != want_a:
            out.append(("armour", item["armor_value"], want_a))
            item["armor_value"] = want_a
        if item.get("block_value") and item["block_value"] != want_b:
            out.append(("block", item["block_value"], want_b))
            item["block_value"] = want_b
        return out
    if armor and item.get("armor_value") and item["armor_value"] != armor:
        out.append(("armour", item["armor_value"], armor))
        item["armor_value"] = armor
    if dmg and item.get("weapon_damage_max"):
        got = (item["weapon_damage_min"] + item["weapon_damage_max"]) / 2
        if abs(got / dmg - 1.0) > DMG_TOL:
            lo = max(1, int(dmg * 0.85))
            hi = max(lo + 1, int(dmg * 1.15))
            out.append(("damage", f"{item['weapon_damage_min']}-{item['weapon_damage_max']}", f"{lo}-{hi}"))
            item["weapon_damage_min"], item["weapon_damage_max"] = lo, hi
    return out


def _indent_of(text):
    m = re.search(r"\n( +)\S", text[:4000])
    if "\n" not in text[:2000].strip():
        return None
    return len(m.group(1)) if m else 2


def findings(limit=15):
    """For the QA gate (tools/qa_quest_overhaul.py): every item this pass would still move. A builder re-run or a
    new table that drifts off the curve fails QA here instead of shipping."""
    out = []
    for d in DIRS:
        for f in sorted((ROOT / d).rglob("*.json")):
            _FILE[0] = f.name
            try:
                data = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                continue
            stack = [data]
            while stack:
                o = stack.pop()
                if isinstance(o, dict):
                    if is_item(o):
                        r = fit_stats(o)
                        a = fix_armour(o)
                        if r or a:
                            what = (f"stats at {r[0]:.2f} of their line" if r else "") + \
                                   ((", " if r else "") + ", ".join(x[0] for x in a) if a else "")
                            out.append(f"item off the curve: {o.get('name')} (item level {o['item_level']}, "
                                       f"{f.relative_to(ROOT)}): {what}; run tools/curve_pass.py")
                    stack.extend(o.values())
                elif isinstance(o, list):
                    stack.extend(o)
    if len(out) > limit:
        out = out[:limit] + [f"...and {len(out) - limit} more items off the curve (tools/curve_pass.py --dry-run)"]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--list", type=int, default=0)
    args = ap.parse_args()

    stats_changed, other_changed, files = [], Counter(), Counter()
    seen_items = 0
    for d in DIRS:
        for f in sorted((ROOT / d).rglob("*.json")):
            _FILE[0] = f.name
            text = f.read_text(encoding="utf-8")
            try:
                data = json.loads(text)
            except Exception:
                continue
            changed = False
            stack = [data]
            while stack:
                o = stack.pop()
                if isinstance(o, dict):
                    if is_item(o):
                        seen_items += 1
                        r = fit_stats(o)
                        if r:
                            stats_changed.append((r[0], r[1], r[2], o.get("name"), o["item_level"], o.get("slot"),
                                                  str(f.relative_to(ROOT))))
                            changed = True
                        for what, old, new in fix_armour(o):
                            other_changed[what] += 1
                            changed = True
                    stack.extend(o.values())
                elif isinstance(o, list):
                    stack.extend(o)
            if changed:
                files[str(f.relative_to(ROOT))] += 1
                if not args.dry_run:
                    ind = _indent_of(text)
                    out = json.dumps(data, indent=ind, ensure_ascii=False) if ind else \
                        json.dumps(data, ensure_ascii=False, separators=(",", ":"))
                    f.write_text(out + ("\n" if text.endswith("\n") else ""), encoding="utf-8")

    up = sum(1 for s in stats_changed if s[1] > s[0])
    print(f"{seen_items} item entries read; stats moved onto the line: {len(stats_changed)} "
          f"({up} raised, {len(stats_changed) - up} lowered); {dict(other_changed)}; {len(files)} files"
          f"{' (dry run)' if args.dry_run else ''}")
    drips = sum(1 for s in stats_changed if "dropped " in s[2].replace("dropped a floor rating", ""))
    floors = sum(1 for s in stats_changed if "floor rating" in s[2])
    print(f"  drip stats dropped on {drips} items, a floor rating dropped on {floors}")
    if args.list:
        for b, a, note, n, lv, slot, src in sorted(stats_changed, key=lambda s: -abs(s[0] - 1))[:args.list]:
            print(f"   {b:5.2f} -> {a:4.2f}  ilvl {lv:3} {slot or '':10} {n:36} {src} {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
