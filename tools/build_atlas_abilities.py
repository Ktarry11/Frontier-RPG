#!/usr/bin/env python3
"""Exact ability text for the Dungeon Atlas (world/atlas.py, docs/dungeon_atlas_design.md).

    SDL_VIDEODRIVER=dummy python3 tools/build_atlas_abilities.py

Kyle, 30 Nov 2026: "abilities need to be exact damage. Look at WoWhead, it's not like 'hits for roughly' like no,
'curse that deals x shadow damage per turn. Lasts y turns'", and the Atlas "won't say how to counter it".

For every dungeon boss, on normal (at the boss's own level) and on heroic (level 60, heroic spawn), this sets up the
real fight: the spawn with its dungeon ramp and heroic scaling, a party of five (so the enemy tempo is the one a full
group meets: against five, a lone boss acts 2.5 times as often and each hit is that much smaller), and the encounter
scripts attached (so the kit cuts and the claimed abilities are what they are in play). Then it reads the numbers off:

  kit abilities    (authored amount + the boss's flat power) x its outgoing-damage multiplier, the same arithmetic as
                   MonsterAbility.use; an ability that hits the whole party takes its AoE cut
  script mechanics a pattern-built boss (combat/encounters/patterns.py) describes each M line with its own numbers;
                   a hand-written script describes itself with atlas_entries()
  dungeon rules    atlas_entries() on the rule

Writes data/atlas/abilities.json: {boss: {"normal": [{name, text}], "heroic": [...]}, "_rules": {run: {diff: [...]}}}.
Numbers are before the target's armour and resistance, like a tooltip. Monster hits have no random roll, so each is a
single number.
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

OUT = ROOT / "data" / "atlas" / "abilities.json"
PARTY = (("tank", "warrior_protection"), ("healer", "priest_holy"), ("dps", "rogue_combat"),
         ("dps", "mage_fire"), ("dps", "paladin_retribution"))     # no pets: a plain party of five



_IRREGULAR = {"man": "men", "woman": "women", "colossus": "colossi", "wolf": "wolves", "elf": "elves", "dwarf": "dwarves",
              "child": "children", "mouse": "mice", "goose": "geese", "louse": "lice", "ox": "oxen", "foot": "feet",
              "tooth": "teeth", "thief": "thieves", "self": "selves", "wife": "wives", "knife": "knives", "leaf": "leaves",
              "sheep": "sheep", "deer": "deer", "fish": "fish", "moose": "moose", "swine": "swine", "kin": "kin"}


def _plural_word(w):
    low = w.lower()
    for one, many in _IRREGULAR.items():
        if low == one or low.endswith("-" + one) or (len(one) > 3 and low.endswith(one)):
            out = w[:len(w) - len(one)] + many
            return out[0].upper() + out[1:] if w[0].isupper() else out
    if low.endswith("man") and not low.endswith(("shaman", "human", "talisman", "caiman", "ottoman")):
        return w[:-3] + "men"                          # Watchman, Footman, Swordsman
    if low.endswith(("s", "sh", "ch", "x", "z")):
        return w + "es"
    if low.endswith("y") and low[-2:-1] not in "aeiou":
        return w[:-1] + "ies"
    return w + "s"


def plural(name):
    """'Splinter of the Eighth' -> 'Splinters of the Eighth', 'Molten Thane' -> 'Molten Thanes'."""
    for cut in (" of ", ", "):
        if cut in name:
            head, tail = name.split(cut, 1)
            return plural(head) + cut + tail
    words = name.split(" ")
    words[-1] = _plural_word(words[-1])
    return " ".join(words)


def some(count, name):
    """'a Rime Colossus', '3 Splinters of the Eighth': player text, so never '3 Splinter'."""
    if count == 1:
        return ("an " if name[:1].lower() in "aeiou" else "a ") + name if not name.startswith("The ") else name
    return f"{count} {plural(name)}"

def quiet():
    return contextlib.redirect_stdout(io.StringIO())


def n(x):
    return f"{int(round(x)):,}"


def school(s):
    return str(getattr(s, "value", s) or "physical").replace("_", " ").title()


STAT = {"attack_power": "attack power", "armor": "armour", "agility": "agility", "intellect": "intellect",
        "magic_resistance": "magic resistance", "spell_power": "spell power", "haste": "haste",
        "dodge_rating": "dodge rating", "healing_power": "healing power", "stamina": "stamina",
        "strength": "strength", "hit_rating": "hit rating", "attack_speed": "attack speed", "mp5": "mana per 5",
        "spirit": "spirit", "defense_rating": "defense rating", "crit_chance_physical": "physical critical chance",
        "crit_chance_spell": "spell critical chance"}
#: percent keys, and the fraction ones (damage_taken_pct is a fraction: 0.15 = 15%)
PCT = {"physical_damage_taken_pct": "physical damage taken", "magic_damage_taken_pct": "magic damage taken",
       "healing_taken_pct": "healing taken", "damage_dealt_pct": "damage dealt", "healing_done_pct": "healing done"}
FRAC = {"damage_taken_pct": "damage taken"}


def stat_phrase(mods):
    """'increases attack power by 37 and armour by 52' / 'reduces healing taken by 30%'. Consecutive changes the same
    way share their verb ("reduces attack power by 60 and spell power by 40")."""
    parts, last = [], None
    for k, v in (mods or {}).items():
        if not v or k in ("silenced", "forced_front", "forced_back"):
            continue
        if k in FRAC:
            amt, label, unit = v * 100, FRAC[k], "%"
        elif k in PCT:
            amt, label, unit = v, PCT[k], "%"
        elif k.endswith("_pct"):
            amt, label, unit = v, k[:-4].replace("_", " "), "%"
        else:
            amt, label, unit = v, STAT.get(k, k.replace("_", " ")), ""
        word = "increases" if amt > 0 else "reduces"
        parts.append((f"{word} " if word != last else "") + f"{label} by {n(abs(amt))}{unit}")
        last = word
    return " and ".join(parts)


def turns(d):
    d = int(d or 0)
    return f"{d} turn" + ("" if d == 1 else "s")


def tag(dispel):
    return f"{str(dispel).title()}. " if dispel else ""


# ====================================================================== kit abilities
def kit_text(foe, ab):
    """WoWhead-style text for one MonsterAbility, with this boss's real numbers in this fight."""
    mult = getattr(foe, "damage_output_multiplier", 1.0)
    # an everyday swing (cooldown 0) under enemy tempo is split once more (MonsterAbility.use, 5 Dec 2026)
    tempo = max(1.0, getattr(foe, "_tempo", 1.0))
    if not ab.cooldown and tempo > 1.0:
        import math
        mult /= math.ceil(tempo)
    power = getattr(foe, "ability_power_bonus", 0)
    aoe = getattr(ab, "is_aoe", False)
    who = "every party member" if aoe else "one party member"
    out = []
    kind = ab.kind
    if kind == "damage":
        amt = max(0, int((ab.amount + power) * mult))
        if aoe:
            amt = int(amt * ab.AOE_DAMAGE_MULTIPLIER)
        out.append(f"Deals {n(amt)} {school(ab.school)} damage to {who}.")
        if ab.lifesteal:
            out.append(f"Heals {foe.name} for {n(ab.lifesteal * 100)}% of the damage dealt.")
    elif kind == "dot":
        amt = max(0, int(ab.amount * mult))
        if aoe:
            amt = max(1, int(amt * ab.AOE_DAMAGE_MULTIPLIER))
        out.append(f"{tag(ab.dispel_type)}Deals {n(amt)} {school(ab.school)} damage to {who} every turn for "
                   f"{turns(ab.duration)}.")
    elif kind == "heal":
        amt = int((ab.amount + power) / max(1.0, getattr(foe, "_tempo", 1.0)))
        out.append(f"Heals {foe.name} for {n(amt)}." if ab.self_only else f"Heals an ally for {n(amt)}.")
    elif kind == "buff":
        ph = stat_phrase(ab.stat_mods)
        bits = []
        if ph:
            bits.append(f"{ph[0].upper() + ph[1:]} for {turns(ab.duration)}.")
        if ab.absorb:
            bits.append(f"Absorbs {n(ab.absorb)} damage.")
        out.append(" ".join(bits) or f"Lasts {turns(ab.duration)}.")
        if not ab.self_only:
            out[-1] = out[-1].replace("Increases", "Increases an ally's", 1)
    elif kind == "debuff":
        ph = stat_phrase(ab.stat_mods)
        out.append(f"{tag(ab.dispel_type)}{(ph[0].upper() + ph[1:]) if ph else 'Weakens'} for {who} for "
                   f"{turns(ab.duration)}.")
    elif kind == "summon":
        s = ab.summon or {}
        cnt, cap = s.get("count", 1), s.get("max_alive")
        out.append(f"Summons {some(cnt, s.get('name', 'ally'))}" + (f", up to {cap} at once." if cap else "."))
    if ab.is_stun and kind != "debuff":
        out.append("Stuns the target for 1 turn.")
    r = ab.rider or {}
    if r:
        ph = stat_phrase(r.get("stat_mods"))
        whom = foe.name if r.get("effect") == "buff" else "the target"
        if r.get("is_stun"):
            out.append(f"Stuns {whom} for {turns(r.get('duration', 1))}.")
        if ph:
            out.append(f"Also {ph.replace('increases', 'increases ' + whom + chr(39) + 's', 1).replace('reduces', 'reduces ' + whom + chr(39) + 's', 1)} for {turns(r.get('duration'))}.")
        if r.get("absorb"):
            out.append(f"Shields {foe.name} for {n(r['absorb'])} damage.")
        m = r.get("mechanics") or {}
        if m.get("reflect_pct"):
            what = (school(m.get("reflect_school")).lower() + " ") if m.get("reflect_school") else ""
            melee = " melee" if m.get("reflect_melee_only") else ""
            out.append(f"Reflects {m['reflect_pct']}% of {what}{melee.strip() + ' ' if melee else ''}damage back at "
                       f"the attacker.".replace("  ", " "))
        if m.get("death_prevent_uses") or m.get("death_prevent_pct"):
            uses = int(m.get("death_prevent_uses", 1) or 1)
            out.append(f"{foe.name} survives the next killing blow" + (f", {uses} times" if uses > 1 else "") + ".")
        if m.get("damage_to_shield_pct"):
            out.append(f"Turns {m['damage_to_shield_pct']}% of {school(m.get('damage_to_shield_school')).lower()} "
                       f"damage taken into a shield.")
        if m.get("damage_to_heal_pct"):
            out.append(f"Turns {m['damage_to_heal_pct']}% of {school(m.get('damage_to_heal_school')).lower()} "
                       f"damage taken into healing.")
        if m.get("on_low_health_pct"):
            out.append(f"Below {m['on_low_health_pct']}% health, protects itself.")
        if m.get("dot_immune"):
            out.append("Immune to damage over time.")
    if ab.hp_below:
        out.append(f"Used below {n(ab.hp_below * 100)}% health.")
    if ab.cooldown >= 50:
        out.append("Once per fight.")
    elif ab.cooldown:
        out.append(f"Cooldown: {turns(ab.cooldown)}.")
    return " ".join(out)


# ====================================================================== pattern mechanics (combat/encounters/patterns.py)
AT = {"busiest": "whoever has done the most damage since the last time", "tank": "the tank", "other": "a party member other than the tank", "lowest": "the most wounded party member",
      "healer": "the healer", "back": "a party member in the back row"}


def pattern_text(enc, m):
    p = lambda k, d=None: enc.p(m, k, d)          # noqa: E731
    sd = lambda x: enc.set_damage(x)               # noqa: E731
    k = m.kind
    # doom and absorb hit as shadow unless the script says otherwise (patterns.py), everything else as physical
    sc = school(m.kw.get("school", "shadow" if k in ("doom", "absorb") else "physical"))
    t = []
    if k == "blow":
        t.append(f"Marks {AT.get(m.kw.get('at', 'tank'), 'a party member')} and strikes {turns(p('turns', 1))} later "
                 f"for {n(sd(p('power')))} {sc} damage.")
        if p("splash", 0):
            t.append(f"Others in that row take {n(sd(p('splash')))} {sc} damage.")
        if p("open", 0):
            t.append(f"The target takes {n(p('open') * 100)}% more damage for 3 turns.")
        if m.kw.get("stun"):
            t.append("Stuns the target for 1 turn.")
        if p("spill", 0):
            t.append(f"If the target isn't braced, {n(p('spill') * 100)}% of the damage carries to everyone else in "
                     f"their row.")
    elif k == "slow":
        c = p("count", 1)
        who = AT.get(m.kw.get("at", "healer")) if c <= 1 else f"{c} party members"
        t.append(f"{tag(m.kw.get('dispel', 'curse'))}Slows {who}: Haste reduced by {n(p('power', 40))} for "
                 f"{turns(p('turns', 4))}." + (f" Deals {n(sd(p('dot')))} {sc} damage to them each turn." if p("dot", 0) else ""))
    elif k == "doom":
        t.append(f"{tag(m.kw.get('dispel', 'magic'))}Dooms {AT.get(m.kw.get('at', 'other'))}. After "
                 f"{turns(p('turns', 3))} it deals {n(sd(p('power', 0.8)))} {sc} damage to them, and "
                 f"{n(p('spill', 0.4) * 100)}% of that to everyone else in their row. Halved if they're braced.")
    elif k == "vuln":
        t.append(f"Each use adds a stack to the tank: {n(p('per', 0.1) * 100)}% more damage taken per stack. At "
                 f"{p('cap', 4)} stacks it strikes the tank for {n(sd(p('power', 1.0)))} {sc} damage, "
                 f"{n(p('spill', 0.5) * 100)}% of which carries to the rest of the front row. At "
                 f"{p('cap', 4) - 1} stacks, a shield or defensive cast on the tank by someone else removes them all.")
    elif k == "absorb":
        t.append(f"Seals a party member other than the tank or healer inside a healing absorb worth "
                 f"{n(p('fill', 0.25) * 100)}% of their health. They can't act until healing fills it. If it isn't "
                 f"filled within {turns(p('turns', 4))}, {n(p('burst', 0.6) * 100)}% of what's left strikes the whole "
                 f"party as {sc} damage.")
    elif k == "row":
        which = f"the {m.kw['row']} row" if m.kw.get("row") else "one row"
        t.append(f"Marks {which} and strikes it {turns(p('turns', 2))} later, dealing {n(sd(p('power')))} {sc} damage "
                 f"to each party member in it.")
        if p("stun", 0):
            t.append("Anyone in it who isn't braced or shielded is stunned for 1 turn.")
        if p("roots", 0):
            t.append(f"One person in it who isn't braced or shielded is held for {turns(p('roots'))} (Magic).")
    elif k == "soak":
        t.append(f"After {turns(p('turns', 2))}, deals {n(sd(p('power')))} {sc} damage shared evenly across the party.")
    elif k == "steal":
        t.append(f"Marks {AT.get(m.kw.get('at', 'other'), 'a party member')}. {turns(p('turns', 2))} later it takes their "
                 f"next turn and uses it itself. Someone who's braced keeps their turn.")
    elif k == "company":
        t.append(f"Fights beside {' and '.join(m.kw['creatures'])}. Once one of them falls, any still standing after "
                 f"{turns(p('grace', 3))} recovers {n(p('mend', 0.3) * 100)}% of its health and deals "
                 f"{n(p('per', 30))}% more damage for each one that's dead.")
    elif k == "cast":
        eff, w = m.kw.get("effect", "aoe"), turns(p("window", 2))
        if eff == "aoe":
            t.append(f"Casts for {w}, then deals {n(sd(p('power')))} {sc} damage to every party member.")
        elif eff == "hit":
            t.append(f"Casts at {AT.get(m.kw.get('at'), 'a party member')} for {w}, then deals {n(sd(p('power')))} {sc} damage.")
        elif eff == "heal":
            t.append(f"Casts for {w}, then heals {enc.boss.name} for {n(enc.boss.max_health * p('power'))}.")
        elif eff == "silence":
            t.append(f"Casts for {w}, then silences every spellcaster in the party for {turns(p('turns', 2))}.")
        elif eff == "rewind":
            t.append(f"Casts for {w}, then returns to the health it had {turns(p('turns', 3))} earlier.")
        elif eff == "sleep":
            t.append(f"Casts for {w}, then puts {p('count', 2)} party members to sleep for {turns(p('turns', 1))}.")
        elif eff == "mana":
            t.append(f"Casts for {w}, then drains {n(p('power') * 100)}% of every spellcaster's mana.")
        if p("shield", 0):
            t.append(f"Shields {enc.boss.name} for {n(enc.boss.max_health * p('shield'))} while casting.")
    elif k == "stack":
        stat = m.kw.get("stat")
        lab = "Bleed. " if m.kw.get("cure") == "bleed" else tag(m.kw.get("dispel"))
        if stat:
            ph = stat_phrase({stat: p("per", 0)})
            t.append(f"{lab}Stacks on {AT.get(m.kw.get('at', 'tank'))}: each stack {ph}, up to {p('cap', 4)} stacks. "
                     f"Lasts {turns(p('lasts', 8))}.")
        else:
            t.append(f"{lab}Stacks on {AT.get(m.kw.get('at', 'tank'))}: deals {n(sd(p('power', 0)))} {sc} damage every "
                     f"turn per stack, up to {p('cap', 4)} stacks. Lasts {turns(p('lasts', 8))}.")
    elif k == "remove":
        need = int(enc.boss.max_health * p("free", 0.06))
        dot = p("dot", 0)
        t.append(f"Takes {AT.get(m.kw.get('at', 'other'))} out of the fight for {turns(p('turns', 2))}, or until "
                 f"{enc.boss.name} takes {n(need)} damage." + (f" Deals {n(sd(dot))} {sc} damage to them every turn "
                                                                f"while held." if dot else ""))
    elif k == "hold":
        c = p("count", 1)
        t.append(f"Magic. Stuns {c} party member{'s' if c > 1 else ''} for {turns(p('turns', 1))}.")
        if p("power", 0):
            t.append(f"Deals {n(sd(p('power')))} {sc} damage to that row.")
    elif k == "adds":
        what = " or ".join(m.kw["creatures"])
        if m.kw.get("guard"):
            t.append(f"Each {what} alive reduces the damage {enc.boss.name} takes by {n(abs(p('guard')) * 100)}%.")
        else:
            t.append(f"Each {what} alive increases the damage {enc.boss.name} deals by {n(p('per', 10))}%.")
    elif k == "wall":
        ph = stat_phrase({m.kw.get("stat", "damage_taken_pct"): p("power")})
        t.append(f"{ph[0].upper() + ph[1:]} for {turns(p('turns', 2))}.")
        if m.kw.get("thorns"):
            t.append("Every attack that lands on it while it holds hurts the attacker.")
    elif k == "ramp":
        t.append(f"Damage dealt increases by {n(p('per', 6))}% every turn, up to {n(p('per', 6) * p('cap', 6))}%.")
    elif k == "timer":
        t.append(f"After {turns(p('after', 14))}, damage dealt increases by {n(p('per', 10))}% every turn, up to "
                 f"{p('cap', 8)} times.")
    elif k == "summon":
        t.append(f"Summons {some(p('count', 2), m.kw['creature'])}.")
    elif k == "drain":
        t.append(f"Deals {n(sd(p('power')))} {sc} damage to {AT.get(m.kw.get('at', 'lowest'))} and heals "
                 f"{enc.boss.name} for the damage dealt.")
    elif k == "reflect":
        t.append(f"For {turns(p('turns', 2))}, every offensive spell cast at {enc.boss.name} deals "
                 f"{n(sd(p('power', 0.15)))} Arcane damage back to its caster.")
    elif k == "fixate":
        t.append(f"Sends every {' and '.join(m.kw['creatures'])} after the healer.")
    elif k == "spread":
        t.append(f"{tag(m.kw.get('dispel', 'magic'))}Deals {n(sd(p('power', 0.04)))} {sc} damage every turn. Each "
                 f"turn it moves to another party member.")
    if p("punish", 0) and k in ("blow", "row", "cast", "doom", "vuln", "absorb"):
        who = enc.boss.name[0].lower() + enc.boss.name[1:] if enc.boss.name.startswith("The ") else enc.boss.name
        t.append(f"Each time it lands unanswered, {who} deals {n(p('punish'))}% more damage for the rest of the fight.")
    text = " ".join(t)
    if sc == "Physical" and k in ("blow", "row", "soak", "drain") and getattr(enc, "RAID_BOSS", False):
        text += " Ignores armor."
    said = getattr(enc, "PHASE_SAYS", {}).get(m.phase)      # a boss whose phases aren't health lines says when for itself
    if said:
        text = f"{said}: " + text
    elif m.phase == 2 and enc.PHASES:
        text = f"From {n(enc.PHASES[0] * 100)}% health: " + text
    elif m.phase == 3 and len(enc.PHASES) > 1:
        text = f"From {n(enc.PHASES[1] * 100)}% health: " + text
    return text


# ====================================================================== the fights
def setup(cm, gen, boss, level, heroic):
    import sim_endgame as E
    import sim_viability as V
    from combat.combat_engine import CombatEngine
    from entities.party import Party
    with quiet():
        chars = [V.make(s, r, level, "fresh", gen) for r, s in PARTY]
    for i, c in enumerate(chars):
        c.name = f"{c.name}#{i}"
    from world import mythic
    was = mythic.active
    foe = E.spawn(cm, boss, level, heroic in (True, "mythic"))
    if heroic in ("uncharted", "untamed", "unbound"):
        foe._raid_tier = heroic
    if heroic == "mythic":                              # its numbers and its new ability, with no affix on top (they change every market day)
        from world.difficulty import apply_health
        foe._mythic = ()
        apply_health(foe)
        mythic.active = lambda *a, **k: True
    party = Party(chars[0])
    for c in chars[1:]:
        party.members.append(c)
    from world import atlas
    real = atlas.on_boss_fight
    atlas.on_boss_fight = lambda *a, **k: None          # building the book mustn't write in it
    try:
        with quiet():
            eng = CombatEngine(chars[0], foe, party=party, enemies=[foe])
    finally:
        atlas.on_boss_fight = real
        mythic.active = was
    return eng, foe


def describe(eng, foe):
    from combat.encounters.patterns import Patterned
    out, rules = [], []
    for ab in foe.abilities:
        out.append({"name": ab.name, "text": kit_text(foe, ab)})
    for s in getattr(eng, "_encounters", []) or []:
        if getattr(s, "boss", None) is not foe:
            continue
        from combat.encounters.base import BossRule
        from combat.encounters import RULES
        from combat.encounters.unmapped import UnmappedRule
        if isinstance(s, UnmappedRule):               # the affixes: they're the day's, not the boss's
            continue
        # a dungeon's rule, however it's written (the Lapidary's, the Founders' Deep's, the Broodspiral's and the
        # Gravity Foundry's are plain Encounters, and were filed as their first boss's abilities until 17 Dec 2026)
        if isinstance(s, BossRule) or type(s) in set(RULES.values()):
            if getattr(s, "active", True) and hasattr(s, "atlas_entries"):
                rules += [{"name": nm, "text": tx} for nm, tx in s.atlas_entries()]
            continue
        if isinstance(s, Patterned):
            for m in s.MECHS:
                if s.live(m) or m.phase > 1:
                    if m.heroic and not s.heroic:
                        continue
                    out.append({"name": m.name, "text": pattern_text(s, m)})
            # a patterned boss can carry hand-written rows too (Nadd Kell's ledger)
            if getattr(s, "ATLAS", None):
                out += [{"name": nm, "text": tx} for nm, tx in s.atlas_entries()]
        elif hasattr(s, "atlas_entries"):
            out += [{"name": nm, "text": tx} for nm, tx in s.atlas_entries()]
    # a name the script and the kit share is the script's (the script owns it): keep the last one
    seen, uniq = {}, []
    for e in out:
        seen[e["name"]] = e
    for e in out:
        if seen.get(e["name"]) is e and e not in uniq:
            uniq.append(e)
    return uniq, rules


def main():
    import json as _j
    from entities.loot_generator import LootGenerator
    from world.creature_manager import CreatureManager
    from world import atlas
    with quiet():
        cm, gen = CreatureManager(), LootGenerator()
    cre = _j.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    book = {"_rules": {}}
    bosses = [(d["run"], b) for d in atlas.book() for b in d["bosses"] + d.get("mythic", [])]
    mythic = {b for d in atlas.catalogue() if d.get("mythic") for b in d["bosses"] + d["mythic"]}
    wings = {b for d in atlas.catalogue() for b in d.get("mythic", [])}
    raids = {b for d in atlas.raid_runs() for b in d["bosses"]}
    bad = []
    for run, boss in bosses:
        lv = (cre.get(boss) or {}).get("level_range") or [60, 60]
        entry = {}
        for diff, level, heroic in (("normal", lv[-1], False), ("heroic", 60, True), ("mythic", 60, "mythic"), *((t, lv[-1], t) for t in atlas.RAID_TIERS)):
            if (heroic in (True, "mythic") and boss in raids) or (heroic in atlas.RAID_TIERS and boss not in raids):
                continue
            if boss not in raids and ((diff == "mythic" and boss not in mythic) or (diff != "mythic" and boss in wings)):
                continue
            try:
                eng, foe = setup(cm, gen, boss, level, heroic)
                abil, rules = describe(eng, foe)
                entry[diff] = abil
                if rules:
                    # a run with wings has a rule per wing: gather them, don't let the last boss's overwrite the rest
                    have = book["_rules"].setdefault(run, {}).setdefault(diff, [])
                    have += [r for r in rules if r["name"] not in {h["name"] for h in have}]
            except Exception as exc:                       # noqa: BLE001
                bad.append(f"{boss} ({diff}): {type(exc).__name__}: {exc}")
                entry[diff] = []
        book[boss] = entry
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(book, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"  {len(bosses)} bosses written to {OUT.relative_to(ROOT)}")
    for b in bad:
        print("  !", b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
