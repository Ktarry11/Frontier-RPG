"""What a companion turns up with, and what they've been up to when you've left them at home.

Kyle, 27 Dec 2026: "we should make the recruits a little less "feed me" like...how come they never show up with an enchant once in a while, or have some potions when you recruit
them or food, or even a rune or something on their souls....we leave them alone and they just dont progress? lol"

    first(char)            the first time they join: something to eat, some potions, and now and then an enchantment or a rune that they've sorted out for themselves
    meanwhile(char, days)  after `days` of the market's days at home (an hour of play each): their bags filled up again, and up to one new thing a day on what hasn't got one
    said(name, got)        the same in a sentence, for the screen that they join on

    share(char, hero)      the food and the potions go in the hero's bags, where the whole party eats and drinks out of

They only ever fill what's empty: an enchantment or a rune that you gave them is never touched. Until 30 Dec 2026 the food and the potions stayed in their own bags, and there's no
screen for those ("They have been but I can't access it", a friend of Kyle's).
"""
import random

ENOUGH_DAYS = 6                 # nobody gets through more than this in one go
POTIONS = {"healer": ("mana_potion", "health_potion"), "tank": ("health_potion",)}
WANTS = {"str_physical": ("strength", "stamina", "attack_power", "crit_rating", "hit_rating"), "agi_physical": ("agility", "attack_power", "crit_rating", "hit_rating", "haste_rating"),
         "int_caster": ("intellect", "spell_power", "crit_rating", "spell_hit_rating", "haste_rating"), "spi_healer": ("spirit", "healing_power", "mp5", "intellect"),
         "str_int_hybrid": ("strength", "intellect", "spell_power", "attack_power"), "agi_int_hybrid": ("agility", "intellect", "attack_power", "spell_power")}


def _best(char, kind):
    """The best thing of a kind that a shop sells, for their level."""
    from entities.consumable_manager import get_consumable_manager
    cm = get_consumable_manager()
    rows = [c for c in cm.get_consumables_by_category(kind) if (c.get("required_level") or 1) <= char.level and 0 < int(c.get("vendor_price") or 0) < 8000]
    return max(rows, key=lambda c: (c.get("required_level") or 1, c.get("vendor_price") or 0), default=None)


def _put(char, kind, n, most, got):
    from entities.consumable_manager import get_consumable_manager
    c = _best(char, kind)
    if c is None:
        return
    has = sum(x.quantity for x in char.consumables if x.consumable_type == kind)
    n = min(n, most - has)
    if n > 0:
        char.add_consumable(get_consumable_manager().get_consumable(c["consumable_id"], n))
        got.append(f"{n} {c['name']}" + ("s" if n > 1 and c["name"].endswith(("Potion", "Roast")) else ""))


def _bags(char, rng, got):
    from combat.party_role import role_of
    try:
        role = role_of(char)
    except Exception:                                               # noqa: BLE001
        role = None
    mana = getattr(char, "mana", 0) > 0 and char.mana_per_turn() > 0
    _put(char, "meal", rng.randint(2, 5), 8, got)
    if mana:
        _put(char, "drink", rng.randint(2, 5), 8, got)
    kinds = POTIONS.get(role) or (("mana_potion", "health_potion") if mana else ("health_potion",))
    for k in kinds[:2]:
        if not mana and k == "mana_potion":
            continue
        _put(char, k, rng.randint(1, 3), 5, got)


def _template(char):
    import json
    from functools import lru_cache
    from pathlib import Path

    @lru_cache(maxsize=1)
    def rows():
        return json.loads((Path(__file__).resolve().parent.parent / "data/items/spec_gear.json").read_text(encoding="utf-8"))
    return (rows().get(getattr(char, "locked_spec", None)) or {}).get("stat_template")


def _enchant(char, rng):
    """One enchantment that suits them, on something that hasn't got one. -> the item, or None."""
    from world import enchanting as E
    want = WANTS.get(_template(char), ("stamina",))
    bare = [i for i in char.equipment.slots.values() if i is not None and not getattr(i, "enchant_id", None) and not getattr(i, "storied", None) and E.groups_for(i)]
    rng.shuffle(bare)
    for item in bare:
        fits = [(e["level"], sum(1 for s in e["stats"] if s in want), k) for k, e in E.data()["enchants"].items()
                if e["level"] <= min(char.level, E.item_level(item) + 5) and e.get("stats") and not e.get("proc") and e["group"] in E.groups_for(item) and any(s in want for s in e["stats"])]
        if fits:
            top = max(f[0] for f in fits)
            item.enchant_id = rng.choice([k for lv, _n, k in fits if lv == top])
            return item
    return None


def _rune(char, rng):
    """One rune on an empty place on their soul, never the Capstone's. -> its name, or None."""
    from combat.party_role import role_of
    from world import runes as R
    s = R.soul(char)
    free = [k for k in range(R.SLOTS) if k != R.CAPSTONE_SLOT and not s[k]]
    if not free or char.level < 20:
        return None
    try:
        job = {"tank": "tank", "healer": "healing"}.get(role_of(char), "damage")
    except Exception:                                               # noqa: BLE001
        job = "damage"
    ok = [(rn["level"], k) for k, rn in R.data()["runes"].items() if not rn["capstone"] and "pact" not in rn["family"] and rn.get("role") in (job, "any") and R.can_imprint(char, free[0], k)[0]]
    if not ok:
        return None
    top = max(lv for lv, _k in ok)
    s[free[0]] = rng.choice([k for lv, k in ok if lv == top])
    return R.rune(s[free[0]])["name"]


def _settle(char):
    if hasattr(char, "_recalculate_derived_stats"):
        char._recalculate_derived_stats()
        char.current_health, char.current_mana = char.health, char.mana


def _asher(char):
    return getattr(char, "recruit_id", None) == "asher"             # his things are his own, and they don't change


def share(char, hero):
    """Move what a companion's carrying to eat and drink into the hero's bags. -> how many stacks. (Party.add_member, and Party.from_dict for the ones
    who had been sitting on theirs since before.)"""
    if hero is None or char is hero or not getattr(char, "recruit_id", None) or getattr(char, "_coop_owner", None) or getattr(char, "_trial_guest", False):
        return 0
    mine, moved = list(getattr(char, "consumables", None) or []), 0
    for c in mine:
        hero.add_consumable(c)
        moved += 1
    char.consumables = []
    for bar in (getattr(char, "hotbar", None), getattr(char, "extra_slots", None)):         # one on their bar is the hero's stack from now on
        for i, s in enumerate(bar or []):
            if any(s is c for c in mine):
                bar[i] = next((c for c in hero.consumables if c.consumable_id == s.consumable_id), None)
    return moved


def first(char, rng=random):
    got = []
    _bags(char, rng, got)
    if not _asher(char):
        for chance in (0.45, 0.15):
            if char.level >= 8 and rng.random() < chance:
                it = _enchant(char, rng)
                if it is not None:
                    got.append(f"an enchantment on {it.name}")
        if rng.random() < 0.30:
            r = _rune(char, rng)
            if r:
                got.append(f"a {r} on their soul")
        _settle(char)
    char.pockets = {"away": 0, "got": got}
    return got


def meanwhile(char, days, rng=random):
    got = []
    if days < 1:
        char.pockets = None
        return got
    _bags(char, rng, got)
    if not _asher(char):
        for _ in range(min(ENOUGH_DAYS, int(days))):
            if rng.random() < 0.45:
                it = _enchant(char, rng) if char.level >= 8 else None
                if it is not None:
                    got.append(f"an enchantment on {it.name}")
            elif rng.random() < 0.35:
                r = _rune(char, rng)
                if r:
                    got.append(f"a {r} on their soul")
        _settle(char)
    char.pockets = {"away": int(days), "got": got}
    return got


def said(char):
    """'They've come with 3 Healing Potions and an enchantment on Ringmail Gloves.', or ''."""
    p = getattr(char, "pockets", None)
    if not p or not p["got"]:
        return ""
    got = p["got"][:5]
    words = got[0] if len(got) == 1 else ", ".join(got[:-1]) + " and " + got[-1]
    name = char.name.split()[0]
    fed = " The food and drink and the potions are in your bags." if any(w[:1].isdigit() for w in got) else ""
    return (f"{name} has been busy while you were apart, and has {words}." if p["away"] else f"{name} has come with {words}.") + fed
