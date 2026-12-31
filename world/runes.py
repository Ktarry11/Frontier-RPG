"""Runes on the soul (Runecrafting).

Data: data/runecrafting/runes.json, written by tools/build_runecrafting.py (Kyle's calls are
there). A character's soul is `character.soul_runes`: four slots, the last one the Capstone's.
Every party member has their own.

WHERE EACH KIND OF RUNE TAKES HOLD
  effects    talent-pool keys (all_damage, healing_received_pct...), folded into
             Character.get_talent_effects, so every formula that reads talents reads runes too.
  procs      hung on the character by Character._sync_equipment_procs, beside item procs.
  Capstones  read at the point they change: landing_school() from Monster.take_damage and the DoT
             branch, gamble() from the damage rolls, and the heal/HoT/DoT branches of
             combat/abilities.py for Renewal, Surge and Detonation.

KYLE'S RULE FOR CONVERSION ("one rule I'd be very careful about"): separate ability identity from
damage identity. A Fireball converted to Frost is still Fireball for talents, bonuses and the
ability's own school; only where it LANDS changes, so the target's Frost resistance decides it.
That's why conversion happens in take_damage (landing) and never in _resolve_damage_school
(identity).

Ranks of a Capstone are how often it happens (30%, 70%, always), rolled per hit, per heal, or
per DoT/HoT when it's applied.
"""
import json
import random
from functools import lru_cache
from pathlib import Path

from world import signatures

ROOT = Path(__file__).resolve().parent.parent
SLOTS = 4
CAPSTONE_SLOT = 3
ELEMENTS = ("fire", "frost", "nature", "shadow", "holy", "arcane")


@lru_cache(maxsize=1)
def data():
    path = ROOT / "data/runecrafting/runes.json"
    if not path.exists():
        return {"runes": {}}
    return json.loads(path.read_text(encoding="utf-8"))


def rune(rune_id):
    return (data()["runes"].get(rune_id) or signatures.rune(rune_id)) if rune_id else None


def is_rune(material_id):
    return material_id in data()["runes"] or signatures.rune(material_id) is not None


def soul(character):
    """The character's four slots (rune ids or None), made on first use."""
    s = getattr(character, "soul_runes", None)
    if not isinstance(s, list) or len(s) != SLOTS:
        s = (list(s) if isinstance(s, list) else []) + [None] * SLOTS
        s = s[:SLOTS]
        try:
            character.soul_runes = s
        except Exception:
            pass
    return s


def _owner(who):
    """Whose soul counts for this attacker: a pet fights with its owner's runes."""
    owner = getattr(who, "owner", None)
    return owner if owner is not None and hasattr(owner, "soul_runes") else who


def worn(character):
    return [rune(r) for r in soul(character) if rune(r)]


@lru_cache(maxsize=1)
def resonance_data():
    """data/runecrafting/resonances.json (tools/build_rune_resonances.py)."""
    path = ROOT / "data/runecrafting/resonances.json"
    if not path.exists():
        return {"role": {}, "named": {}, "pacts": {}, "upside": {}, "growth": []}
    return json.loads(path.read_text(encoding="utf-8"))


# ------------------------------------------------------------------ living runes
def growth_kills(character, rune_id):
    return int((getattr(character, "rune_growth", None) or {}).get(rune_id, 0))


def growth_step(character, rune_id):
    """(name, bonus) of the growth this rune has reached on this character, or (None, 0.0)."""
    got = (None, 0.0)
    for step in resonance_data().get("growth", []):
        if growth_kills(character, rune_id) >= step["kills"]:
            got = (step["name"], step["bonus"])
    return got


def record_kills(character, n):
    """A fight won: every rune on the soul counts the kills (world: combat_engine, non-trivial enemies only)."""
    if n <= 0 or not hasattr(character, "soul_runes"):
        return
    g = getattr(character, "rune_growth", None)
    if not isinstance(g, dict):
        g = {}
        character.rune_growth = g
    for i, rid in enumerate(soul(character)):
        if rid and i != CAPSTONE_SLOT and rune(rid):
            g[rid] = g.get(rid, 0) + n


def _grown(rn, rid, character):
    """(effects, procs) of one rune with its living growth on the upside only."""
    eff = dict(rn.get("effects") or {})
    procs_ = [dict(p) for p in (rn.get("procs") or [])]
    _name, bonus = growth_step(character, rid)
    if bonus and not rn.get("capstone"):
        up = set(resonance_data().get("upside", {}).get(rn["family"], []) or rn.get("upside", ()))
        for k in up:
            if k in eff and isinstance(eff[k], (int, float)):
                eff[k] = round(eff[k] * (1 + bonus), 4)      # +4 crit grows to +4.4, not back to 4
        procs_ = [_scale_proc(p, 1 + bonus) for p in procs_]
    return eff, procs_


def _scale(v, m):
    return round(v * m, 4) if isinstance(v, float) else int(round(v * m))


def _scale_proc(p, m):
    """A proc's numbers grown by m: its damage, heal, splash, resource and buff sizes (never its chance)."""
    q = dict(p)
    for k in ("damage_flat", "heal_flat", "smart_heal_pct", "leech_pct"):
        if isinstance(q.get(k), (int, float)):
            q[k] = _scale(q[k], m)
    for k in ("splash_damage", "splash_heal"):
        if isinstance(q.get(k), dict) and "pct" in q[k]:
            q[k] = dict(q[k], pct=round(q[k]["pct"] * m, 4))
    if isinstance(q.get("grant_resource"), dict) and "amount" in q["grant_resource"]:
        q["grant_resource"] = dict(q["grant_resource"], amount=_scale(q["grant_resource"]["amount"], m))
    if isinstance(q.get("apply_effect"), dict) and q["apply_effect"].get("stat_mods"):
        ae = dict(q["apply_effect"])
        ae["stat_mods"] = {k: _scale(v, m) for k, v in ae["stat_mods"].items()}
        q["apply_effect"] = ae
    return q


# ------------------------------------------------------------------ resonances and pacts
def _trio(character):
    return [(rid, rune(rid)) for i, rid in enumerate(soul(character)) if i != CAPSTONE_SLOT and rune(rid)]


def resonances(character):
    """[(key, definition, scale)] of the resonances the three runes wake: a role one and any named trio. Scale is the
    trio's lowest rank over 3."""
    trio = _trio(character)
    if len(trio) != 3:
        return []
    d = resonance_data()
    # a raid's rank four (tools/build_raid_crafting.py) wakes a resonance at full, never past it
    scale = min(min(int(rn.get("rank") or 1), 3) for _r, rn in trio) / 3.0
    roles = [rn.get("role") or "any" for _r, rn in trio]
    out = []
    real = [r for r in roles if r != "any"]
    if real and len(set(real)) == 1 and real[0] in d["role"]:
        out.append(("role_" + real[0], d["role"][real[0]], scale))
    elif not real:
        pass
    elif sorted(set(roles)) == ["damage", "healing", "tank"]:
        out.append(("role_balance", d["role"]["balance"], scale))
    fams = {rn["family"] for _r, rn in trio}
    for key, res in d["named"].items():
        if set(res["families"]) == fams:
            out.append((key, res, scale))
    return out


def pact(character):
    """(definition) of the Capstone's pact if the three runes agree with it, else None."""
    cap_id = soul(character)[CAPSTONE_SLOT]
    cap = rune(cap_id)
    trio = _trio(character)
    if not cap or len(trio) != 3:
        return None
    d = resonance_data()["pacts"]
    p = d.get(cap["family"]) or d.get((cap.get("capstone_effect") or {}).get("kind"))
    if not p:
        return None
    if all((rn.get("role") or "any") in (p["role"], "any") for _r, rn in trio) and \
            any((rn.get("role") or "any") == p["role"] for _r, rn in trio):
        return p
    return None


def effects(character):
    """Talent-pool keys from every rune on the soul, grown by kills, plus its resonances and pact."""
    out = {}

    def add(eff, m=1.0):
        for k, v in (eff or {}).items():
            out[k] = out.get(k, 0) + (v * m if isinstance(v, (int, float)) else v)

    for rid in soul(character):
        rn = rune(rid)
        if rn:
            add(_grown(rn, rid, character)[0])
    for _key, res, scale in resonances(character):
        add(res.get("effects"), scale)
    p = pact(character)
    if p:
        add(p.get("effects"))
    return out


def procs(character):
    """[(key suffix, name, proc)] for every proc on the soul: the runes' (grown), then the resonances'."""
    out = []
    for i, rid in enumerate(soul(character)):
        rn = rune(rid)
        if not rn:
            continue
        for j, p in enumerate(_grown(rn, rid, character)[1]):
            out.append((f"soul{i}_{j}", rn["name"], p))
    for key, res, scale in resonances(character):
        for j, p in enumerate(res.get("procs") or []):
            out.append((f"res_{key}_{j}", res["name"], _scale_proc(p, scale) if scale < 1 else p))
    return out


def capstone(who):
    """The Capstone's effect dict, or None."""
    who = _owner(who)
    if who is None or not hasattr(who, "soul_runes"):
        return None
    rn = rune(soul(who)[CAPSTONE_SLOT])
    return rn.get("capstone_effect") if rn else None


def _happens(cap, rng=None):
    return (rng or random).random() < cap.get("chance", 1.0)


# ------------------------------------------------------------------ Capstones at the point they act
def landing_school(attacker, school, rng=None):
    """The school a hit LANDS as, after the attacker's conversion or Chaos Capstone. The ability's
    own school (talents, bonuses) is never touched; this is only what resistance sees."""
    cap = capstone(attacker) if attacker is not None else None
    if not cap or school is None:
        return school
    kind = cap.get("kind")
    if kind == "chaos":
        return (rng or random).choice(ELEMENTS) if _happens(cap, rng) else school
    if kind != "convert":
        return school
    if isinstance(school, (list, tuple)):
        return type(school)(landing_school(attacker, s, rng) for s in school)
    src = cap.get("from")
    physical = school == "physical"
    matches = (src == "both") or (src == "physical" and physical) or (src == "magic" and not physical)
    if matches and school != cap["to"] and _happens(cap, rng):
        return cap["to"]
    return school


def gamble(caster, amount, rng=None):
    """The Gambler: a damage roll from the Capstone's range. Mostly under normal, sometimes the
    jackpot; a little under normal on average (Kyle's call). Damage only."""
    cap = capstone(caster)
    if not cap or cap.get("kind") != "gamble" or amount <= 0:
        return amount
    r = rng or random
    if r.random() < cap["jackpot"]:
        mult = r.uniform(cap["jackpot_low"], cap["jackpot_high"])
    else:
        mult = r.uniform(cap["low"], cap["high"])
    return max(1, int(amount * mult))


def gamble_mean(cap):
    if not cap or cap.get("kind") != "gamble":
        return 1.0
    j = cap["jackpot"]
    return (1 - j) * (cap["low"] + cap["high"]) / 2 + j * (cap["jackpot_low"] + cap["jackpot_high"]) / 2


def echo(caster, rng=None):
    """The Echo: does this crit land a second, uncritted time?"""
    cap = capstone(caster)
    return bool(cap and cap.get("kind") == "echo" and _happens(cap, rng))


def heal_to_hot(caster, rng=None):
    """(turns, multiplier) when Renewal turns this direct heal into a HoT, else None."""
    cap = capstone(caster)
    if cap and cap.get("kind") == "heal_to_hot" and _happens(cap, rng):
        return cap.get("turns", 3), cap.get("mult", 1.25)
    return None


def hot_now(caster, rng=None):
    """Surge: the multiplier when this HoT lands all at once, else None."""
    cap = capstone(caster)
    if cap and cap.get("kind") == "hot_to_heal" and _happens(cap, rng):
        return cap.get("mult", 0.85)
    return None


def dot_now(caster, rng=None):
    """Detonation: the multiplier when this DoT hits all at once, else None."""
    cap = capstone(caster)
    if cap and cap.get("kind") == "dot_to_hit" and _happens(cap, rng):
        return cap.get("mult", 0.9)
    return None


def shape_over_time(caster, duration, per_turn):
    """Condensing and Lingering on a DoT or HoT being applied: -> (duration, per_turn).

    Condensing: half the turns (rounded up), and the total grows by its share.
    Lingering: more turns, each tick a quarter softer, so it does more in all but slower."""
    fx = effects(_owner(caster)) if hasattr(_owner(caster), "soul_runes") else {}
    total = duration * per_turn
    cond = fx.get("rune_condense", 0)
    if cond:
        duration = max(1, (duration + 1) // 2)
        per_turn = max(1, int(round(total * (1 + cond) / duration)))
    linger = fx.get("rune_linger", 0)
    if linger:
        duration = max(1, int(round(duration * (1 + linger))))
        per_turn = max(1, int(round(per_turn * 0.75)))
    return duration, per_turn


# ------------------------------------------------------------------ imprinting
def can_imprint(character, slot, rune_id):
    """-> (ok, reason)."""
    rn = rune(rune_id)
    if rn is None:
        return False, "That isn't a rune."
    if not 0 <= slot < SLOTS:
        return False, "No such slot."
    if rn["capstone"] != (slot == CAPSTONE_SLOT):
        return False, ("Capstone runes go in the Capstone slot." if rn["capstone"]
                       else "Only a Capstone rune goes in the Capstone slot.")
    if getattr(character, "level", 1) < rn["level"]:
        return False, f"{character.name} needs to be level {rn['level']} for that rune."
    for i, other in enumerate(soul(character)):
        o = rune(other)
        if i != slot and o and o["family"] == rn["family"]:
            return False, f"{character.name} already carries a rune of that kind."
    return True, ""


def imprint(player, character, slot, rune_id):
    """Imprint a rune from the player's bags on a soul. The rune it replaces is destroyed (Rafa's
    default, the gem rule: changing a build costs materials). -> (ok, message)."""
    ok, why = can_imprint(character, slot, rune_id)
    if not ok:
        return False, why
    if player.get_material_quantity(rune_id) < 1:
        return False, "You don't have that rune."
    player.consume_material(rune_id, 1)
    s = soul(character)
    old = rune(s[slot])
    s[slot] = rune_id
    refresh(character)
    msg = f"{rune(rune_id)['name']} is imprinted on {character.name}'s soul."
    if old:
        msg += f" {old['name']} is gone."
    return True, msg


def refresh(character):
    fn = getattr(character, "_recalculate_derived_stats", None)
    if fn:
        fn()
