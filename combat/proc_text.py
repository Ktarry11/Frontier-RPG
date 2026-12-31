"""A proc's tooltip line with the numbers it really delivers.

Flat proc payloads (damage_flat, heal_flat, smart_heal) are multiplied by the world curve at the WEARER'S level
(combat/status_effects.py, 15 Nov 2026), but the item's "describe" text was written with the base number - an
Arcanite Dragonling Core said "160 fire damage" and scorched for ~460 at 60. This puts the real number in.
"""
import re

_FLAT_KEYS = ("damage_flat", "heal_flat")

# ---- WHAT A PROC DOES, WRITTEN FROM THE PROC (31 Dec 2026)
# Every trinket, set and weapon used to have its own hand-written line: "Your critical strikes have a 16% chance to file a report: 275 Attack Power
# for 3 turns." Kyle: "would a soft fleshy human say this". Now they're all said one way, with every number: "Your critical strikes have a 16% chance
# to give you +275 Attack Power for 3 turns."
_WHEN = {"on_weapon_swing": "Your attacks have", "on_crit": "Your critical strikes have", "on_damage_cast": "Your damaging spells have",
         "on_heal_cast": "Your heals have", "on_cast": "Your spells and abilities have", "on_damage_or_heal_cast": "Your damaging and healing spells have",
         "on_damage_taken": "When you're hit, you have", "on_block": "When you block, you have", "on_dodge": "When you dodge, you have",
         "on_parry": "When you parry, you have", "on_avoid": "When you dodge or parry, you have", "on_kill": "Killing an enemy has"}
#: the triggers that happen because an enemy did something to you: "the enemy" is whoever hit you
_AT_YOU = ("on_damage_taken", "on_block", "on_dodge", "on_parry", "on_avoid")
_KNOWN = {"trigger", "chance", "icd", "describe", "apply_effect", "power", "damage_flat", "school", "ability_filter", "splash_damage", "grant_resource", "splash_heal",
          "extra_attack", "leech_pct", "heal_flat", "crit_only", "smart_heal_pct", "reset_cooldown", "shield_pct", "power_coef", "volley", "require_form", "heal_power_coef",
          "refund_cost_pct", "name", "ticks_only", "school_filter"}
_KNOWN_EFFECT = {"effect_id", "name", "effect_type", "duration", "on_target", "stat_mods", "potency", "damage_school", "power_coef", "absorb_pct_max_health", "on_healed",
                 "heal_total", "heal_power_coef", "power", "max_stacks", "on_pets", "is_stun", "stacks", "real_time_seconds", "source_name"}


def _pct(v):
    v = abs(v)
    return f"{round(v * 100 if v < 1 else v, 1):g}%"


def _turns(n):
    return f"{int(n)} turn{'s' if int(n) != 1 else ''}"


def _join(parts):
    parts = [p for p in parts if p]
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1] if parts else ""


def _gains(stats):
    """"+275 Attack Power and 6% more damage": what a good effect gives."""
    from entities.power_scale import RATING_KEYS, item_stat_label
    out = []
    for k, v in stats.items():
        less, more = {"damage_taken_pct": "less damage taken", "physical_damage_taken_pct": "less physical damage taken"}.get(k), {
            "armor_pct": "more armor", "damage_dealt_pct": "more damage", "healing_done_pct": "more healing", "retaliation": "more Retaliation damage",
            "armor_penetration_pct": "armor ignored"}.get(k)
        if less or more:
            out.append(f"{_pct(v)} {less or more}")
        elif k in RATING_KEYS:
            out.append(f"+{v:g} {item_stat_label(k)}")
        else:
            out.append(f"+{v:,} {({'haste': 'Haste Rating', 'mp5': 'Mana per turn', 'hp5': 'Health per turn', 'crit': 'Crit Rating', 'crit_rating': 'Crit Rating'}).get(k, k.replace('_', ' ').title())}")
    return out


def _harms(stats):
    """"deals 8% less damage and loses 500 armor": what a bad one does to an enemy."""
    out = []
    for k, v in stats.items():
        out.append({"damage_dealt_pct": f"deal {_pct(v)} less damage", "damage_taken_pct": f"take {_pct(v)} more damage", "haste": f"lose {abs(v):g} Haste Rating",
                    "haste_rating": f"lose {abs(v):g} Haste Rating", "armor": f"lose {abs(int(v)):,} armor"}.get(k, f"lose {abs(v):g} {k.replace('_', ' ').title()}"))
    return _join(out)


_SKILLS = {}


def _skill(aid):
    if not _SKILLS:
        import json
        from pathlib import Path
        for f in (Path(__file__).resolve().parent.parent / "data" / "abilities").glob("*.json"):
            def walk(o):
                if isinstance(o, dict):
                    if o.get("ability_id") and o.get("name"):
                        _SKILLS[o["ability_id"]] = o["name"]
                    for v in o.values():
                        walk(v)
                elif isinstance(o, list):
                    for v in o:
                        walk(v)
            walk(json.loads(f.read_text(encoding="utf-8")))
    return _SKILLS.get(aid)


def _effect_does(e, foe, name="attack power"):
    """One applied effect as "give you ..." / "make the enemy ...". """
    kind, stats, t = e.get("effect_type"), e.get("stat_mods") or {}, _turns(e.get("duration", 1))
    if kind in ("dot", "hot"):
        total = int(e.get("potency") or 0) * int(e.get("duration", 1)) if kind == "dot" or not e.get("heal_power_coef") else int(e.get("heal_total") or 0)
        coef = e.get("power_coef") if kind == "dot" else e.get("heal_power_coef")
        of = ("your attack power" if e.get("power") == "attack" else "your spell power") if kind == "dot" else "your healing power"
        much = " plus ".join(x for x in (f"{total:,}" if total else "", f"{round(coef * 100):g}% of {of}" if coef else "") if x)
        if kind == "dot":
            return f"deal {str(e.get('damage_school') or 'physical').capitalize()} damage to {foe} over {t} equal to {much}" if coef else \
                f"deal {much} {str(e.get('damage_school') or 'physical').capitalize()} damage to {foe} over {t}"
        who = "the ally you healed" if e.get("on_healed") else "you"
        return f"heal {who} over {t} for {much}"
    if e.get("is_stun"):
        return f"stun {foe} for {t}"
    if e.get("on_target"):
        return f"make {foe} {_harms(stats)} for {t}"
    who = "your pets" if e.get("on_pets") else "the ally you healed" if e.get("on_healed") else "you"
    ward = f"a shield that absorbs {_pct(e['absorb_pct_max_health'])} of {'their' if who != 'you' else 'your'} maximum health" if e.get("absorb_pct_max_health") else ""
    got = _join([*_gains(stats), ward])
    return f"give {who} {got} for {t}" + (f", stacking up to {e['max_stacks']} times" if (e.get("max_stacks") or 1) > 1 else "") if got else ""


def plain(proc):
    """The proc in one plain sentence made from its own numbers, or None when it has a part this doesn't know how to say."""
    trig = proc.get("trigger")
    extra = {k for k in proc if k not in _KNOWN and not str(k).startswith("_")}
    effects = proc.get("apply_effect") or []
    effects = effects if isinstance(effects, list) else [effects]
    if trig not in _WHEN or extra or any(set(e) - _KNOWN_EFFECT for e in effects):
        return None
    foe = "the enemy who hit you" if trig == "on_damage_taken" else "the attacker" if trig in _AT_YOU else "the enemy"
    lead = _WHEN[trig]
    if proc.get("crit_only"):
        lead = "Your spell critical strikes have"
    if proc.get("ticks_only"):
        lead = f"Each tick of your {'heals' if 'heal' in trig else 'damage'} over time has"
    if proc.get("school_filter"):
        x = proc["school_filter"]
        x = _join([x] if isinstance(x, str) else list(x))
        lead = f"Your {x} critical strikes have" if trig == "on_crit" else f"Your {x} spells have"
    if proc.get("ability_filter"):
        ids = proc["ability_filter"]
        names = [n for n in dict.fromkeys(_skill(a) for a in ([ids] if isinstance(ids, str) else ids)) if n]
        if not names:
            return None
        lead = f"{_join(names)} ha{'ve' if len(names) > 1 else 's'}"
    does, school = [], str(proc.get("school") or "physical").capitalize()
    if proc.get("extra_attack"):
        does.append("attack again at once")
    if proc.get("damage_flat"):
        v = proc.get("volley")
        does.append(f"fire {v['bolts'][0]} or {v['bolts'][1]} more {v['name']}s for {int(proc['damage_flat'])} {school} damage each. Every one that crits fires another, up to {v['most']}, "
                    f"and each is {_pct(v.get('fade', 0))} weaker than the last" if v else f"deal {int(proc['damage_flat'])} {school} damage to {foe}")
    if proc.get("splash_damage"):
        x = proc["splash_damage"] if isinstance(proc["splash_damage"], dict) else {"pct": proc["splash_damage"]}
        n = x.get("max_targets", 3)
        does.append(f"hit up to {n} other enem{'ies' if n != 1 else 'y'} for {_pct(x.get('pct', 0))} of the damage" + (f" as {str(x['school']).capitalize()} damage" if x.get("school") not in (None, "same") else ""))
    if proc.get("heal_flat"):
        does.append(f"heal you for {int(proc['heal_flat'])}")
    if proc.get("leech_pct"):
        x = proc["leech_pct"]
        if isinstance(x, dict):
            return None
        does.append(f"heal you for {_pct(x)} of the damage")
    if proc.get("smart_heal_pct"):
        does.append(f"heal your most wounded ally for {proc['smart_heal_pct']:g}% of the {'damage' if trig in ('on_damage_cast', 'on_crit', 'on_weapon_swing') else 'amount healed'}")
    if proc.get("splash_heal"):
        x = proc["splash_heal"] if isinstance(proc["splash_heal"], dict) else {"pct": proc["splash_heal"]}
        n = x.get("max_targets", 3)
        does.append(f"heal {'the ' if x.get('lowest') else 'up to '}{n} other all{'ies' if n != 1 else 'y'} for {_pct(x.get('pct', 0))} of the amount")
    if proc.get("grant_resource"):
        x = proc["grant_resource"]
        res = str(x.get("resource", "mana"))
        does.append(f"restore {_pct(x['pct_max'])} of your maximum {res}" if x.get("pct_max") else f"give you {x.get('amount')} {res.capitalize()}")
    if proc.get("shield_pct"):
        x = proc["shield_pct"] if isinstance(proc["shield_pct"], dict) else {"pct": proc["shield_pct"]}
        does.append(f"give you a shield that absorbs {_pct(x['pct'])} of the {'damage you took' if trig in _AT_YOU else 'amount healed' if 'heal' in trig else 'damage you dealt'} for {_turns(x.get('duration', 3))}")
    if proc.get("refund_cost_pct"):
        does.append(f"refund {_pct(proc['refund_cost_pct'])} of what the ability cost")
    if proc.get("reset_cooldown"):
        x = proc["reset_cooldown"] if isinstance(proc["reset_cooldown"], dict) else {"ability": proc["reset_cooldown"]}
        ids = x.get("abilities") or x.get("ability") or []
        names = [n for n in (_skill(a) for a in ([ids] if isinstance(ids, str) else ids)) if n]
        what = "all your cooldowns" if x.get("all") else f"the cooldown{'s' if len(names) > 1 else ''} of {_join(names)}"
        if not names and not x.get("all"):
            return None
        does.append(f"reduce {what} by {_turns(x['turns'])}" if x.get("turns") else f"reset {what}")
    # two buffs with the same length are one: "give you +34 Haste Rating and a shield that absorbs 5% of your maximum health for 3 turns"
    merged = []
    for e in effects:
        prior = next((m for m in merged if m.get("effect_type") == e.get("effect_type") and e.get("effect_type") in ("buff", "debuff") and all(
            m.get(k) == e.get(k) for k in ("duration", "on_target", "on_healed", "on_pets", "max_stacks", "is_stun"))), None)
        if prior is not None and not (prior.get("absorb_pct_max_health") and e.get("absorb_pct_max_health")):
            prior["stat_mods"] = {**(prior.get("stat_mods") or {}), **(e.get("stat_mods") or {})}
            prior["absorb_pct_max_health"] = prior.get("absorb_pct_max_health") or e.get("absorb_pct_max_health")
        else:
            merged.append(dict(e))
    does += [_effect_does(e, foe) for e in merged]
    does = [d for d in does if d]
    if not does:
        return None
    # "the enemy" once is enough: after that it's "them"
    said, seen = [], False
    for d in does:
        if seen:
            d = d.replace("to " + foe, "to them").replace("make " + foe, "make them").replace("stun " + foe, "stun them")
        seen = seen or foe in d
        said.append(d)
    if trig in _AT_YOU and not (proc.get("ability_filter") or proc.get("ticks_only")):
        said = [re.sub(r"^give you ", "gain ", d).replace("heal you for", "heal for").replace("heal you over", "heal over") for d in said]
    chance = proc.get("chance", 100)
    odds = f"{chance:g}%"
    an = "an" if odds.startswith(("8", "11%", "18%")) else "a"
    if proc.get("require_form"):
        lead = "While shapeshifted, " + lead[0].lower() + lead[1:]
    if chance >= 100:
        if trig == "on_kill":
            verbs = {"give": "gives", "heal": "heals", "deal": "deals", "restore": "restores", "attack": "lets you attack", "hit": "hits", "make": "makes", "reduce": "reduces", "reset": "resets"}
            return "Killing an enemy " + _join([verbs.get(d.split(" ", 1)[0], d.split(" ", 1)[0]) + " " + d.split(" ", 1)[1] for d in said]) + "."
        return lead + " a 100% chance to " + _join(said) + "."
    return f"{lead} {an} {odds} chance to {_join(said)}."


def describe(proc, level=None, wearer=None):
    """The line as the player reads it: the real flat numbers at their level, the chance as a percentage and the
    internal cooldown (Kyle, 30 Nov 2026: "We also need percentages in the description on the trinket and an internal
    cooldown within them"). Read off the proc itself, so the text can never disagree with what it does."""
    text = (proc or {}).get("describe") or ""
    if not text:
        return text
    text = plain(proc) or text
    if level is not None:
        try:
            from combat.world_curve import world_scale
            ws = world_scale(level)
        except Exception:                                      # noqa: BLE001
            ws = None
        for key in _FLAT_KEYS if ws else ():
            base = proc.get(key)
            if isinstance(base, (int, float)) and base > 0:
                real = int(round(base * ws))
                # and the wearer's own power, when the proc takes some (status_effects.proc_power, 4 Dec 2026)
                if wearer is not None:
                    from combat.status_effects import proc_power
                    real += proc_power(wearer, proc, heal=(key == "heal_flat"))
                if real != int(base):
                    # a number that ends the sentence ("heal for 220.") scales too: only a decimal or a % stops it
                    text = re.sub(rf"(?<![\d.]){int(base)}(?!\d|%|\.\d)", str(real), text, count=1)
    if (proc.get("damage_flat") or proc.get("heal_flat")) and proc.get("power") != "none":
        trig = proc.get("trigger")
        if proc.get("power"):
            kind = proc["power"]
        elif proc.get("damage_flat"):
            kind = "attack" if ((proc.get("school") or "physical") == "physical" or trig == "on_weapon_swing") \
                else "spell"
        else:
            from combat.status_effects import _FIGHTER_TRIGGERS
            kind = "health" if trig in _FIGHTER_TRIGGERS else "healing"
        what = {"spell": "spell power", "attack": "attack power", "healing": "healing power",
                "health": "maximum health", "best": "spell or attack power"}.get(kind, "power")
        if "grows with" not in text.lower():
            text = text.rstrip() + f" Grows with your {what}."
    return with_odds(text, proc)


def with_odds(text, proc):
    """Put the chance and the cooldown into a proc's line: "a chance" becomes "a 10% chance", and "(Once every 5
    turns.)" goes on the end. A line that already says its own percentage chance or cooldown is left to say it."""
    chance, icd = proc.get("chance"), proc.get("icd")
    if isinstance(chance, (int, float)) and 0 < chance < 100 and not re.search(r"\d+% chance", text):
        pct = f"{chance:g}%"
        new = re.sub(r"\ba chance\b", f"a {pct} chance", text, count=1)
        text = new if new != text else text.rstrip(".") + f" ({pct} chance)."
    if isinstance(icd, (int, float)) and icd > 0 and not re.search(r"once every|happen again for", text, re.I):
        text = text.rstrip() + (" (Once every turn.)" if icd == 1 else f" (Once every {icd:g} turns.)")
    return text


def at_rank(proc, rank):
    """A "rank_scale" proc with this many points in it: each field it lists is per point. "stat_mods.<stat>" and plain names are its apply_effect's, and
    "proc.<name>" is the proc's own (30 Dec 2026: six talents were at their full size with one point, and the rest of the points bought nothing)."""
    import copy
    out = copy.deepcopy(proc)
    for field in proc.get("rank_scale") or ():
        holder, _, key = field.rpartition(".")
        spec = out.get("apply_effect") or {}
        box = out if holder == "proc" else spec.get(holder) if holder else spec
        if isinstance(box, dict) and isinstance(box.get(key), (int, float)):
            box[key] = box[key] * rank
    return out


_ONE = re.compile(r"\d+(?:\.\d+)?")


def _ladder_of(texts):
    """The same sentence at each rank, as one: "absorbs 4% ..." and "absorbs 8% ..." are "absorbs 4/8% ..."."""
    if len({_ONE.sub("#", t) for t in texts}) != 1:
        return texts[-1]
    sizes = iter([one[0] if len(set(one)) == 1 else "/".join(one) for one in zip(*(_ONE.findall(t) for t in texts))])
    return _ONE.sub(lambda m: next(sizes), texts[0])


def talent_lines(node, character):
    """What a proc talent does, in numbers, from the proc itself (Kyle, 23 Dec 2026: "Also values. Like what % increase?"): 55 of them said
    "restores some mana" or "heals you", and a three-rank talent that only fires a third of the time at one point didn't say so."""
    proc = getattr(node, "proc", None)
    if not isinstance(proc, dict):
        return []
    ranks, spent = node.max_points or 1, max(1, node.points_spent or 0)
    chance, shown, lead = proc.get("chance", 100), dict(proc), ""
    if ranks > 1 and not proc.get("rank_scale"):
        shown["chance"] = min(100, chance * spent)
        # three ranks of 33% are a sure thing in the game's own rounding, and read as one
        top = 100 if chance * ranks >= 98.5 else chance * ranks
        lead = f"{chance:g}% chance per rank ({top:g}% at {ranks}/{ranks})"
    book = getattr(character, "ability_book", None)
    any_skill = next(iter(book.get_all_abilities()), None) if book is not None else None
    text = any_skill.proc_summary(character, proc=shown) if any_skill is not None else ""
    if proc.get("rank_scale") and any_skill is not None:
        text = _ladder_of([any_skill.proc_summary(character, proc=at_rank(proc, r)) for r in range(1, ranks + 1)])
    if not text or text.split(": ", 1)[-1].startswith("applies "):
        return []                       # "applies Extinction for 3 turns" says less than the talent's own sentence
    if lead:
        text = lead + " " + re.sub(r"^\d+% chance ", "", text[0].lower() + text[1:] if not text[0].isdigit() else text)
    return [text]
