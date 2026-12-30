"""
Every boss's drops spread across the roles, so nobody is pigeonholed.

Kyle, 11 Dec 2026: "ensure that each boss doesnt lean too much to one style. the lure has all the healing shit" and
"all bosses should be spread out bro....for dungeons, caves, etc. dont pigeon hole people".

A pool LEANS when one role holds more than half of it (rounded up), or it covers fewer than three roles (fewer than
its size, for a pool under three). The roles are what a piece's stats spend on (tools/qa_leviathans._role): tank,
heal, cast, phys.

The fix re-roles pieces in place, from the most crowded role into a role the pool is missing, and only where the
piece can carry that role (cloth is never a tank; a two-hander or a bow is only ever physical; a wand is only ever a
caster's). The piece keeps its name, item level, slot, type, weapon damage, armour, sockets, flavour, and any flat
extra such as a resistance. Its role stats are replaced by the matching identity's line from
tools/build_crafted_gear.IDENTITIES, then scaled back to exactly the budget ratio it had (entities/item_budget).

Never touched: a piece with a proc or a named effect (data/items/item_effects.json) (those are hand-built around their role), a set piece, a legendary, a piece whose
name says its role ("Bulwark", "Spellweaver"...), a keepsake named for someone, a piece marked "role_locked",
data/loot/epic_drops.json, secret_uniques.json and hidden_boss_loot.json. A re-roled piece records "spread_role" so a rerun leaves it alone.

    python3 tools/spread_boss_loot.py            # report
    python3 tools/spread_boss_loot.py --write    # fix and save
"""
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

LOOT = ROOT / "data/loot"
SKIP_FILES = {"epic_drops.json", "secret_uniques.json", "hidden_boss_loot.json"}
#: keepsakes named for people (Kyle's Collar, off a Mulgore rare) keep what they are
KEEPSAKE = re.compile(r"\b(Kyle|Chris|Rafa)\b")
ROLES = ("tank", "heal", "cast", "phys")

#: words in a name that promise a role; a piece named for its role keeps it
NAMED = {
    "tank": r"bulwark|aegis|defender|protector|bastion|rampart|warden's ward|guardian|ward\b|wall\b",
    "heal": r"mend|heal|renew|mercy|prayer|blessed|lifegiv|restor|salve|vigil",
    "cast": r"spell|arcan|sorcer|mage|magus|wizard|hex|conjur|warlock|witch|channel|invok|occult",
    "phys": r"berserk|slayer|assassin|brute|cleaver|ripper|gutter|butcher|bloodlett|reaver|savage",
}

ACCESSORY = {"neck", "ring", "trinket", "back", "finger", "finger1", "finger2"}
RANGED_PHYS = {"bow", "gun", "crossbow", "thrown"}
TWO_HAND_PHYS = {"axe_2h", "sword_2h", "mace_2h", "polearm"}


def _role(i):
    from qa_leviathans import _role as r
    return r(i)


def _equip(i):
    return bool(i.get("slot")) and bool(i.get("primary_stats") or i.get("secondary_stats"))


def leans(items):
    eq = [i for i in items if _equip(i) and not str(i.get("set_id") or "").startswith("rs_")]          # a set from the road is one role's all through, and it's on top of the boss's own loot
    n = len(eq)
    if n < 2:
        return False
    r = Counter(_role(i) for i in eq)
    return max(r.values()) > math.ceil(n / 2) or len(r) < min(3, n)


def identity_for(item, role, k=0):
    """The identity a piece takes for a role, or None when the piece can't carry it."""
    slot = item.get("slot")
    wt = item.get("weapon_type")
    at = item.get("armor_type")
    if wt:
        if wt in TWO_HAND_PHYS or wt in RANGED_PHYS:
            return "strength" if role == "phys" and wt in TWO_HAND_PHYS else ("agility" if role == "phys" else None)
        if wt == "wand":
            return "caster" if role == "cast" else None
        if wt == "shield":
            return {"tank": "shield_tank", "heal": "mender"}.get(role)
        if wt == "staff":
            return {"cast": "caster", "heal": "healer"}.get(role)
        if wt in ("tome", "held_off_hand", "off_hand", "orb"):
            return {"cast": "caster", "heal": "healer"}.get(role)
        if wt == "dagger":
            return {"cast": "caster", "phys": "agility"}.get(role)
        if wt in ("mace", "mace_1h"):
            return {"cast": "caster", "heal": "healer", "phys": "strength"}.get(role)
        if wt in ("sword", "sword_1h"):
            return {"cast": "caster", "phys": ("agility", "strength")[k % 2]}.get(role)
        if wt in ("axe", "axe_1h", "fist_weapon"):
            return {"phys": "agility" if wt == "fist_weapon" else "strength"}.get(role)
        return None
    if slot in ACCESSORY or not at:
        return {"tank": "tank_any", "heal": "healer", "cast": "caster",
                "phys": ("agility", "strength")[k % 2]}[role]
    return {
        "cloth": {"cast": "caster", "heal": "high_healer"},
        "leather": {"tank": "bear", "heal": "healer", "phys": "agility"},
        "mail": {"heal": "tide_healer", "cast": "mail_caster", "phys": "hunter"},
        "plate": {"tank": "tank", "heal": "plate_healer", "phys": "strength"},
    }.get(at, {}).get(role)


def _effect_names():
    """Items given an on-use or equip effect by name (data/items/item_effects.json); the effect suits their role."""
    global _EFFECTS
    if _EFFECTS is None:
        try:
            _d = json.loads((ROOT / "data/items/item_effects.json").read_text(encoding="utf-8"))
            _EFFECTS = set(_d.get("effects", _d))
        except (OSError, ValueError):
            _EFFECTS = set()
    return _EFFECTS


_EFFECTS = None


def movable(item):
    if item.get("name") in _effect_names():
        return False
    if not _equip(item) or item.get("proc") or item.get("set_id") or item.get("rarity") == "legendary":
        return False
    if item.get("role_locked") or item.get("spread_role") or KEEPSAKE.search(item.get("name", "")):
        return False
    pat = NAMED.get(_role(item))
    return not (pat and re.search(pat, item.get("name", ""), re.I))


def restat(item, ident):
    """Give a piece an identity's line, at the budget ratio it already had. Returns False if it can't be priced."""
    import build_crafted_gear as C
    from entities.item_budget import PRIMARY, budget_ratio, fit_to_curve
    from world.jewelcrafting import stat_costs
    before = budget_ratio(item)
    if not before:
        return False
    costs = stat_costs()
    line = C.IDENTITIES[ident][0]
    if item.get("weapon_type"):
        line = C.IDENTITIES[C.weapon_identity(item["weapon_type"], ident)][0]
    if any(k not in costs for k in line):
        return False
    keep = {}
    for g in ("primary_stats", "secondary_stats"):
        for k, v in (item.get(g) or {}).items():
            if k.endswith("_resistance"):
                keep[k] = v
    item["primary_stats"] = {k: 100 * v / costs[k] for k, v in line.items() if k in PRIMARY}
    item["secondary_stats"] = {k: 100 * v / costs[k] for k, v in line.items() if k not in PRIMARY}
    fit_to_curve(item, before)
    for g in ("primary_stats", "secondary_stats"):
        item[g] = {k: (int(round(v)) if isinstance(v, float) else v) for k, v in item[g].items()}
    item["secondary_stats"].update(keep)
    item["identity"] = ident
    item["stat_template"] = C.IDENTITIES[ident][1]
    return True


def spread(items):
    """Fix one pool in place. Returns the pieces it re-roled as (name, old, new)."""
    moved = []
    for _ in range(len(items)):
        if not leans(items):
            break
        eq = [i for i in items if _equip(i)]
        r = Counter(_role(i) for i in eq)
        missing = [x for x in ROLES if not r[x]] or sorted(ROLES, key=lambda x: r[x])
        crowd = sorted(r, key=lambda x: -r[x])
        done = False
        for want in missing:
            for src in crowd:
                if src == want or r[src] <= 1:
                    continue
                for k, it in enumerate(eq):
                    if _role(it) != src or not movable(it):
                        continue
                    ident = identity_for(it, want, k)
                    if not ident:
                        continue
                    import copy
                    old = copy.deepcopy(it)
                    if restat(it, ident) and _role(it) == want:
                        it["spread_role"] = want
                        moved.append((it.get("name"), src, want))
                        done = True
                        break
                    it.clear()
                    it.update(old)
                if done:
                    break
            if done:
                break
        if not done:
            break
    return moved


def main(write=False):
    total, fixed, stuck, moved = 0, 0, [], 0
    for path in sorted(LOOT.glob("*.json")):
        if path.name in SKIP_FILES:
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        changed = False
        for boss, items in data.items():
            if boss.startswith("_") or not isinstance(items, list):
                continue
            if not leans(items):
                continue
            total += 1
            m = spread(items)
            moved += len(m)
            if m:
                changed = True
            if leans(items):
                eq = [i for i in items if _equip(i)]
                stuck.append((path.name, boss, dict(Counter(_role(i) for i in eq))))
            else:
                fixed += 1
        if changed and write:
            path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{total} pools leaned; {fixed} spread out by re-roling {moved} pieces; {len(stuck)} still lean")
    for s in stuck[:40]:
        print("   ", *s)
    return stuck


if __name__ == "__main__":
    main("--write" in sys.argv)
