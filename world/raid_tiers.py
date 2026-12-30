"""The four difficulties of a raid. Kyle, 26 Dec 2026: "why not give raids either of these.... Normal -> Uncharted -> Untamed -> Unbound", "To expand out T1 content", "you just use the same
ass gear and just make it higher ilvl", "the T1 sets can also be higher ilvl and the set bonuses will be better too". Three item levels a step (his yes, the same day).

An item from one of them is the item it always was, STEP levels higher for each difficulty. It keeps its name, its picture and its stat mix, and `Item.raid_tier` says which it's from. The card is
drawn in that difficulty's own finish (ui/tier_card.py): "different colours to inflate the ego. Unbound should look the most visually appealing and even Uncharted should look sexy".
"""
import copy

STEP = 3
#: in order; the key is what an item, a save and a lockout hold
TIERS = ("normal", "uncharted", "untamed", "unbound")
NAMES = {"normal": "Normal", "uncharted": "Uncharted", "untamed": "Untamed", "unbound": "Unbound"}


def index(tier):
    return TIERS.index(tier) if tier in TIERS else 0


def name(tier):
    return NAMES.get(tier, "Normal")


def level(base, tier):
    """A normal drop's item level, on this difficulty: a 75 is 75, 78, 81 or 84."""
    return int(base) + STEP * index(tier)


def tier_def(item_def, tier):
    """The same drop from a harder raid. It keeps its place on the item curve, so a piece that's a little over or under for its level stays so, and it's never rounded into a different item."""
    if not index(tier):
        return item_def
    from entities.item_budget import budget_ratio, fit_to_curve, gear_level
    old = item_def.get("item_level") or 75
    d = copy.deepcopy(item_def)
    was = budget_ratio(item_def)
    d["item_level"] = level(old, tier)
    d["raid_tier"] = tier
    if was:
        fit_to_curve(d, target=was)
    k = gear_level(d["item_level"], d.get("rarity")) / gear_level(old, item_def.get("rarity"))
    for key in ("weapon_damage_min", "weapon_damage_max", "armor_value", "block_value", "sell_price"):
        if d.get(key):
            d[key] = max(1, int(round(d[key] * k)))
    return d


# ---------------------------------------------------------------------------------------------- which one you're on
def _tm(tm=None):
    if tm is not None:
        return tm
    from world.travel_manager import get_travel_manager
    return get_travel_manager()


# ------------------------------------------------------------------------------- the ones who aren't in a raid
#: THE HUNTS: the sea's seven leviathans by the Far Shores, the Unwound Hours' seven, and the nine of Thunvald. Each is a raid of one boss, fought out in the open for a quest a week (world/quest_fights.py), so
#: the difficulty's picked where it's fought. Kyle, 26 Dec 2026: "Same with farshore raids", "Don't forget about farshore raids getting stronger".
HUNT_FIGHTS = ("lev_", "cvf_", "thf_")


def hunt_of(fight_id):
    """The raid id of a quest fight that has the four difficulties ("hunt:Grandmother Coil"), or None."""
    if not str(fight_id or "").startswith(HUNT_FIGHTS):
        return None
    from world.quest_fights import fights
    waves = (fights().get(fight_id) or {}).get("waves") or []
    return f"hunt:{waves[-1][0]}" if waves and waves[-1] else None


def title_of(raid_id):
    from world.raid import get
    return raid_id[5:] if str(raid_id).startswith("hunt:") else (get(raid_id) or {}).get("name", "")


def last_boss(raid_id):
    from world.raid import final_boss
    return raid_id[5:] if str(raid_id).startswith("hunt:") else final_boss(raid_id)


def current(raid_id, tm=None):
    """The difficulty that this raid is being run at: what was picked at its door, or the group leader's."""
    if raid_id is None:
        return "normal"
    if FORCE is not None:
        return FORCE
    if tm is None:
        from world.raid import _group_run
        run = _group_run(raid_id)
        if run is not None:
            return run.get("mode") if run.get("mode") in TIERS else "normal"
    got = (getattr(_tm(tm), "raid_tier_now", None) or {}).get(raid_id)
    return got if got in TIERS else "normal"


#: the sims' and the checks' switch: a difficulty for every raid, or None to ask the save
FORCE = None


def of_zone(zone_name, tm=None):
    """The difficulty here: "normal" anywhere that isn't in a raid."""
    from world.raid import raid_of_zone
    return current(raid_of_zone(zone_name), tm)


def save_key(raid_id, tm=None):
    """A raid's week is kept by difficulty: each of the four has kills of its own."""
    t = current(raid_id, tm)
    return raid_id if t == "normal" else f"{raid_id}@{t}"


def beaten(raid_id, tier):
    """Has the account beaten this raid's last boss on this difficulty? Opening one opens it for every character, as a raid's key does."""
    from world import atlas
    rec = atlas.record()
    if tier == "normal":
        boss = last_boss(raid_id)
        return bool(boss) and rec.has_killed(boss)
    return rec.count(f"raid_tier:{raid_id}:{tier}") > 0


def note_beaten(raid_id, tier):
    if tier != "normal" and not beaten(raid_id, tier):
        from world import atlas
        atlas.record().bump(f"raid_tier:{raid_id}:{tier}")


def why_not(raid_id, tier):
    """Why this difficulty is shut, in the words the door shows, or None."""
    i = index(tier)
    if not i or beaten(raid_id, TIERS[i - 1]):
        return None
    return f"It opens once you've beaten {last_boss(raid_id)} on {name(TIERS[i - 1])}."


def pick(raid_id, tier, tm=None):
    """Go in at this difficulty. -> (ok, message)."""
    no = why_not(raid_id, tier)
    if no:
        return False, no
    tm = _tm(tm)
    if getattr(tm, "raid_tier_now", None) is None:
        tm.raid_tier_now = {}
    tm.raid_tier_now[raid_id] = tier
    return True, f"{title_of(raid_id)}: {name(tier)}."


#: a hunt has only the one boss, so its words are about that
HUNT_WORDS = {"normal": "As it's always been.", "uncharted": "It has more health and hits harder.", "untamed": "Harder again, and it's learned something new.",
              "unbound": "As hard as it gets. It's learned something new, and it doesn't stop when it should."}
#: what each one says at the door
WORDS = {"normal": "The raid as it's always been.",
         "uncharted": "Everything in there has more health and hits harder.",
         "untamed": "Harder again, and every boss has learned something new.",
         "unbound": "As hard as it gets. Every boss has learned something new, and the last one of them doesn't stop when it should."}


def door_rows(raid_id):
    """[(tier, name, what it is or why it's shut, open?)] for the raid's door."""
    from world.raid import item_level
    base = item_level(raid_id)
    out = []
    for t in TIERS:
        no = why_not(raid_id, t)
        down = _down(raid_id, t)
        hunt = str(raid_id).startswith("hunt:")
        says = f"{HUNT_WORDS[t]} It drops item level {level(base, t)}." if hunt else f"{WORDS[t]} Bosses drop item level {level(base, t)}."
        out.append((t, name(t), no or says + (f" {down}" if down else ""), not no))
    return out


def _down(raid_id, tier):
    from world.raid import get, week
    s = (getattr(_tm(), "raid_saves", None) or {}).get(raid_id if tier == "normal" else f"{raid_id}@{tier}")
    if not s or int(s.get("week", -1)) != week():
        return ""
    killed = {k.split("|")[-1] for k in s.get("killed", ()) if k.startswith("boss|")}
    bosses = (get(raid_id) or {}).get("bosses") or []
    n = sum(b in killed for b in bosses)
    return f"{n} of {len(bosses)} bosses down this week." if n else ""


# ---------------------------------------------------------------------------------------------- how hard it is
_FACTORS = None


def factor(tier, what, name_=None, trash=None):
    """What a difficulty multiplies a raid creature by: "health", "hits" (its script) and "kit" (its ordinary attacks) for a boss, by name where it has a
    row of its own; "health", "damage" and "hits" for the rest. data/raids/tiers.json, fitted by tools/fit_raid_tiers.py."""
    global _FACTORS
    if not index(tier):
        return 1.0
    if _FACTORS is None:
        import json
        from pathlib import Path
        try:
            _FACTORS = json.loads((Path(__file__).resolve().parent.parent / "data" / "raids" / "tiers.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _FACTORS = {}
    row = _FACTORS.get(tier) or {}
    if trash is not None:
        rows = row.get("trash") or {}                    # by raid; one nobody has fitted takes the hardest there is
        own = rows.get(trash) or max(rows.values(), key=lambda r: r.get("health", 1.0), default={})
        return float(own.get(what, 1.0))
    own = (row.get("bosses") or {}).get(name_) or {}
    return float(own.get(what, (row.get("boss") or {}).get(what, 1.0)))


# ---------------------------------------------------------------------------------------------- pieces and sets
def raise_item(item, tier):
    """An item somebody already has, moved to this difficulty's level: a set piece from a harder token, or a crafted epic at the bench. Only its numbers move; what's
    been put on it (gems, an enchantment, kits, reworks) stays where it is. -> True if it changed."""
    was = getattr(item, "raid_tier", None) or "normal"
    if was == tier or tier not in TIERS:
        return False
    old = item.item_level
    grow(item, level(old - STEP * index(was), tier))
    item.raid_tier = None if tier == "normal" else tier
    from world.jewelcrafting import one_more
    one_more(item)
    grow_effects(item)
    return True


def grow(item, to):
    """Every number on a piece moved to another item level."""
    from entities.item import whole
    from entities.item_budget import gear_level
    old, item.item_level = item.item_level, to
    k = gear_level(to, item.rarity) / gear_level(old, item.rarity)
    for group in ("primary_stats", "secondary_stats"):
        stats = getattr(item, group, None) or {}
        for stat, v in stats.items():
            if isinstance(v, (int, float)) and v:
                stats[stat] = max(1, int(round(v * k))) if v > 0 else whole(v * k)
    for key in ("weapon_damage_min", "weapon_damage_max", "armor_value", "block_value", "sell_price"):
        v = getattr(item, key, None)
        if v:
            setattr(item, key, max(1, int(round(v * k))))


def grow_effects(item):
    """What a trinket or a relic does, on this difficulty: its numbers grow as a set bonus's do, and its words say so. What it did to start with is kept, so a piece raised twice isn't grown twice."""
    first = getattr(item, "plain_effects", None) or {"proc": item.proc, "use": item.use}
    if not (first.get("proc") or first.get("use")):
        return
    item.plain_effects = first
    tier = getattr(item, "raid_tier", None) or "normal"
    for k in ("proc", "use"):
        if first.get(k):
            setattr(item, k, scaled_bonus({"proc": first[k]}, tier)["proc"] if index(tier) else dict(first[k]))


#: A SET'S BONUSES, by difficulty. What's a share of something grows by SHARE, and a plain amount as the gear itself does
SHARE = {"normal": 1.0, "uncharted": 1.15, "untamed": 1.3, "unbound": 1.5}
AMOUNT = {t: 1.06 ** (STEP * i) for i, t in enumerate(TIERS)}
#: how often, how long, how many and how far aren't how strong
_FIXED = ("chance", "icd", "duration", "max_stacks", "max_targets", "turns", "cooldown", "targets", "charges", "power_coef", "tick")
_BONUS = {}


def _moves(key):
    return not any(key == f or key.endswith("_" + f) for f in _FIXED)


def scaled_bonus(bonus, tier, kind="damage"):
    """A set bonus as it is on this difficulty, its words with it. kind: who it's for ("tank", "healer", "caster" or "damage")."""
    if not index(tier):
        return bonus
    import json
    sig = (json.dumps(bonus, sort_keys=True, ensure_ascii=False), tier, kind)
    if sig in _BONUS:
        return _BONUS[sig]
    out, said = copy.deepcopy(bonus), {}
    share = SHARE[tier]

    def new(key, v):
        if isinstance(v, float) and abs(v) < 1 or key.endswith("_pct") or key == "pct":
            if abs(v) >= 1 and float(v).is_integer():                    # whole percents
                w = max(abs(v) + index(tier), round(abs(v) * share)) * (1 if v > 0 else -1)
                said[f"{abs(v):g}%"] = f"{abs(w):g}%"
                return type(v)(w)
            w = max(abs(v) + index(tier) / 100, round(abs(v) * share, 2)) * (1 if v > 0 else -1)
            said[f"{abs(v) * 100:g}%"] = f"{abs(w) * 100:g}%"
            return round(w, 4)
        w = max(abs(v) + index(tier), round(abs(v) * AMOUNT[tier])) * (1 if v > 0 else -1)
        said[f"{abs(v):g}"] = f"{abs(w):g}"
        return int(w)

    def walk(node):
        for k, v in list(node.items()):
            if isinstance(v, dict):
                if v.get("resource") != "combo":                          # combo points come whole
                    walk(v)
            elif isinstance(v, list):
                for x in v:
                    if isinstance(x, dict):
                        walk(x)
            elif isinstance(v, (int, float)) and not isinstance(v, bool) and v and _moves(k) and not (k == "cost_pct" and v >= 1):
                node[k] = new(k, v)
    walk({k: v for k, v in out.items() if k != "text"})
    if not said:                                                          # nothing in it but how often: then that
        def often(node):
            for k, v in node.items():
                if isinstance(v, dict):
                    often(v)
                elif isinstance(v, list):
                    for x in v:
                        if isinstance(x, dict):
                            often(x)
                elif k == "chance" and v < 100:
                    node[k] = min(100, int(round(v * share)))
                    said[f"{v:g}% chance"] = f"{node[k]:g}% chance"
        often(out)
    if not said:                                                          # a free cast, a turn longer: it can't be more so. Some of what they want most goes with it
        stat, amount, label = {"tank": ("stamina", 40, "Stamina"), "healer": ("healing_power", 70, "Healing Power"), "caster": ("spell_power", 52, "Spell Power")}.get(kind, ("attack_power", 70, "Attack Power"))
        n = int(round(amount * index(tier) * 1.06 ** (STEP * index(tier))))
        out["stats"] = {**(out.get("stats") or {}), stat: n}
        if out.get("text"):
            out["text"] = f"{out['text']} You also have +{n} {label}."

    def words(text):
        import re
        return re.sub(r"\d+(?:\.\d+)?%? chance|(?<!every )\d+(?:\.\d+)?%?(?! turns?\b)(?![\d.%])", lambda m: said.get(m.group(0), m.group(0)), text)
    for node in [out, *([out["proc"]] if isinstance(out.get("proc"), dict) else []), *(p for p in out.get("procs") or [] if isinstance(p, dict))]:
        for k in ("text", "describe"):
            if node.get(k):
                node[k] = words(node[k])
    _BONUS[sig] = out
    return out
