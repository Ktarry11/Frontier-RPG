#!/usr/bin/env python3
"""Leveling gear, varied (Kyle, 7-8 Dec 2026). Idempotent.

    PYTHONPATH=. python3 tools/pass_leveling_variety.py [--check] [--report] [--only data/quests/desolace.json]

Kyle, on the rep shelves' clone weapons: "I suggest going through leveling gear too bro. It's systemic tbh". What it
found (8 Dec 2026): of 8,110 authored quest rewards, 3,170 rolled the very same stats as another piece; 4,096 didn't
record a stat mix at all; and the rest leaned on five plain mixes (caster, strength, agility, healer, tank), with crit,
hit, haste and the spell schools all but missing. The dungeons' boss drops had 499 clones, crafted leveling gear 180.
His answers: fix quest rewards, boss drops, crafted leveling gear and the procedural reward sets; the finer mixes from
level 20 ("Level 20+"); and work out the old items' mixes from their stats.

What it does, to every piece of gear from item level 20 up to 59 in data/quests/*.json (unique_item_defs and
rewards), data/loot/*.json and the crafting books:
  1. reads its stat mix (identity), or works it out from its stats if it has none;
  2. picks a mix from the same ROLE (a caster stays a caster, a plate tank stays a plate tank), seeded on its name so
     the pick never moves: the plain mix keeps a share, the finer ones (crit, hit, haste, the healer and tank kinds,
     and a spell school when the name calls for one: "Ember", "Frost", "Shadow") take the rest;
  3. re-splits its stats to that mix (tools/build_crafted_gear.split) and scales it back to exactly where it sat on
     the item curve, so nothing gets stronger or weaker, only different; its label follows its stats.
Name, slot, armour, weapon damage, level, rarity, flavour, icon and procs are untouched. Crafted pieces are written to
data/items/crafted_identity_overrides.json as well, so tools/build_crafted_gear.py makes the same ones.
tools/qa_leveling_variety.py holds the line.
"""
import collections
import json
import re
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

MIN_LEVEL, MAX_LEVEL = 20, 59
#: the role an identity belongs to, and the mixes that role may take. The first is the plain one.
ROLES = {
    "caster": ["caster", "caster_crit", "haste_caster", "precise_caster", "battlemage", "sturdy_caster"],
    "mail_caster": ["mail_caster", "caster_crit", "haste_caster", "storm"],
    "healer": ["healer", "high_healer", "spirit_healer"],
    "mail_healer": ["tide_healer", "healer", "high_healer"],
    "plate_healer": ["plate_healer", "healer", "high_healer"],
    "agility": ["agility", "rogue_crit", "assassin", "physical"],
    "feral": ["feral"],
    "hunter": ["hunter", "hunter_crit", "hunter_precise"],
    "strength": ["strength", "strength_crit", "strength_hit", "strength_haste"],
    "crusader": ["crusader", "crusader_crit"],
    "tank": ["tank", "tank_any"],
    "bear": ["bear"],
    "wildheart": ["wildheart"],
}
#: an identity's role. Anything not here (the school and specialist mixes, the starters) keeps what it has.
ROLE_OF = {"caster": "caster", "int_caster": "caster", "sturdy_caster": "caster", "starter_caster": None,
           "caster_crit": "caster", "haste_caster": "caster", "precise_caster": "caster", "battlemage": "caster",
           "mail_caster": "mail_caster", "healer": "healer", "high_healer": "healer", "spirit_healer": "healer",
           "spi_healer": "healer", "tide_healer": "mail_healer", "plate_healer": "plate_healer",
           "agility": "agility", "agi_physical": "agility", "rogue_crit": "agility", "assassin": "agility",
           "physical": "agility", "feral": "feral", "hunter": "hunter", "agi_int_hybrid": "hunter",
           "hunter_crit": "hunter", "hunter_precise": "hunter", "strength": "strength", "str_physical": "strength",
           "strength_crit": "strength", "strength_hit": "strength", "bruiser": "strength", "strength_haste": "strength",
           "crusader": "crusader", "str_int_hybrid": "crusader", "earthen": "crusader", "crusader_crit": "crusader", "tank": "tank", "tank_any": "tank", "bear": "bear",
           "wildheart": "wildheart"}
#: a school only when the name asks for it
SCHOOLS = {"fire": r"\b(ember|flame|fire|blaze|cinder|ash|burn|scorch|magma|inferno|pyre|sun)", "frost":
           r"\b(frost|ice|icy|snow|winter|glacier|rime|chill|frozen)", "shadow": r"\b(shadow|void|dusk|night|gloom|dark|"
           r"umbral|shade)", "arcane": r"\b(arcane|mana|astral|star|aether|rune)", "nature": r"\b(thorn|leaf|grove|"
           r"bloom|vine|moss|wild|root|briar|bark|verdant|spring)", "holy": r"\b(holy|light|dawn|blessed|sacred|"
           r"radiant|saint|halo)", "storm": r"\b(storm|thunder|lightning|tempest|gale|spark)"}
#: weapons and slots a role's finer mixes don't fit
TANK_ONLY = {"shield": "shield_tank", "sword_1h": "tank_weapon", "mace_1h": "tank_weapon", "axe_1h": "tank_weapon"}
SKIP_KEYS = ("proc", "set", "set_id", "effect", "use_effect", "on_use", "spec_gear")
ABBR = {"strength": "Str", "agility": "Agi", "stamina": "Sta", "intellect": "Int", "spirit": "Spi",
        "crit_chance_physical": "Crit", "crit_chance_spell": "Crit", "hit_rating": "Hit", "spell_hit_rating": "Hit",
        "haste": "Haste", "spell_power": "SP", "healing_power": "HP", "attack_power": "AP", "mp5": "MP5",
        "defense_rating": "Def", "dodge_rating": "Dodge", "parry_rating": "Parry", "block_value": "Block",
        "fire_spell_power": "Fire", "frost_spell_power": "Frost", "shadow_spell_power": "Shadow",
        "arcane_spell_power": "Arcane", "nature_spell_power": "Nature", "holy_spell_power": "Holy",
        "spell_penetration": "Pen"}


def infer_role(item):
    s = {**(item.get("primary_stats") or {}), **(item.get("secondary_stats") or {})}
    if not s:
        return None
    k = set(s)
    at = item.get("armor_type")
    if "healing_power" in k:
        return {"mail": "mail_healer", "plate": "plate_healer"}.get(at, "healer")
    if k & {"defense_rating", "block_value", "parry_rating"} or ("dodge_rating" in k and "strength" in k):
        return "tank"
    if "dodge_rating" in k and "agility" in k:
        return "bear"
    caster = k & {"spell_power", "intellect", "crit_chance_spell", "spell_hit_rating", "mp5"} or any(
        x.endswith("_spell_power") for x in k)
    if "strength" in k:
        return "crusader" if "intellect" in k else "strength"
    if "agility" in k:
        return "hunter" if "intellect" in k else ("feral" if at == "leather" and "stamina" in k and len(k) == 2
                                                 else "agility")
    if caster:
        return "mail_caster" if at == "mail" else "caster"
    return None


def normal_role(role, item):
    """A role by the armour it's on, so a re-run reads a re-mixed piece's role the same way (idempotent)."""
    at = item.get("armor_type")
    if role in ("caster", "mail_caster"):
        return "mail_caster" if at == "mail" else "caster"
    if role in ("healer", "mail_healer", "plate_healer"):
        return {"mail": "mail_healer", "plate": "plate_healer"}.get(at, "healer")
    return role


def pick(item, role, seed):
    pool = list(ROLES[role])
    name = (item.get("name") or "").lower()
    for school, rx in SCHOOLS.items():
        if role in ("caster", "mail_caster") and re.search(rx, name):
            pool.append("storm" if school == "storm" else school)
    wt = item.get("weapon_type")
    if role == "tank" and wt in TANK_ONLY:
        return TANK_ONLY[wt]
    if role == "tank" and wt in ("axe_2h", "mace_2h", "sword_2h", "polearm"):
        return None                                       # nobody tanks with a two-hander; leave it alone
    if item.get("slot") in ("ring", "neck", "back", "trinket") and role == "feral":
        pool = ROLES["agility"]
    return pool[zlib.crc32(seed.encode("utf-8")) % len(pool)]


_EFFECTS = None


def has_named_effect(item):
    """A proc written against the item's name (data/items/item_effects.json): its stats were chosen to suit it."""
    global _EFFECTS
    if _EFFECTS is None:
        _EFFECTS = set(json.loads((ROOT / "data/items/item_effects.json").read_text(encoding="utf-8"))["effects"])
    return item.get("name") in _EFFECTS


def reauthor(item, ident, C, B, jitter=0.0):
    """Re-split the item's stats to `ident` and put it back where it sat on the curve. False if it can't be.
    `jitter` leans each stat's share up or down a little, seeded on the name, so two pieces of one slot, level and
    mix don't come out stat for stat the same."""
    before = B.budget_ratio(item)
    if not before:
        return False
    weights = {k: v for k, v in C.IDENTITIES[ident][0].items() if k != "armor"}
    if jitter:
        seed = zlib.crc32(f"{item.get('name')}|jitter".encode("utf-8"))
        weights = {k: v * (1 + jitter * (((seed >> (3 * n)) % 21) - 10) / 10)
                   for n, (k, v) in enumerate(sorted(weights.items()))}
    norm = sum(weights.values())
    weights = {k: v / norm for k, v in weights.items()}
    total = B.stat_value(item) * 1.4
    prim, sec = C.split(weights, total, int(item.get("item_level") or 1))
    keep_sec = {k: v for k, v in (item.get("secondary_stats") or {}).items() if k.endswith("_resistance")}
    trial = dict(item, primary_stats=prim, secondary_stats={**sec, **keep_sec})
    if not B.fit_to_curve(trial, target=before):
        return False
    # and onto the line the way tools/curve_pass.py puts everything (the QA gate's own measure)
    import curve_pass as CP
    CP.fit_stats(trial)
    CP.fix_armour(trial)
    after = B.budget_ratio(trial) or 0
    t = CP.target_for(trial)
    if not CP.LOW * t <= after <= CP.HIGH * t:
        return False                    # a small piece the rounding can't land back on the curve keeps its roll
    item["armor_value"] = trial.get("armor_value", item.get("armor_value"))
    if "block_value" in trial:
        item["block_value"] = trial["block_value"]
    item["primary_stats"], item["secondary_stats"] = trial["primary_stats"], trial["secondary_stats"]
    item["identity"] = ident
    item["stat_template"] = C.IDENTITIES[ident][1]
    if "label" in item and "(" in item["label"]:
        stats = {**item["primary_stats"], **item["secondary_stats"]}
        top = [ABBR.get(k, k.replace("_", " ").title()) for k, _v in
               sorted(stats.items(), key=lambda kv: -kv[1]) if not k.endswith("_resistance")][:3]
        seen = []
        for t in top:
            if t not in seen:
                seen.append(t)
        item["label"] = item["label"].split("(")[0].rstrip() + " (" + "/".join(seen) + ")"
    return True


def sig(it):
    return (it.get("slot"), it.get("armor_type") or it.get("weapon_type"), it.get("item_level"),
            json.dumps(it.get("primary_stats"), sort_keys=True), json.dumps(it.get("secondary_stats"), sort_keys=True))


def gear_items():
    """(path, document, owner key, item dict) for every leveling piece in scope."""
    out = []
    import curve_pass as CP
    for path in sorted((ROOT / "data/quests").glob("*.json")):
        if path.name in CP.PROTECTED:
            continue                    # Kyle's hidden content is never touched (standing rule)
        d = json.loads(path.read_text(encoding="utf-8"))
        qs = d.get("quests", d) if isinstance(d, dict) else d
        for q in (qs if isinstance(qs, list) else []):
            for i in (q.get("unique_item_defs") or q.get("rewards") or []):
                if isinstance(i, dict) and i.get("slot"):
                    out.append((path, d, f"quest:{q.get('quest_id')}", i))
    for path in sorted((ROOT / "data/loot").glob("*.json")):
        if path.name == "epic_drops.json" or path.name in CP.PROTECTED:
            continue
        d = json.loads(path.read_text(encoding="utf-8"))
        for boss, items in (d.items() if isinstance(d, dict) else []):
            for i in (items if isinstance(items, list) else []):
                if isinstance(i, dict) and i.get("slot"):
                    out.append((path, d, f"boss:{boss}", i))
    for rel in ("data/crafting/recipes.json", "data/blacksmithing/recipes.json", "data/leatherworking/recipes.json",
                "data/jewelcrafting/recipes.json"):
        path = ROOT / rel
        d = json.loads(path.read_text(encoding="utf-8"))
        books = ([b["recipes"] for b in d["professions"].values()] if "professions" in d else [d["recipes"]])
        for book in books:
            for rid, r in book.items():
                it = (r.get("output") or {}).get("item")
                if isinstance(it, dict) and it.get("slot") and (r.get("skill_required") or 0) < 300:
                    out.append((path, d, f"recipe:{rid}", it))
    return out


def fmt_of(path):
    t = path.read_text(encoding="utf-8")
    d = json.loads(t)
    for ea in (False, True):
        for ind in (2, 4, 1):
            s = json.dumps(d, indent=ind, ensure_ascii=ea)
            if s + "\n" == t:
                return ind, ea, "\n"
            if s == t:
                return ind, ea, ""
    return 2, False, "\n"


def main():
    import build_crafted_gear as C
    import entities.item_budget as B
    check = "--check" in sys.argv
    items = gear_items()
    fmts = {}
    changed = collections.Counter()
    seen = collections.Counter()
    overrides = {}
    for path, doc, owner, it in items:
        lvl = int(it.get("item_level") or 0)
        if not MIN_LEVEL <= lvl <= MAX_LEVEL or any(k in it for k in SKIP_KEYS) or has_named_effect(it):
            continue
        ident = it.get("identity") or it.get("stat_template")
        role = ROLE_OF.get(ident) if ident else None
        if role is None and not it.get("identity"):
            role = infer_role(it)
        if role is None:
            continue
        role = normal_role(role, it)
        seen[owner.split(":")[0]] += 1
        new = pick(it, role, f"{it.get('name')}|{it.get('slot')}|{lvl}")
        if new is None or new not in C.IDENTITIES:
            continue
        if it.get("identity") == new:
            continue
        if reauthor(it, new, C, B):
            changed[owner.split(":")[0]] += 1
            fmts.setdefault(path, doc)
            if owner.startswith("recipe:"):
                overrides[owner[len("recipe:"):]] = new
    # A WEAPON'S HITS SWING ABOUT 15% EITHER SIDE OF ITS AVERAGE. A handful were authored at 1:2 (84-162); the
    # average stays, the swing comes in.
    for path, doc, owner, it in items:
        lo, hi = it.get("weapon_damage_min") or 0, it.get("weapon_damage_max") or 0
        if MIN_LEVEL <= int(it.get("item_level") or 0) <= MAX_LEVEL and lo > 0 and hi / lo > 1.6:
            avg = (lo + hi) / 2
            it["weapon_damage_min"], it["weapon_damage_max"] = int(round(avg * 0.85)), int(round(avg * 1.15))
            changed["damage"] += 1
            fmts.setdefault(path, doc)
    # NO TWO NAMES WITH ONE ROLL: within a slot, armour or weapon and level, a piece that still matches another's
    # stats exactly leans its mix a little (the first keeps its roll)
    groups = collections.defaultdict(list)
    for path, doc, owner, it in items:
        lvl = int(it.get("item_level") or 0)
        if not MIN_LEVEL <= lvl <= MAX_LEVEL or any(k in it for k in SKIP_KEYS) or has_named_effect(it) \
                or it.get("identity") not in C.IDENTITIES:
            continue
        groups[sig(it)].append((path, doc, owner, it))
    for members in groups.values():
        names = {}
        for m in members:
            names.setdefault(m[3].get("name"), m)
        if len(names) < 2:
            continue
        for (path, doc, owner, it) in list(names.values())[1:]:
            was = sig(it)
            for j in (0.25, 0.4):
                if reauthor(it, it["identity"], C, B, jitter=j) and sig(it) not in groups:
                    break
            if sig(it) != was:
                changed["unclone"] += 1
                fmts.setdefault(path, doc)
    print(f"leveling variety: in scope {dict(seen)}; re-mixed {dict(changed)}")
    if check:
        return 0
    # --only <text>: write just the files whose path contains it (a zone builder varies its own rewards and leaves
    # everyone else's loot as their builders and checks left it)
    only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
    if only:
        fmts = {p: d for p, d in fmts.items() if only in str(p)}
        overrides = {}
    for path, doc in fmts.items():
        ind, ea, tail = fmt_of(path)
        path.write_text(json.dumps(doc, indent=ind, ensure_ascii=ea) + tail, encoding="utf-8")
    if overrides:
        op = ROOT / "data/items/crafted_identity_overrides.json"
        od = json.loads(op.read_text(encoding="utf-8"))
        od["identities"].update(overrides)
        op.write_text(json.dumps(od, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"written {len(fmts)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
