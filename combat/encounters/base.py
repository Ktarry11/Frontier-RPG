"""
The building blocks every encounter script shares (combat/encounters/__init__.py).

A script gets its engine and its monster, reads monster._heroic for heroic numbers (NORMAL / HEROIC class dicts), and
uses these helpers rather than reaching into the engine:

    say(text)                      the combat log
    v(key)                         this mode's number
    summon(name, count, role, hp)  adds, sized as a share of the boss's health, tagged with a role the script reads
    remove(ally, turns, label)     take a party member out of the fight: no turns, can't be targeted, healed or hit;
                                   optional damage each turn while out, and freed early once the party has dealt
                                   enough damage to the boss
    effect_on(target, ...)         a status effect on anyone (marks, buffs on the boss, stacks)
    set_damage(power)              power x T(L), the heavy-hit size (combat/windup.set_damage)
    hp()                           the boss's health fraction

Counting: self.turns is the boss's own turns (monster_turn calls on it); phases are crossings of hp() lines.
"""
import json
from functools import lru_cache
from pathlib import Path

from combat.status_effects import StatusEffect, EffectType

ROOT = Path(__file__).resolve().parent.parent.parent
REMOVED = "removed_from_fight"


@lru_cache(maxsize=1)
def _boss_dungeons():
    from world.zone_classification import DUNGEONS
    try:
        enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))
        cre = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    except (OSError, ValueError):
        return {}
    names, out = set(DUNGEONS), {}

    def walk(node, key):
        if isinstance(node, dict):
            nm = node.get("name") or key
            if isinstance(node.get("creatures"), dict) and nm in names:
                for c in node["creatures"]:
                    if (cre.get(c) or {}).get("is_boss"):
                        out.setdefault(c, nm)
            for k, v in node.items():
                walk(v, k)
    walk(enc, None)
    return out


def boss_dungeon(name):
    return _boss_dungeons().get(name)


def is_removed(c):
    return hasattr(c, "get_status_stat_mod") and (c.get_status_stat_mod(REMOVED) or 0) > 0



_PUNISH = None


def normal_punish(level):
    """How hard a normal-mode mechanic lands at this level (data/balance/encounter_normal.json). Ignoring mechanics
    on normal should cost: careless about 80% from level 20, 70% at 40, 60-70% at 50 (Kyle, 30 Nov 2026)."""
    global _PUNISH
    if _PUNISH is None:
        import json
        try:
            import os
            path = os.path.join(os.path.dirname(__file__), "..", "..", "data", "balance", "encounter_normal.json")
            _PUNISH = json.load(open(path, encoding="utf-8"))["punish_by_level"]
        except (OSError, ValueError, KeyError):
            _PUNISH = [[0, 1.0]]
    mult = 1.0
    for lv, m in _PUNISH:
        if level >= lv:
            mult = m
    return mult

class Encounter:
    NORMAL = {}
    HEROIC = {}
    #: Kit abilities this script performs itself (its signature is named after them). attach() takes them out of the
    #: boss's own rotation, so the mechanic happens once, the scripted way, warned and answerable, instead of twice:
    #: Lord Cobrahn's kit already cast Serpent Form and Poison Cloud as plain hits, and the script cast them again.
    OWNS = ()

    def __init__(self, engine, monster):
        self.engine = engine
        self.boss = monster
        self.heroic = bool(getattr(monster, "_heroic", False))
        self.turns = 0
        self.phase = 1
        self.removed = {}          # ally -> {"label", "free_at", "on_return"}

    def claim_kit(self):
        """Take the kit abilities this script OWNS out of the boss's rotation (attach() runs it before start())."""
        if not self.OWNS:
            return
        kit = list(getattr(self.boss, "abilities", []))
        keep = [ab for ab in kit if getattr(ab, "name", None) not in self.OWNS]
        # THE BASIC ATTACK STAYS (5 Dec 2026, Kyle's Mutanus wipe). A monster's first ability is its basic attack
        # (Monster.choose_action), and 13 scripts own their boss's first ability (Mutanus's Devour, Ghamoo-ra's
        # Trample...). Taking it out left a cooldown ability in the basic's seat, so whenever that was cooling down the
        # boss had nothing to use and "hesitated", most of its turns. A plain hit of the same size stays instead.
        if kit and keep and getattr(kit[0], "name", None) in self.OWNS:
            import copy
            basic = copy.copy(kit[0])
            basic.name = "Attack"
            basic.kind = "damage"
            basic.cooldown = 0
            for attr, none in (("rider", None), ("hp_below", None), ("summon", None), ("mechanics", None)):
                if hasattr(basic, attr):
                    setattr(basic, attr, none)
            basic.is_aoe = False
            basic.turns_remaining = 0
            basic.mana_cost = 0
            keep = [basic] + keep
        if keep:
            self.boss.abilities = keep

    def scale_kit(self):
        """kit_health / kit_damage in NORMAL/HEROIC: scale the boss's own health and kit damage for this fight (a twin
        carries half a boss each; a kit heavy on area damage the calibrator under-counts comes down). Run by attach()
        before start()."""
        h, d = self.v("kit_health"), self.v("kit_damage")
        if h and abs(h - 1.0) > 1e-9:
            whole = self.boss.current_health >= self.boss.max_health
            self.boss.max_health = max(1, int(self.boss.max_health * h))
            # a fight that lengthens a boss has to fill it up too, or it starts nearly dead (23 Dec 2026, the raids)
            self.boss.current_health = self.boss.max_health if whole else min(self.boss.current_health,
                                                                              self.boss.max_health)
        if d and abs(d - 1.0) > 1e-9:
            self.effect_on(self.boss, "enc_kit_scale", "Fight Tuning", 999,
                           stat_mods={"damage_dealt_pct": (d - 1.0) * 100}, kind="buff")

    # ---------------------------------------------------------------- hooks (override)
    def start(self):
        pass

    def boss_turn(self):
        """The boss's turn, after self.turns has counted it. True if the script used the turn."""
        return False

    def on_ability(self, actor, ability, target, ok):
        pass

    def tick(self, actor):
        """After every turn, anyone's."""

    def not_over(self):
        """Every enemy is down. Put the boss back on its feet and return True if the fight goes on."""
        return False

    # ---------------------------------------------------------------- two places at once
    def put(self, who, place):
        """Put somebody (either side) in another place for a while: they can only hit, and be hit by, what's in there with
        them. Heals and shields still reach. place=None brings them back."""
        who._enc_place = place
        self.engine._places = any(getattr(c, "_enc_place", None) for c in self.engine.combatants)

    # ---------------------------------------------------------------- one choice in the middle of a fight
    def ask(self, title, text, pool, then, best=None):
        """Have the player pick one of `pool`. The combat screen puts the names up and the fight waits; with no screen
        (the sims) it's `best`, or anyone."""
        import random
        pool = [p for p in pool if p.is_alive()]
        if not pool:
            return
        if not getattr(self.engine, "asks_player", False):
            then(best if best in pool else random.choice(pool))
            return
        self.engine.encounter_choice = {"title": title, "text": text, "options": pool, "then": then}

    # ---------------------------------------------------------------- what's coming, in order
    def track(self, title=None, steps=(), at=0, bad=()):
        """A row of marks under the enemies: `steps` in order, the one at `at` lit, the ones in `bad` red. No title
        takes it down."""
        self.engine.encounter_track = {"title": title, "steps": list(steps), "at": at, "bad": set(bad)} if title else None

    def say_next(self, key, *lines):
        """One of several ways of saying the same thing, taken in turn, for something that happens all through a fight. (Kyle, 27 Dec 2026: "my boys have repeated the same line 6 times now lol")"""
        turn = self.__dict__.setdefault("_said", {})
        n = turn.get(key, 0)
        turn[key] = n + 1
        self.say(lines[0] if n == 0 else lines[1 + (n - 1) % (len(lines) - 1)] if len(lines) > 1 else lines[0])

    def scene(self, name=None):
        """What the fight's being fought in front of, from here on (tools/raid_scenes.py paints them). None is wherever it really is."""
        self.engine.backdrop = name

    def end(self, victory):
        pass

    def hint(self, out):
        pass

    # ---------------------------------------------------------------- engine plumbing (call super)
    def monster_turn(self, monster):
        if monster is not self.boss or not self.boss.is_alive():
            return False
        self.turns += 1
        return bool(self.boss_turn())

    def after_turn(self, actor):
        for ally, info in list(self.removed.items()):
            if not ally.is_alive():
                self.removed.pop(ally, None)
                continue
            still = is_removed(ally)
            if still and info.get("free_at") is not None and self.boss.current_health <= info["free_at"]:
                self._strip(ally, info["eid"])
                still = False
                self.say(info.get("freed", f"{ally.name} is free!"))
            if not still:
                self.removed.pop(ally, None)
                cb = info.get("on_return")
                if cb:
                    cb(ally)
        self.tick(actor)

    # ---------------------------------------------------------------- helpers
    def v(self, key):
        table = self.HEROIC if self.heroic else self.NORMAL
        return table.get(key, self.NORMAL.get(key))

    def say(self, text):
        self._atlas(text)
        self.engine.combat_log.append(text)

    # ---------------------------------------------------------------- the Dungeon Atlas (world/atlas.py)
    #: the names this script's mechanics go by in the Atlas; OWNS unless a script lists more
    ATLAS_NAMES = ()
    #: a rule's name in the Atlas (BossRule); by default its class name, spaced out
    ATLAS_NAME = None

    #: the Atlas text for a hand-written script: (name, template) or (name, template, {"when": key}). Templates are
    #: filled from this script's own numbers, so they can't drift: {dmg:key} set damage of v(key) (the fight's own
    #: formula, normal punishment included), {v:key} the raw value, {pct:key} a fraction as a percent, {pctp:key} a
    #: percent value, {turns:key} "n turns", {hp:key} v(key) of the boss's health, {boss} its name. "when": the
    #: entry only shows when v(key) is set (a heroic-only twist reads 0 on normal).
    ATLAS = ()

    def atlas_names(self):
        names = tuple(self.ATLAS_NAMES) or tuple(getattr(self, "OWNS", ()) or ())
        return names + tuple(e[0] for e in self.ATLAS if e[0] not in names)

    def atlas_aliases(self):
        """{text the script shows: the Atlas names it means}, for a mechanic whose lines don't carry its own name. One
        line can show two entries at once (a heroic twist riding on the normal mechanic), so each text keeps a list."""
        out = {}
        for e in self.ATLAS:
            for a in (e[2] if len(e) > 2 else {}).get("seen", ()):
                out.setdefault(a, []).append(e[0])
        return out

    def atlas_entries(self):
        import re
        out = []
        for entry in self.ATLAS:
            name, tmpl = entry[0], entry[1]
            opt = entry[2] if len(entry) > 2 else {}
            if opt.get("when") and not self.v(opt["when"]):
                continue

            def fill(m):
                kind, key = m.group(1), m.group(2)
                try:
                    val = float(key)                       # a number written straight into the script
                except ValueError:
                    val = self.v(key)
                if kind == "dmg":
                    return f"{int(round(self.set_damage(val))):,}"
                if kind == "v":
                    return f"{val:,}" if isinstance(val, (int, float)) and not isinstance(val, bool) else str(val)
                if kind == "pct":
                    return f"{int(round(abs(val) * 100))}%"
                if kind == "pctp":
                    return f"{int(round(abs(val)))}%"
                if kind == "turns":
                    return f"{int(val)} turn" + ("" if int(val) == 1 else "s")
                if kind == "hp":
                    return f"{int(self.boss.max_health * val):,}"
                return m.group(0)
            text = re.sub(r"\{(dmg|v|pct|pctp|turns|hp):([\w.]+)\}", fill, tmpl).replace("{boss}", self.boss.name)
            out.append((name, text))
        return out

    def atlas_rule_name(self):
        if self.ATLAS_NAME:
            return self.ATLAS_NAME
        import re
        words = re.sub(r"(?<!^)(?=[A-Z])", " ", type(self).__name__).split()
        small = {"Of", "For", "The", "A", "To", "In", "On"}
        return " ".join(w.lower() if i and w in small else w for i, w in enumerate(words))

    def _atlas(self, text):
        """Something this script did just showed itself (a line, a warning, an effect, a cast). A rule counts as seen
        the first time it acts; a boss's mechanic the first time something it does carries the mechanic's name."""
        try:
            from world import atlas
            text = str(text or "")
            if isinstance(self, BossRule):
                if self.active and not getattr(self, "_atlas_rule_seen", False):
                    self._atlas_rule_seen = True
                    run = atlas.run_of_boss(getattr(self.boss, "name", ""))
                    if run:
                        atlas.record().note_rule(run, self.atlas_rule_name())
                return
            low = text.lower()
            seen = self.__dict__.setdefault("_atlas_seen", set())
            for n in self.atlas_names():
                if n not in seen and n.lower() in low:
                    seen.add(n)
                    atlas.on_mechanic(self.engine, self.boss, n)
            for frag, names in self.atlas_aliases().items():
                if frag.lower() not in low:
                    continue
                for n in names:
                    if n not in seen:
                        seen.add(n)
                        atlas.on_mechanic(self.engine, self.boss, n)
        except Exception:
            pass

    def hp(self, who=None):
        m = who or self.boss
        return m.current_health / max(1, m.max_health)

    def allies(self):
        """Party members in the fight right now (not removed), living."""
        return [a for a in self.engine.living_allies() if a in getattr(self.engine, "allies", [])]

    def set_damage(self, power):
        from combat.windup import set_damage
        if not self.heroic:
            power *= normal_punish(getattr(self.boss, "level", 1))
        return set_damage(self.boss, power)

    def hit(self, ally, amount, school="physical"):
        if ally is None:
            return 0
        before = ally.current_health
        ally.take_damage(int(amount), school, attacker=self.boss)
        dealt = int(before - max(0, ally.current_health))
        if not ally.is_alive():
            self.say(f"{ally.name} has fallen!")
        return dealt

    def effect_on(self, target, eid, name, duration, stat_mods=None, kind="debuff", potency=0, school="physical",
                  dispel=None, is_stun=False, absorb=0):
        if target is None:                               # everybody went down to something else this turn
            return None
        self._atlas(name)
        etype = {"debuff": EffectType.DEBUFF, "buff": EffectType.BUFF, "dot": EffectType.DOT}[kind]
        old = self.effect(target, eid)
        if old is not None:
            self._strip(target, eid)
        e = StatusEffect(effect_id=eid, name=name, effect_type=etype, duration=int(duration), potency=int(potency),
                         damage_school=school, stat_mods=dict(stat_mods or {}), dispel_type=dispel,
                         source_name=self.boss.name, is_stun=is_stun, absorb=int(absorb),
                         # TURN-BASED, always: a buff or debuff left at the default gets a 30-minute real-time
                         # duration (the raid-buff convention) and never counts down in a fight - the first
                         # Hivemind Screech silenced a priest for good
                         real_time_seconds=None)
        target.apply_status_effect(e)
        return self.effect(target, eid)

    @staticmethod
    def effect(target, eid):
        return next((e for e in getattr(target, "active_effects", []) or [] if getattr(e, "effect_id", None) == eid),
                    None)

    @staticmethod
    def _strip(target, eid):
        for e in list(getattr(target, "active_effects", []) or []):
            if getattr(e, "effect_id", None) == eid:
                if hasattr(target, "_discard_effect"):
                    target._discard_effect(e)
                else:
                    target.active_effects.remove(e)

    def remove(self, ally, turns, label, eid, dot=0, school="physical", free_damage=None, freed=None,
               on_return=None):
        """Take `ally` out of the fight for `turns` of their turns. free_damage: the party frees them early by
        dealing that much damage to the boss."""
        self._atlas(label)
        self.effect_on(ally, eid, label, turns, stat_mods={REMOVED: 1}, is_stun=True)
        if dot:
            self.effect_on(ally, eid + "_dot", label, turns, kind="dot", potency=dot, school=school)
        free_at = None if free_damage is None else self.boss.current_health - int(free_damage)
        self.removed[ally] = {"eid": eid, "free_at": free_at, "freed": freed, "on_return": on_return}
        aggro = getattr(self.engine, "_aggro", {})
        for enemy, target in list(aggro.items()):
            if target is ally:
                aggro.pop(enemy, None)

    def summon(self, creature, count=1, role=None, hp=0.1, level=None, damage=1.0, row=None):
        """Bring `count` adds into the fight. hp: each add's health as a share of the boss's max health."""
        self._atlas(creature)
        from entities.monster import Monster
        cm = getattr(Monster, "_creature_manager", None)
        if cm is None:
            from world.creature_manager import CreatureManager
            cm = Monster._creature_manager = CreatureManager()
        made = []
        for _ in range(count):
            try:
                m = cm.spawn_creature(creature, level=level or self.boss.level)
            except Exception:                                       # noqa: BLE001
                m = None
            if m is None:
                continue
            m.is_boss = False
            m._heroic = self.heroic
            m.spawn_zone = getattr(self.boss, "spawn_zone", None)
            m.location_type = getattr(self.boss, "location_type", None)
            m.max_health = m.current_health = max(1, int(self.boss.max_health * hp))
            m._difficulty_health = None
            m._enc_role = role
            m._enc_owner = self
            if damage != 1.0:
                self.effect_on(m, "enc_add_damage", "Add", 999, stat_mods={"damage_dealt_pct": (damage - 1.0) * 100},
                               kind="buff")
            if row:
                m.row = row
            made.append(m)
        if made:
            self.engine.summon_enemies(self.boss, made)
        return made

    def kit_adds(self, *names):
        """Living enemies the boss's OWN kit summoned (its "Lads, Over Here", "Call the Shamans"), by creature name.
        A script that hangs a mechanic on these doesn't summon a second set of its own."""
        return [e for e in self.engine.living_enemies() if e is not self.boss and getattr(e, "name", None) in names
                and getattr(e, "_enc_owner", None) is None]          # a script's own summon isn't the kit's

    def adds(self, role=None):
        return [e for e in self.engine.living_enemies()
                if getattr(e, "_enc_owner", None) is self and (role is None or getattr(e, "_enc_role", None) == role)]

    def clear_adds(self, note=None):
        for e in self.adds():
            e.current_health = 0
        if note:
            self.say(note)

    def every(self, n, first=None):
        """True on the boss turns this cycle fires: first, first+n, first+2n..."""
        first = n if first is None else first
        return self.turns >= first and (self.turns - first) % max(1, n) == 0

    def crossed(self, line, key):
        """True once, the first time the boss's health is at or under `line` (a fraction)."""
        flag = f"_crossed_{key}"
        if not getattr(self, flag, False) and self.hp() <= line:
            setattr(self, flag, True)
            return True
        return False

    def windup_lands(self, key):
        """A gathered cast (held in self.<key>) lands this turn if it wasn't interrupted. Pair with gather()."""
        held = getattr(self, key, None)
        return held

    def pick(self, pool=None, exclude=()):
        import random
        pool = [a for a in (pool or self.allies()) if a not in exclude]
        return random.choice(pool) if pool else None

    # ---------------------------------------------------------------- interruptible casts
    def gather(self, name, window=2, interruptible=True, **data):
        """Start a cast the party can see coming (foresight shows it). With interruptible, any stun, silence or kick
        breaks it (combat/windup.py). Land it with gathered() on a later boss turn."""
        self._atlas(name)
        self.boss._windup = dict(data, name=name, window=int(window), kind="windup" if interruptible else "cast",
                                 script=True, owner=id(self))
        how = "Interrupt it!" if interruptible else "Get ready!"
        self.say(f"{self.boss.name} begins {name}! {how}")

    def gathered(self):
        """The held cast if it's ready to land this turn (and clears it); None if there's none, it was interrupted,
        or the party's window hasn't passed yet (the boss fights on meanwhile)."""
        held = getattr(self.boss, "_windup", None)
        if not held or not held.get("script"):
            return None
        if held.get("owner", id(self)) != id(self):         # another script's cast (a rule and a boss both gathering)
            return None
        if held.get("window", 0) > 0:
            return None
        self.boss._windup = None
        return held

    def casting(self):
        held = getattr(self.boss, "_windup", None)
        return held if held and held.get("script") else None


    # ---------------------------------------------------------------- batch 2 helpers
    def hit_all(self, power, school="physical", braced_halves=False, pool=None):
        """Set damage on every party member in the fight (or `pool`). braced_halves: a shield or defensive halves it."""
        total = 0
        for a in (pool if pool is not None else self.allies()):
            amt = self.set_damage(power)
            if braced_halves and braced(a):
                amt //= 2
            total += self.hit(a, amt, school)
        return total

    def stack_on(self, target, eid, label, cap, turns, power=0.0, school="physical", dispel=None, stat=None,
                 per_stat=0, kind=None):
        """One more stack of a stacking effect (up to `cap`): a dot of power x stacks, and/or a stat mod of per_stat x
        stacks. Returns the stack count."""
        e = self.effect(target, eid)
        stacks = min(cap, (getattr(e, "_stacks", 0) if e is not None else 0) + 1)
        mods = {stat: per_stat * stacks} if stat else None
        new = self.effect_on(target, eid, f"{label} x{stacks}", turns, stat_mods=mods,
                             kind=kind or ("dot" if power else "debuff"), potency=self.set_damage(power * stacks)
                             if power else 0, school=school, dispel=dispel)
        if new is not None:
            new._stacks = stacks
        return stacks

    def fixate(self, enemy, ally):
        """Point `enemy` at `ally` (a big threat spike and a sticky target). A taunt pulls it back off."""
        table = self.engine.threat_tables.setdefault(enemy, {})
        top = max(table.values(), default=0)
        table[ally] = top * 3 + 10000
        self.engine._aggro[enemy] = ally

    # ---------------------------------------------------------------- telegraphs (encounter rollout, 29 Nov 2026)
    def telegraph(self, key, target, turns, text):
        """Mark something that lands in `turns` boss turns, aimed at `target` (or None for everyone). Shown on the
        warning line with its countdown and the "! n" tag on the target's card. Count it down with tele_due()."""
        self._atlas(text)
        tele = self.__dict__.setdefault("_tele", {})
        tele[key] = {"target": target, "left": int(turns), "text": text}
        warn(self.engine, key, text, int(turns), target)

    def tele_due(self, key):
        """Call once per boss turn. Counts the telegraph down; returns its entry the turn it lands (and clears it),
        else None. The entry's target may have died or been removed meanwhile: check before hitting."""
        tele = self.__dict__.get("_tele", {})
        t = tele.get(key)
        if not t:
            return None
        t["left"] -= 1
        if t["left"] <= 0:
            tele.pop(key, None)
            unwarn(self.engine, key)
            return t
        warn(self.engine, key, t["text"], t["left"], t["target"])
        return None

    def tele_cancel(self, key, note=None):
        if self.__dict__.get("_tele", {}).pop(key, None) is not None:
            unwarn(self.engine, key)
            if note:
                self.say(note)

    def telegraphed(self, key):
        return self.__dict__.get("_tele", {}).get(key)


class BossRule(Encounter):
    """A dungeon rule that runs only in that dungeon's boss fights, on the boss's turns. SKIP: bosses it leaves alone
    (one whose own script already does the rule's job). ONLY: when set, the only bosses it runs for (Kyle, 17 Dec 2026:
    a teaching rule reaches "about 25-30% of the fights max? I do want variety")."""
    SKIP = ()
    ONLY = ()

    def __init__(self, engine, monster):
        super().__init__(engine, monster)
        self.boss = next((e for e in engine.enemies if getattr(e, "is_boss", False)), None) or monster
        name = getattr(self.boss, "name", "")
        self.active = (bool(getattr(self.boss, "is_boss", False)) and name not in self.SKIP
                       and (not self.ONLY or name in self.ONLY))

    def monster_turn(self, monster):
        return super().monster_turn(monster) if self.active else False

    def after_turn(self, actor):
        if self.active:
            super().after_turn(actor)

    def due_next(self, n, first=None):
        """True on the boss turn just before every(n, first) fires: the turn to warn."""
        first = n if first is None else first
        t = self.turns + 1
        return t >= first and (t - first) % max(1, n) == 0


# -------------------------------------------------------------------- what an ability is, for scripts that care
OFFENSIVE = {"damage", "spell_damage", "spell_dot", "dot", "ranged_damage", "damage_and_heal",
             "damage_and_restore_mana", "debuff", "stun"}


def is_offensive(ability):
    return ability is not None and getattr(ability, "effect_type", "") in OFFENSIVE


def is_spell(ability):
    """Paid in mana: what a silence stops and a reflecting shield sends back."""
    return getattr(getattr(ability, "resource_type", None), "value", None) == "mana"


def is_interrupt(ability):
    mods = getattr(ability, "stat_mods", None) or {}
    return bool(getattr(ability, "is_stun", False) or mods.get("silenced") or mods.get("hit_chance_spell", 0) <= -50)


def is_taunt(ability):
    return bool((getattr(ability, "stat_mods", None) or {}).get("taunt"))


def tank_of(engine):
    """The party's tank: whoever a boss is on, or whoever's in a tank posture."""
    from combat.tank_stance import posture_threat_pct
    living = [a for a in getattr(engine, "allies", []) if a.is_alive()]
    for a in living:
        if posture_threat_pct(a):
            return a
    # nobody in a tank posture (a warrior who never took Defensive Stance): a sim's declared tank, then whoever the
    # boss is actually on, as this always said. Without it a stance-less tank read as "no tank", and Gnash swallowed
    # the warrior holding him (qa_endgame).
    for a in living:
        if getattr(a, "_sim_role", None) == "tank":
            return a
    top = getattr(engine, "highest_threat_target", None)
    if top:
        for e in getattr(engine, "enemies", []) or []:
            if e.is_alive() and getattr(e, "is_boss", False):
                t = top(e)
                if t is not None and t.is_alive():
                    return t
    return None


def healer_of(engine, pool=None):
    """The party's healer: whoever carries the most healing abilities (at least two), or None. The game has no role
    field; a sim character's _sim_role wins when set."""
    pool = [a for a in (pool if pool is not None else getattr(engine, "allies", [])) if a.is_alive()]
    for a in pool:
        if getattr(a, "_sim_role", None) == "healer":
            return a
    best, n_best = None, 1
    for a in pool:
        n = sum(1 for ab in (getattr(a, "abilities", None) or [])
                if getattr(ab, "effect_type", "") in ("heal", "hot", "heal_over_time", "group_heal"))
        if n > n_best:
            best, n_best = a, n
    return best


# -------------------------------------------------------------------- warnings the combat screen shows
def warn(engine, key, text, turns=None, target=None, quiet=False):
    """Put a warning on the combat screen (ui/screens/combat_screen.py draws engine.encounter_warnings): what's coming,
    who it's aimed at and how many turns are left. Cleared with unwarn(). quiet: a standing state that already shows as
    a chip on the enemy (Heavy Gravity, Hardened Shell), so it stays off the warning line."""
    w = getattr(engine, "encounter_warnings", None)
    if w is None:
        w = engine.encounter_warnings = {}
    w[key] = {"text": text, "turns": turns, "target": target, "quiet": quiet}


def unwarn(engine, key):
    w = getattr(engine, "encounter_warnings", None) or {}
    w.pop(key, None)


def is_defensive(ability):
    """A defensive cooldown or a shield: Shield Wall, Evasion, Barkskin, Power Word: Shield, Ice Barrier and the rest.
    The answer a mechanic asks for when it says 'brace' (Kyle, 29 Nov 2026: no generic Defend button as the answer)."""
    if ability is None or isinstance(ability, str):
        return False
    if getattr(ability, "effect_type", "") in ("absorb", "shield"):
        return True
    if getattr(ability, "absorb_pct_max_health", 0) or getattr(ability, "absorb", 0):
        return True
    mods = getattr(ability, "stat_mods", None) or {}
    return (mods.get("damage_taken_pct", 0) < 0 or mods.get("physical_damage_taken_pct", 0) < 0
            or mods.get("magic_damage_taken_pct", 0) < 0 or mods.get("dodge", 0) >= 20 or mods.get("parry", 0) >= 20
            or mods.get("cc_immune", 0) > 0 or mods.get("immune", 0) > 0)


def shielded(ally):
    """Carrying an absorb shield right now."""
    return any(getattr(e, "absorb", 0) > 0 for e in getattr(ally, "active_effects", []) or [])


#: A short defensive buff braces even when it doesn't cut damage taken directly: every tank class braces with its own
#: tools (17 Dec 2026, Kyle: "since we dont have just ONE tank in the game..."). Only the warrior's Shield Wall and a
#: few others cut damage taken; Holy Shield, Brace, Stoneguard and Blanket of Stars raise block, Divine Shield and
#: Bolstered Form raise armour, Last Stand raises health, and the scripts used to ignore all of them, so most tank
#: classes couldn't answer a warned blow at all. Thresholds sit at those cooldowns' size; long stances and auras
#: (over BRACE_TURNS) don't count, or a tank would be braced forever by standing in a stance; that limit applies to
#: every rule here, not only the new ones.
BRACE_MODS = {"block": 20, "parry": 20, "armor_pct": 20, "armor": 150, "magic_resistance": 50,
              "max_health_pct": 0.2, "block_value_pct": 0.3}
BRACE_TURNS = 6


def braced(ally):
    """Under a defensive cooldown or a shield right now."""
    if shielded(ally):
        return True
    for e in getattr(ally, "active_effects", []) or []:
        # a brace is a moment, not a stance: an effect that started longer than BRACE_TURNS never counts (Vigilance,
        # Shrouded Stars and Boon of the Turtle used to brace whoever carried them for the whole fight)
        started = getattr(e, "initial_duration", None) or getattr(e, "duration", 0) or 0
        if not 0 < started <= BRACE_TURNS:
            continue
        mods = getattr(e, "stat_mods", None) or {}
        if (mods.get("damage_taken_pct", 0) < 0 or mods.get("physical_damage_taken_pct", 0) < 0
                or mods.get("magic_damage_taken_pct", 0) < 0 or mods.get("dodge", 0) >= 20):
            return True
        if getattr(e, "effect_type", None) == EffectType.BUFF and any(mods.get(k, 0) >= v for k, v in BRACE_MODS.items()):
            return True
    return False
