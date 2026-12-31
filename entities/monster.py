"""
Monster class for enemies. Separate from Character - creatures have their own
stat blocks instead of using player classes (a Boar isn't a "Warrior").

TEMPLATES ARE NOW LOADED FROM JSON
----------------------------------
This module used to carry its own hardcoded MONSTER_TEMPLATES dict with 6
entries, while data/creatures/templates.json carried 15 and was loaded by
nothing at all. Monster.__init__ fell back to "beast_basic" for anything it
didn't recognise, so the 9 JSON-only templates - humanoid_ranged,
humanoid_rogue, beast_large, undead_basic, demon_hound, demon_caster,
aquatic_basic, elemental_bruiser, vermin_swarm - silently became boars.
58 of 143 creatures had the wrong stat block AND the wrong moveset, which
is why centaur archers used Gore.

There is now exactly one template table (tools/monster_templates.py ->
templates.json) and an unknown template key is a hard error, not a boar.

ABILITY KITS
------------
Movesets no longer live on the template. Templates are mechanical shapes
("squishy, high INT, has mana"); kits are flavour. That separation is what
lets a Scarlet Crusade chaplain and a Burning Blade cultist share the
humanoid_caster stat block while casting completely different spells - the
Scarlet get Holy Smite and Holy Light, the cultists keep Shadow Bolt and
Curse of Agony.

Resolution order for a creature's kit:
    creatures.json "ability_kit"  ->  template "default_kit"  ->  hard error

The key is "ability_kit", not "kit". This line said "kit" for a long time and
the key it named was read by nothing, which is how 33 creatures ended up
fighting with their template's default moveset - Skeleton Archer as a generic
marksman, Zombie Bear as a boar - with their own authored kits loading for
nobody. CreatureManager._reject_dead_kit_key now raises on the dead key at
load time; its docstring has the full history.
"""
from combat.enemy_words import said
import json
import random
from pathlib import Path

from combat import fight_meter as _fight_meter
from combat.status_effects import StatusEffect, EffectType, StatusEffectMixin


_DATA_DIR = Path(__file__).parent.parent / "data" / "creatures"
_TEMPLATES = None
_KITS = None


def _load_json(filename, root_key):
    path = _DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(
            f"{path} is missing. Regenerate it with "
            f"`python3 tools/generate_creatures.py`.")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f).get(root_key, {})


def get_templates():
    global _TEMPLATES
    if _TEMPLATES is None:
        _TEMPLATES = _load_json("templates.json", "templates")
    return _TEMPLATES


def get_kits():
    global _KITS
    if _KITS is None:
        _KITS = _load_json("ability_kits.json", "kits")
    return _KITS


# Kept as a module-level name because other code and tools import it.
# It is now a view onto the JSON, not a second copy of the data.
class _TemplateView(dict):
    def __getitem__(self, key):
        return get_templates()[key]

    def get(self, key, default=None):
        return get_templates().get(key, default)

    def __contains__(self, key):
        return key in get_templates()

    def keys(self):
        return get_templates().keys()

    def items(self):
        return get_templates().items()

    def __len__(self):
        return len(get_templates())

    def __iter__(self):
        return iter(get_templates())


MONSTER_TEMPLATES = _TemplateView()


#: StatusEffect fields a monster's buff may set (see MonsterAbility.mechanics). Each is read by a
#: hook in Monster.take_damage via StatusEffectMixin; anything else in a kit is ignored.
MECHANIC_FIELDS = frozenset({
    "death_prevent_pct", "death_prevent_hp", "death_prevent_lethal_only", "death_prevent_uses",
    "reflect_pct", "reflect_school", "reflect_melee_only",
    "damage_to_shield_pct", "damage_to_shield_school",
    "damage_to_heal_pct", "damage_to_heal_school",
    "on_low_health_pct", "on_low_health_shield_pct", "on_low_health_heal_pct", "on_low_health_uses",
    "dot_immune",
})


import re as _re

#: Monster abilities that are drains by name (see MonsterAbility.__init__).
DRAIN_NAME = _re.compile(r"\b(drain life|life drain|drain soul|siphon (life|soul|vitality|essence|hope|warmth|light)"
                         r"|sap drain|blood drain)\b", _re.I)
MANA_DRAIN_NAME = _re.compile(r"\b(mana drain|drain mana|mana siphon|siphon mana|mana leech)\b", _re.I)
#: Share of the target's mana pool a Mana Drain takes each time it lands.
MANA_DRAIN_SHARE = 0.08



def expertise_of(attacker):
    """An attacker's expertise in percent points: each point takes one off a monster's dodge and parry. From talents,
    the character's own stat, an always-on weapon bonus (an Orc's Axe Specialization) and buffs. One place, so the
    character sheet shows what combat uses (Kyle, 1 Dec 2026: "theres no stat on the menu for expertise")."""
    if attacker is None:
        return 0.0
    expertise = 0.0
    if hasattr(attacker, "get_talent_effect"):
        expertise += attacker.get_talent_effect("expertise", 0.0) or 0.0
    expertise += getattr(attacker, "expertise", 0) or 0
    try:
        from world.personal_kits import weapon_expertise
        expertise += weapon_expertise(attacker)
    except Exception:
        pass
    # ...and from a BUFF on the attacker. A talent's expertise was read and a buff's was not, so Carolina Santos's
    # "attacks cannot be dodged or parried" (expertise 50 for 3 turns) removed nothing.
    if hasattr(attacker, "get_status_stat_mod"):
        expertise += attacker.get_status_stat_mod("expertise") or 0.0
    return expertise

class MonsterAbility:
    """
    One entry in a monster's moveset.

    Supports the same effect vocabulary the player has, so a monster can
    finally apply a DoT, shield itself, or slow you. Previously monsters
    could only deal flat damage or heal - every "poison", "bleed" and
    "hex" in the bestiary resolved as a plain hit with a scary name.
    """

    #: "summon" is new: Kyle, 7 Nov, "build the boss summon add mechanics."
    #: tools/audit_boss_threat reported 0 of 358 bosses presenting "adds to
    #: handle" and the cause was structural, the same as the stun - there
    #: was no kind for it, and CombatEngine built its enemy list once in
    #: __init__ with nothing able to append.
    KINDS = ("damage", "heal", "dot", "buff", "debuff", "summon")

    #: Same convention as the player-side Ability.AOE_DAMAGE_MULTIPLIER -
    #: each target of an AoE monster ability takes a reduced share rather
    #: than full single-target damage, so a boss's Cleave/Whirlwind hits
    #: the whole party without trivializing single-target fights or making
    #: AoE strictly better than focusing one target for the same cost.
    AOE_DAMAGE_MULTIPLIER = 0.6

    def __init__(self, name, kind="damage", amount=0, cooldown=0,
                 mana_cost=0, school="physical", duration=0,
                 stat_mods=None, self_only=False, is_aoe=False,
                 rider=None, hp_below=None, lifesteal=0.0,
                 dispel_type=None, is_stun=False, absorb=0, summon=None, mechanics=None):
        if kind not in self.KINDS:
            raise ValueError(f"{name}: unknown ability kind '{kind}'")
        self.name = name
        self.kind = kind
        self.amount = amount
        # BOSS MECHANICS ON A MONSTER'S OWN BUFF (14 Nov 2026). Monster.take_damage has run the
        # same five interception hooks as the player side since 8 Nov - death prevention, reflect,
        # damage-to-shield, damage-to-heal, the low-health trigger - but no kit could reach them:
        # MonsterAbility built its StatusEffect from a fixed argument list, so every boss mechanic
        # the Tempest Isle design promised ("survives his own blast once", "converts incoming magic
        # into armour") had nowhere to live. A buff, or a buff RIDER, may now carry a `mechanics`
        # dict of those StatusEffect fields; only the names in MECHANIC_FIELDS are honoured.
        self.mechanics = {k: v for k, v in (mechanics or {}).items() if k in MECHANIC_FIELDS}
        self.cooldown = cooldown
        self.turns_remaining = 0
        self.mana_cost = mana_cost
        self.school = school
        self.duration = duration
        self.stat_mods = stat_mods or {}
        # DISPEL SCHOOL - the thing that makes a cleanse worth casting. This
        # did not exist on MonsterAbility, so NO monster debuff or DoT in the
        # game was dispellable: a sweep found 0 monster effects carrying a
        # dispel_type against 525 debuff/dot monster abilities. Meanwhile 14
        # player abilities across 14 classes exist purely to remove them -
        # Paladin's Cleanse, Priest's Dispel Magic and Abolish Disease,
        # Primalist's Soothing Touch, Tinker's Med Pack and so on - and every
        # one of them had literally nothing to act on in PvE.
        # None stays the default, matching StatusEffect: most plain combat
        # debuffs are not dispellable, and a physical bleed never is.
        self.dispel_type = dispel_type
        self.self_only = self_only
        # True for abilities that hit every living member of the opposing
        # side at once (Cleave, Whirlwind, Tail Sweep, Frost Nova, breath
        # attacks, ...). Previously there was no such concept at all - a
        # monster ability always hit exactly the single target passed to
        # use(), no matter how unambiguously AoE the name was.
        self.is_aoe = is_aoe
        # Boss tools (2026-10-24: bosses were "glorified punching bags" because
        # their kits were basic + two weak self-buffs/debuffs that cost a whole
        # turn each).  A damage ability can now carry a RIDER - a buff on the
        # caster or a debuff on every target it hits - so the buff/debuff comes
        # with a real attack instead of replacing one.
        #   rider = {"effect": "buff"|"debuff", "duration": n, "stat_mods": {...}}
        self.rider = rider or None
        # Phase gate: only usable while the caster is at or below this fraction
        # of max health (enrage / desperation abilities).
        self.hp_below = hp_below
        # Fraction of damage dealt returned to the caster as healing.
        self.lifesteal = lifesteal
        # DRAINS TAKE WHAT THEY GIVE. Kyle, 15 Nov 2026 (a friend's playtest): "Drain life doesn't take life".
        # The kits authored every monster Drain Life, Life Drain and Siphon Soul as kind "heal": the monster
        # topped itself up and the player lost nothing. A heal named as a drain is now a hit that heals the
        # caster for all of what it dealt (the same amount it used to heal, now taken from somebody).
        if self.kind == "heal" and DRAIN_NAME.search(name or ""):
            self.kind = "damage"
            self.lifesteal = max(self.lifesteal, 1.0)
        #: Mana Drain and its kin take mana from the target and give it to the caster, on top of the debuff.
        self.mana_drain = bool(MANA_DRAIN_NAME.search(name or ""))

        # STUN AND ABSORB: the two mechanics StatusEffect has supported all
        # along and the monster layer could not reach.
        #
        # Kyle, 7 Nov: "i just auto attack every boss to death without gear
        # on and survive" / "everything is tank and spank with forgetable
        # skills" / "We have such a varied magic system / skill system. Why
        # not have more boss variety."
        #
        # tools/audit_boss_threat.py put a number on it. Of 358 bosses, each
        # with its OWN unique kit: 0 could stun, 0 carried a shield, 1
        # applied anything dispellable. The variety was entirely in the
        # ability NAMES - mechanically the whole bestiary had two tools, AoE
        # and an hp_below phase. MonsterAbility.KINDS is a strict subset of
        # the StatusEffect system underneath it, so the player's dispels,
        # stun-breaks and shield-burning had nothing in PvE to act on and
        # auto-attacking was not an exploit, it was the correct play.
        #
        # Both default to the old behaviour, so every kit authored before
        # this is untouched.
        self.is_stun = bool(is_stun)
        self.absorb = int(absorb or 0)

        #: SUMMON SPEC, for kind="summon":
        #:   {"creature": "<creatures.json name>",   (or "template"/"kit")
        #:    "count": 2, "level_offset": -2, "max_alive": 3, "max_casts": 2}
        #:
        #: TWO CAPS, and they stop different things.
        #:
        #: `max_alive` stops the screen filling up: without it a boss on a
        #: short summon cooldown has the party fighting an arithmetic
        #: problem rather than an encounter.
        #:
        #: `max_casts` stops the fight never ENDING, and it was added after
        #: measuring. With a live cap alone, a 7-turn summon simply tops the
        #: adds back up to three forever, so party damage is permanently
        #: divided and a simulated boss fight ran 80 turns without
        #: resolving. That is the HP-sponge feel Kyle rejected arriving by a
        #: different road - not more health, more things to kill. A boss now
        #: brings help a fixed number of times and then it is a boss fight
        #: again.
        self.summon = dict(summon) if summon else None

        # Stable id so re-applying refreshes rather than stacks, matching
        # how player DoTs behave.
        self.effect_id = "mob_" + name.lower().replace(" ", "_").replace(":", "")

    # -- Backwards compatibility ------------------------------------
    # Old code and saves referred to .damage / .effect_type.
    @property
    def damage(self):
        return self.amount if self.kind in ("damage", "dot") else 0

    @property
    def effect_type(self):
        return "heal" if self.kind == "heal" else self.kind

    @property
    def heal_amount(self):
        return self.amount if self.kind == "heal" else 0

    def is_available(self, caster=None):
        """Off cooldown AND affordable. The old version only checked the
        cooldown, so mana costs authored in the template data had no effect
        whatsoever - a caster could never actually run dry."""
        if self.turns_remaining > 0:
            return False
        # A SUMMON AT ITS CAP IS NOT AVAILABLE (14 Nov 2026). choose_action calls for help before
        # it attacks, and it only asked whether the summon was off cooldown - so once a boss had
        # used every cast, or had a full set of adds standing, it picked the summon again every
        # time the cooldown came round, _summon refused, and the turn was thrown away. Every
        # summoning boss in the game lost a turn in every four or five for the rest of the fight
        # (tools/audit_monster_combat.py, "HESITATED WITH A BUTTON UP").
        if self.kind == "summon" and self.summon:
            if getattr(self, "_summons_cast", 0) >= int(self.summon.get("max_casts", 2)):
                return False
            alive = [m for m in getattr(self, "_summoned", []) if m.is_alive()]
            if len(alive) >= int(self.summon.get("max_alive", 3)):
                return False
        # A monster with NO mana pool (max_mana 0) treats mana costs as flavour:
        # 23 kits (Maeve the Weeping, Lady Sarevess, Baron Ashbury, Thrumbone ...)
        # authored costs on templates that have no mana at all, which made every
        # one of those abilities - including the basic attack - permanently
        # unavailable, so those monsters just "hesitated" for the whole fight.
        if (caster is not None and self.mana_cost > 0
                and getattr(caster, "max_mana", 0) > 0):
            if getattr(caster, "current_mana", 0) < self.mana_cost:
                return False
        if self.hp_below is not None and caster is not None:
            if caster.current_health > caster.max_health * self.hp_below:
                return False
        return True

    @property
    def rider_effect_id(self):
        return self.effect_id + "_rider"

    def _apply_rider(self, caster, hit_targets):
        """Apply this damage ability's rider. Returns a list of log fragments."""
        if not self.rider:
            return []
        rider = self.rider
        is_buff = rider.get("effect") == "buff"
        recipients = [caster] if is_buff else list(hit_targets)
        # A MECHANIC IS ARMED ONCE A FIGHT. A rider's buff is re-applied whenever the boss swings
        # with that ability and finds it lapsed - and a refresh is a NEW StatusEffect, so a death
        # floor written as "once" came back full every time, and Thane Morrun could not be killed
        # (tools/sim_difficulty.py, 14 Nov 2026: five standing, boss alive, at the time limit).
        if is_buff and rider.get("mechanics"):
            if getattr(self, "_mechanics_armed", False):
                return []
            self._mechanics_armed = True
        out = []
        for r in recipients:
            effect = StatusEffect(
                effect_id=self.rider_effect_id, name=self.name,
                effect_type=EffectType.BUFF if is_buff else EffectType.DEBUFF,
                duration=rider.get("duration", 3),
                stat_mods=dict(rider.get("stat_mods") or {}),
                # A BUFF RIDER'S dispel_type USED TO BE HARD-DROPPED HERE,
                # same as the self-buff case in use() - see the long note
                # there. Passed through now, so a rider the data tags as
                # Magic is purgeable; absent from the data it is None, which
                # is what it already was.
                dispel_type=rider.get("dispel_type"),
                source_name=caster.name, real_time_seconds=None,
                # A rider is how a boss lands a mechanic WITHOUT spending a
                # turn on it, which is exactly what a stun or a shield wants
                # to be - "it hits you and you lose your next turn" is a
                # fight; "it spends its turn stunning you" is a free turn for
                # the party. Absorb only ever goes on the caster's own buff.
                is_stun=bool(rider.get("is_stun")) and not is_buff,
                absorb=int(rider.get("absorb", 0) or 0) if is_buff else 0)
            if is_buff:
                for k, v in (rider.get("mechanics") or {}).items():
                    if k in MECHANIC_FIELDS:
                        setattr(effect, k, v)
            out.append(r.apply_status_effect(effect))
        return out

    @staticmethod
    def _plural(name):
        """'Pack Wolf' -> 'Pack Wolves'. English, roughly."""
        if name.endswith(("s", "x", "z", "ch", "sh")):
            return name + "es"
        if name.endswith("f"):
            return name[:-1] + "ves"
        if name.endswith("fe"):
            return name[:-2] + "ves"
        if name.endswith("y") and name[-2:-1] not in "aeiou":
            return name[:-1] + "ies"
        return name + "s"

    def _summon(self, caster, engine):
        """Call reinforcements into the fight. Returns (success, message).

        NEEDS THE ENGINE, and this is the one monster ability that does.
        Everything else a monster can do resolves against a caster and a
        target; adding combatants is a change to the fight itself. If no
        engine was passed - a sim, a tool, an older call site - the summon
        refuses rather than silently doing nothing, because "the boss used
        Call the Pack and nothing happened" is the kind of quiet failure
        this codebase keeps finding months later.
        """
        spec = self.summon or {}
        if engine is None or not hasattr(engine, "summon_enemies"):
            return False, f"{self.name} has nothing to summon into"

        # LIVE CAP FIRST. A boss on a 6-turn summon in a long fight fills
        # the screen otherwise, and the party ends up fighting arithmetic.
        used = getattr(self, "_summons_cast", 0)
        max_casts = int(spec.get("max_casts", 2))
        if used >= max_casts:
            return False, f"{self.name} has nothing left to call"

        max_alive = int(spec.get("max_alive", 3))
        alive = sum(1 for e in engine.living_enemies()
                    if getattr(e, "summoned_by", None) == caster.name)
        room = max(0, max_alive - alive)
        if room <= 0:
            return False, f"{self.name} has nothing left to call"

        count = max(1, min(int(spec.get("count", 1)), room))
        level = max(1, caster.level + int(spec.get("level_offset", -2)))

        made = []
        for _ in range(count):
            try:
                made.append(Monster(spec.get("name") or spec.get("creature") or "Summoned",
                                    spec["template"], level=level, kit=spec.get("kit")))
            except Exception:
                break
        if not made:
            return False, f"{self.name} fizzles"
        # A summon fights where its caller fights: same heroic run, same dungeon, same difficulty rows. Built bare,
        # a heroic Bazzalan's shamans came out as open-world level-58 casters hitting for 49 beside a boss hitting for
        # 4,000 (Kyle, 29 Nov 2026: "why is the ragefire shaman in a heroic gaining +14 attack power, hitting for
        # 49....when the boss is doing like 4k/turn? Lol"). The same gap left every normal dungeon's summons outside
        # the dungeon ramp.
        from world.difficulty import apply_health
        for m in made:
            m._heroic = bool(getattr(caster, "_heroic", False))
            m.spawn_zone = getattr(caster, "spawn_zone", None)
            m.location_type = getattr(caster, "location_type", None)
            m.summoned_by = getattr(m, "summoned_by", None) or caster.name
            try:
                apply_health(m)
            except Exception:                                       # noqa: BLE001
                pass

        self._summons_cast = used + 1
        self._summoned = [m for m in getattr(self, "_summoned", []) if m.is_alive()] + made
        engine.summon_enemies(caster, made)
        who = made[0].name if len(made) == 1 else f"{len(made)} {self._plural(made[0].name)}"
        return True, said(caster.name, self.name) + f" and calls in {who}!"

    def use(self, caster, target, party=None, engine=None):
        """See _use. EVERYDAY SWINGS UNDER TEMPO (Kyle, 5 Dec 2026, "B: no dead turns, today's difficulty"): a
        cooldown-0 ability is the swing that fills a sped-up monster's extra turns, so it stays on cooldown 0 and
        each swing shrinks by a further ceil(tempo). Before this, 26 Nov's tempo stretched the 0 to ceil(tempo)-1,
        so at tempo 3 a lone boss had its basic attack down two turns in three and, with no special ready, stood
        there: 248 of 270 dungeon bosses "hesitated" on 15-36% of their turns (Mutanus, the playtest). The extra
        ceil(tempo) keeps the damage the swing did then (one swing per ceil(tempo) turns), which every fight since
        26 Nov is tuned to; the dead turns become small swings instead. Measured on all 270 bosses on normal, a
        careless party at level: 91% -> 96% won, the same fight lengths."""
        tempo = max(1.0, getattr(caster, "_tempo", 1.0))
        if self.cooldown or tempo <= 1.0:
            return self._use(caster, target, party, engine)
        import math as _m
        prev = getattr(caster, "_swing_split", 1)
        caster._swing_split = int(_m.ceil(tempo))
        try:
            return self._use(caster, target, party, engine)
        finally:
            caster._swing_split = prev

    def _use(self, caster, target, party=None, engine=None):
        """party/engine are accepted and ignored.

        CombatEngine calls .use() on player Abilities and MonsterAbilities
        through the same code paths, and player abilities now take `engine`
        so their procs can reach the other combatants (splash_heal and
        splash_damage both need it). Monsters carry no procs, so the
        parameters are absorbed here rather than making every call site
        branch on which kind of ability it is holding.
        """
        """Execute this ability. Returns (success, message).

        `target` may be a single combatant (existing callers, and every
        non-AoE ability) or a list of every living opposing combatant, for
        an is_aoe ability - combat_engine.py passes the full living-allies
        list when the monster's chosen ability is AoE. Non-AoE abilities
        normalize a list down to its first entry, so passing the full list
        unconditionally never breaks a single-target ability.
        """
        if not self.is_available(caster):
            return False, f"{self.name} unavailable"

        # ENEMY TEMPO (CombatEngine._enemy_tempo): a sped-up monster acts up to 3x as often and every hit shrinks to
        # match. Its abilities keep their real rhythm: each cooldown stretches by the tempo, so a boss acting three
        # times as often doesn't sleep the healer, summon, or throw its big special three times as often.
        tempo = max(1.0, getattr(caster, "_tempo", 1.0))
        cd = self.cooldown
        # every ability, damage too: measured, a damage special left on its own cooldown came round 2.5x as often in
        # real time against Lord Pythas (Thorn Burst and Lightning Bolt), and his damage per party turn went from
        # 127 to 280. So the specials keep their rhythm and the extra turns are the smaller everyday swings.
        if tempo > 1.0:
            import math as _m
            cd = int(_m.ceil(self.cooldown * tempo)) if self.cooldown else 0      # 0: an everyday swing (use())
        self.turns_remaining = cd
        if self.mana_cost > 0 and hasattr(caster, "current_mana"):
            caster.current_mana = max(0, caster.current_mana - self.mana_cost)

        power = getattr(caster, "ability_power_bonus", 0)

        # EVENT STACKING, same call as the player path, so a boss that
        # repeats itself feeds a debuff the party put on it - which is
        # exactly what Driss's and Pavlo's abilities are written to punish.
        try:
            caster.note_ability_used(self.name,
                                     self.kind in ("damage", "dot"))
        except Exception:
            pass

        if self.kind == "summon":
            return self._summon(caster, engine)

        if self.kind == "heal":
            healed = int((self.amount + power) / tempo)      # more turns, smaller heals (enemy tempo)
            caster.heal(healed)
            return True, f"{caster.name} casts {self.name} and heals {healed}!"

        if self.kind == "damage":
            targets = self._resolve_targets(target)
            if not targets:
                return True, said(caster.name, self.name) + ", but there's no one there!"
            # The caster's own outgoing-damage multiplier, after the flat
            # power swing and before the AoE penalty - the same order the
            # player side uses (flat bonus folded in, then percentages).
            amount = self.amount + power
            amount = max(0, int(amount * getattr(
                caster, "damage_output_multiplier", 1.0)))
            if self.is_aoe and len(targets) > 1:
                amount = int(amount * self.AOE_DAMAGE_MULTIPLIER)
            lines = []
            counters = []
            first_actual = None
            total = 0
            landed = []
            for t in targets:
                # attacker=caster. This call never said who was attacking, so nothing that
                # answers an attacker could fire when a monster hit somebody: thorns and reflect,
                # "enemies have a chance to miss", retaliation on a dodge or a parry, "cannot
                # hurt whoever marked it". All of them worked when a test called take_damage by
                # hand and none in a fight. Found 13 Nov 2026.
                actual = t.take_damage(amount, self.school,
                                        attacker_level=getattr(caster, "level", None),
                                        attacker=caster)
                if actual <= 0 and getattr(t, "_avoided_last_attack", False) \
                        and hasattr(t, "counter_missed_attack"):
                    answer = t.counter_missed_attack(caster, engine=engine)
                    if answer:
                        counters.append(answer)
                lines.append(f"{actual} to {t.name}")
                total += actual
                if actual > 0:
                    landed.append(t)
                if first_actual is None:
                    first_actual = actual
            if self.is_aoe and len(targets) > 1:
                msg = (said(caster.name, self.name, getattr(self, '_aoe_label', 'everyone'))
                       + f" ({', '.join(lines)})!")
            else:
                msg = said(caster.name, self.name, targets[0].name) + f" for {first_actual} damage!"
            if self.lifesteal > 0 and total > 0:
                healed = max(1, int(total * self.lifesteal))
                caster.heal(healed)
                msg += f" {caster.name} drains {healed} health."
            # a dodged / parried / fully absorbed hit carries no debuff
            extra = self._apply_rider(caster, landed)
            if extra:
                msg += " " + " ".join(extra)
            if counters:
                msg += " " + " ".join(counters)
            return True, msg

        if self.kind == "dot":
            targets = self._resolve_targets(target)
            if not targets:
                return True, said(caster.name, self.name) + ", but there's no one there!"
            # Baked in at APPLICATION time, not at tick time: the debuff on
            # the caster when it cast is what sizes the DoT, and the tick
            # path (StatusEffect.tick) has no reference back to the caster
            # to re-read it later anyway.
            amount = max(0, int(self.amount * getattr(
                caster, "damage_output_multiplier", 1.0)))
            if self.is_aoe and len(targets) > 1:
                amount = max(1, int(amount * self.AOE_DAMAGE_MULTIPLIER))
            msgs = []
            for t in targets:
                effect = StatusEffect(
                    effect_id=self.effect_id, name=self.name,
                    effect_type=EffectType.DOT, duration=self.duration,
                    potency=amount, damage_school=self.school,
                    dispel_type=self.dispel_type,
                    source_name=caster.name)
                msgs.append(t.apply_status_effect(effect))
            if self.is_aoe and len(targets) > 1:
                return True, said(caster.name, self.name, getattr(self, '_aoe_label', 'everyone')) + f". {' '.join(msgs)}"
            return True, said(caster.name, self.name, targets[0].name) + f". {msgs[0]}"

        # buff / debuff
        if self.self_only:
            recipients = [caster]
        else:
            recipients = self._resolve_targets(target)
            if not recipients:
                recipients = [caster]
        msgs = []
        for recipient in recipients:
            effect = StatusEffect(
                effect_id=self.effect_id, name=self.name,
                effect_type=(EffectType.BUFF if self.self_only
                             else EffectType.DEBUFF),
                duration=self.duration, stat_mods=dict(self.stat_mods),
                # A SELF-BUFF'S AUTHORED dispel_type WAS THROWN AWAY HERE.
                # The line read `None if self.self_only else self.dispel_type`,
                # so no monster buff in the game could be purged no matter
                # what the kit said - which is the exact mirror of the bug
                # that put dispel_type on MonsterAbility in the first place
                # (see the comment in __init__: 14 player cleanses with
                # nothing to act on in PvE). Six player abilities exist purely
                # to strip a Magic buff off an ENEMY - Shaman's Purge,
                # Felsworn's Consume Magic, Necromancer's Death's Due,
                # Stormbringer's Stormbreaker, Runemaster's Leyfeed, Sun
                # Cleric's Gavel of Wrath - and all 435 monster buffs plus 198
                # buff riders were invisible to every one of them.
                #
                # Measured before this: a MonsterAbility built with
                # dispel_type="magic" and self_only=True applied a
                # StatusEffect whose dispel_type was None, and
                # monster.dispel_effect(DispelType.MAGIC) returned None.
                #
                # This changes NOTHING about today's balance: zero of the 435
                # buff entries in ability_kits.json author a dispel_type, so
                # every one of them still resolves to None exactly as before.
                # It only means that tagging them (the same pass that tagged
                # 444 dot/debuff effects, with 166 physical ones deliberately
                # left undispellable) will now actually do something. Which
                # buffs should be purgeable is a content call, deliberately
                # left to the owner rather than decided here.
                dispel_type=self.dispel_type,
                source_name=caster.name,
                # Monster buffs are COMBAT effects, so they must expire in turns.
                # The StatusEffect default gives buffs a 30-minute real-time
                # clock (correct for the player's Fortitude), which would leave
                # a monster's self-buff running for the rest of the session and
                # bleeding into unrelated fights.
                real_time_seconds=None,
                # The two that could not be expressed until now. A DEBUFF
                # carrying is_stun is a real stun - TurnMeter already
                # refuses to accumulate for a stunned combatant, so the
                # player genuinely loses the turn and has a reason to carry
                # Every Man for Himself or Will of the Forsaken. A BUFF
                # carrying absorb is a shield that has to be burned through
                # before the boss takes damage at all.
                is_stun=self.is_stun and not self.self_only,
                absorb=self.absorb if self.self_only else 0)
            if self.self_only:
                for k, v in self.mechanics.items():
                    setattr(effect, k, v)
            msgs.append(recipient.apply_status_effect(effect))
            if self.mana_drain and not self.self_only and recipient is not caster:
                pool = getattr(recipient, "max_mana", None) or getattr(recipient, "mana", 0) or 0
                have = getattr(recipient, "current_mana", 0) or 0
                take = min(have, max(1, int(pool * MANA_DRAIN_SHARE))) if pool and have else 0
                if take:
                    recipient.current_mana = have - take
                    if getattr(caster, "max_mana", 0):
                        caster.current_mana = min(caster.max_mana, getattr(caster, "current_mana", 0) + take)
                    msgs.append(f"{caster.name} drains {take} mana from {recipient.name}.")
        # apply_status_effect() already names the recipient and describes
        # the stat_mods (e.g. "Cave Skitterer gains Skitter (+8 Agility)."),
        # so this doesn't repeat "uses {self.name}" - that used to make
        # every buff/debuff log line say the ability's name twice while
        # still never explaining what it actually did.
        return True, " ".join(msgs)

    def _resolve_targets(self, target):
        """Normalize a single target or a list into the list this ability
        should actually hit: every living entry for an is_aoe ability, or
        just the first for a single-target one - so callers can always
        pass the full living-opponents list without special-casing based
        on whether the chosen ability happens to be AoE."""
        if isinstance(target, (list, tuple)):
            living = [t for t in target if t is not None and t.is_alive()]
            if self.is_aoe:
                return living
            return living[:1]
        if target is None:
            return []
        return [target]

    def decrement_cooldown(self):
        if self.turns_remaining > 0:
            self.turns_remaining -= 1


_BOSS_AOE = None


def boss_aoe(name):
    """Party-wide damage a dungeon boss from 40 carries on top of its kit (data/balance/boss_aoe.json, written by
    tools/build_boss_aoe.py; Kyle, 16 Nov 2026: "more varied aoe damage bosses ... post lvl 40"). Kept out of the
    kit file so a kit builder rewriting data/creatures/ability_kits.json can't drop it."""
    global _BOSS_AOE
    if _BOSS_AOE is None:
        try:
            import json as _json
            from pathlib import Path as _Path
            _BOSS_AOE = _json.loads((_Path(__file__).resolve().parent.parent / "data/balance/boss_aoe.json")
                                    .read_text(encoding="utf-8")).get("bosses") or {}
        except (OSError, ValueError):
            _BOSS_AOE = {}
    return list(_BOSS_AOE.get(name) or ())


class Monster(StatusEffectMixin):
    """
    A creature/enemy with its own independent stat block.
    NOT tied to player classes - a Boar is a Boar, not a "Warrior".
    """

    def __init__(self, name, monster_type, level=1, kit=None):
        """
        Args:
            name: Display name (e.g. "Kolkar Outrunner")
            monster_type: Template key from templates.json
            level: Monster level (scales stats)
            kit: Ability kit id. Falls back to the template's default_kit.
        """
        self._init_status_effects()
        self.name = name
        self.monster_type = monster_type
        self.level = level
        self.is_monster = True
        self.is_boss = False

        templates = get_templates()
        if monster_type not in templates:
            # Deliberately loud. The old silent fallback to beast_basic is
            # what hid nine broken templates for the entire project.
            raise KeyError(
                f"Unknown monster template '{monster_type}' for '{name}'. "
                f"Known: {sorted(templates)}")
        template = templates[monster_type]

        level_mult = 1.0 + (level - 1) * 0.15  # the old straight line: armour stays on it (mitigation)
        # THE WORLD CURVE (combat/world_curve.py, Kyle 15 Nov 2026 "Steeper world"): health, attack, spell
        # power and mana grow like Classic's, x29 from 1 to 60 instead of x10, so ranks can be real steps.
        from combat.world_curve import growth as _growth, world_scale as _world_scale
        size_mult = _growth(level)
        kit_mult = _world_scale(level)

        # AVOIDANCE. Monsters had none of this: Monster.take_damage rolled no
        # dodge, parry or block, so avoidance was one-directional for the
        # whole project - a mob swinging at you could be dodged, you swinging
        # at a mob could not. That is also what made `expertise` a dead key
        # (it reduces a target's dodge and parry, and there was none to
        # reduce), which cost half a node in 11 of the 21 CoA classes.
        #
        # Kyle's design, 5 Nov 2026: "So anyone can dodge. Only humanoids can
        # dodge and parry though. Also we need to ensure there is an option
        # for some humanoids (with shields) get block chance and block rating
        # eventually."
        #
        # So dodge is on every template, parry only on the humanoid_* ones,
        # and block is a hook sitting at 0 everywhere - no creature blocks
        # yet, and giving a shield-carrying humanoid a real chance later is a
        # data edit on its template or creature entry with no code change.
        # These are FLAT PERCENTAGE POINTS and deliberately do NOT scale with
        # level: a level-40 boar should not be harder to hit than a level-4
        # one, only tougher. Same reason Character's avoidance comes from
        # gear and talents rather than from levelling.
        self.dodge = float(template.get("base_dodge", 0) or 0)
        self.parry = float(template.get("base_parry", 0) or 0)
        self.block_chance = float(template.get("base_block_chance", 0) or 0)
        self.block_value = float(template.get("base_block_value", 0) or 0)

        self.max_health = int(template["base_hp"] * size_mult)
        self.current_health = self.max_health

        self.base_armor = int(template["base_armor"] * level_mult)
        # Flat, same 0-60 scale as the six schools below.
        self.base_magic_resist = max(0, min(60, int(template["base_magic_resist"] or 0)))

        # Per-school resistances (Fire/Frost/Nature/Shadow/Arcane/Holy -
        # see DamageSchool in combat/status_effects.py and Character.
        # get_resistance for the shared real lookup/mitigation logic this
        # mirrors). Optional per-template keys (base_fire_resist,
        # base_frost_resist, ...); every existing template in
        # templates.json predates these keys and simply gets 0 for all
        # six, which is correct - a generic "Beast Basic" or "Humanoid
        # Warrior" template has no reason to resist any element. This is
        # the real hook for Kyle's actual per-monster-type goal (a Fire
        # Elemental template should set base_fire_resist high and
        # base_frost_resist 0 or even negative/vulnerable, a Frost
        # Elemental the reverse) - authoring those specific elemental
        # templates is a follow-up content task, not part of this engine
        # change.
        # FLAT, NOT LEVEL-SCALED. Resistance runs on a 0-60 scale where a
        # point is half a percent (Character.RESIST_MAX), so a creature's
        # resistance is a statement about what it IS rather than how big it
        # has grown - a flame elemental shrugs off the same share of a
        # Fireball at level 12 as at 60. Multiplying by level_mult, which
        # is what armour and every other stat here does, would leave the
        # whole scale meaningless at the bottom and far past its cap at the
        # top: base 6 is 14 at level 10 and 59 at level 60.
        from entities.character import Character as _C
        def _resist(key):
            return max(0, min(_C.RESIST_MAX, int(template.get(key, 0) or 0)))
        self.base_fire_resist = _resist("base_fire_resist")
        self.base_frost_resist = _resist("base_frost_resist")
        self.base_nature_resist = _resist("base_nature_resist")
        self.base_shadow_resist = _resist("base_shadow_resist")
        self.base_arcane_resist = _resist("base_arcane_resist")
        self.base_holy_resist = _resist("base_holy_resist")

        self.attack_power = int(template["base_attack"] * size_mult)
        self.spell_power = int(template.get("base_spell_power", 0) * size_mult)

        self.max_mana = int(template.get("base_mana", 0) * size_mult)
        self.current_mana = self.max_mana
        self.resource_type = template.get("resource_type", "rage")

        self.speed = template["speed"]
        self.crit_chance = template.get("crit_chance", 5.0)
        self.exp_reward_base = template["exp_reward"]

        # Front or back rank. Authored per template, never inferred: a
        # marksman's kit is entirely physical and belongs at the back, a
        # scorpion carries a nature poison and belongs at the front, so
        # damage school says nothing about reach (see combat/rows.py).
        # Defaults to front for any template authored before this existed.
        self.row = template.get("row", "front")

        # Ability kit
        self.kit_id = kit or template.get("default_kit")
        kits = get_kits()
        if self.kit_id not in kits:
            raise KeyError(
                f"Unknown ability kit '{self.kit_id}' for '{name}'. "
                f"Check data/creatures/ability_kits.json.")

        self.abilities = []
        for entry in list(kits[self.kit_id]) + boss_aoe(name):
            # THE AUTHORED AMOUNT IS THE AMOUNT. Kyle, 2026-10-31: "this raptor just hit for
            # 1445... The attacks at high level are waaaaaaaaaaaaaaay overtuned jesus."
            #
            # This used to multiply by level_mult (1 + 0.15 per level), which is correct for the
            # TEMPLATE-derived stats above - base_hp, base_armor and the resistances come from a
            # template shared across every level, so they have to be scaled to the creature in
            # front of you. Ability kits are not like that. They are authored PER CREATURE, and
            # the amounts in them already rise with level on their own: median authored damage
            # runs 14 at level 2, 36 at level 20, 124 at level 42, 205 at level 52. Multiplying
            # that curve by a second one gave the product of the two.
            #
            #   level  5: authored 23  x1.60 =   37
            #   level 20: authored 36  x3.85 =  139
            #   level 42: authored 106 x7.15 =  757   -> 1228 after the level-gap modifier
            #   level 52: authored 205 x8.65 = 1773
            #
            # At low level the extra factor is small enough to look like tuning, which is why
            # this survived: it only becomes a one-shot somewhere past 35, exactly where Kyle
            # found it. A level 42 raptor now hits for its authored 106.
            # ...but the WORLD CURVE (15 Nov 2026) multiplies everything that hurts or heals by how much
            # bigger the world is than the old straight line at this level (x1 at 1, x2.9 at 60), the same
            # factor the players' health is multiplied by - so a hit is the same share of a health bar.
            # Buffs and debuffs carry percentages and are left alone.
            scaled = entry.get("amount", 0)
            if entry.get("kind", "damage") in ("damage", "heal", "dot") and isinstance(scaled, (int, float)):
                scaled = int(round(scaled * kit_mult))
            self.abilities.append(MonsterAbility(
                name=entry["name"],
                kind=entry.get("kind", "damage"),
                amount=scaled,
                cooldown=entry.get("cooldown", 0),
                mana_cost=entry.get("mana_cost", 0),
                school=entry.get("school", "physical"),
                duration=entry.get("duration", 0),
                stat_mods=entry.get("stat_mods"),
                self_only=entry.get("self_only", False),
                is_aoe=entry.get("is_aoe", False),
                rider=entry.get("rider"),
                hp_below=entry.get("hp_below"),
                lifesteal=entry.get("lifesteal", 0.0),
                dispel_type=entry.get("dispel_type"),
                is_stun=entry.get("is_stun", False),
                absorb=entry.get("absorb", 0),
                summon=entry.get("summon"),
                mechanics=entry.get("mechanics"),
            ))

        # PHASES (Kyle, 16 Nov 2026: "having the mechanism in place for phases is good"). A list of
        # {"at_pct": 40, "into": "<creature>" and/or "kit": "<kit id>", "text": "<combat log line>"}, read off
        # the creature's entry by CreatureManager.spawn_creature. Empty for everything else, so nothing changes.
        self.phases = []
        self.phase_index = 0
        self.former_names = []

        # Combat state
        self.turn_meter = 0.0
        self.turn_speed = self.speed
        self.status_effects = []

    # ------------------------------------------------------------------
    # Effective stats — buffs and debuffs on a MONSTER used to do nothing.
    # Character folds stat_mods into its derived-stat pool; Monster had no
    # equivalent, so "Thick Hide" and "Stoneskin" were flavour text.
    # ------------------------------------------------------------------
    @property
    def armor(self):
        # armor_pct: a share of the creature's armour, in points ("armour -30%"). Only the flat
        # key was read, so a debuff written as a percentage took nothing off a monster.
        pct = self.get_status_stat_mod("armor_pct")
        if 0 < abs(pct) < 1:
            pct *= 100
        return max(0, int((self.base_armor + self.get_status_stat_mod("armor")) * max(0.0, 1.0 + pct / 100.0)))

    @armor.setter
    def armor(self, value):
        # Kept so older code (and the boss multiplier) can assign directly.
        self.base_armor = value


    # PER-SCHOOL RESISTANCE AS PROPERTIES, for the same reason armor and
    # magic_resistance are: these were plain attributes, so a status effect
    # granting fire_resistance (a Flame Ward) or a player debuff stripping
    # it went nowhere. tools/audit_monster_combat lists Monster's readable
    # pool and the six schools were not in it - which stopped mattering the
    # moment resistance stopped being decorative.
    #
    # Clamped to the same 0-RESIST_MAX scale the ratings themselves use, so
    # a stack of wards cannot push a creature past the cap and a strip
    # cannot invert into bonus damage.

    @property
    def fire_resistance(self):
        from entities.character import Character
        # RESIST_MIN, not 0. The floor here was zero from when resistance
        # could not be negative, and it silently ate every vulnerability:
        # _apply_cast_affinity would set an Ember Wisp's frost to -40 and
        # this property handed back 0, so the whole negative half of the
        # scale was invisible no matter what anything wrote.
        return max(Character.RESIST_MIN, min(Character.RESIST_MAX,
                          self.base_fire_resist
                          + int(self.get_status_stat_mod("fire_resistance"))))

    @fire_resistance.setter
    def fire_resistance(self, value):
        from entities.character import Character
        self.base_fire_resist = max(Character.RESIST_MIN,
                                  min(Character.RESIST_MAX, int(value)))

    @property
    def frost_resistance(self):
        from entities.character import Character
        # RESIST_MIN, not 0. The floor here was zero from when resistance
        # could not be negative, and it silently ate every vulnerability:
        # _apply_cast_affinity would set an Ember Wisp's frost to -40 and
        # this property handed back 0, so the whole negative half of the
        # scale was invisible no matter what anything wrote.
        return max(Character.RESIST_MIN, min(Character.RESIST_MAX,
                          self.base_frost_resist
                          + int(self.get_status_stat_mod("frost_resistance"))))

    @frost_resistance.setter
    def frost_resistance(self, value):
        from entities.character import Character
        self.base_frost_resist = max(Character.RESIST_MIN,
                                  min(Character.RESIST_MAX, int(value)))

    @property
    def nature_resistance(self):
        from entities.character import Character
        # RESIST_MIN, not 0. The floor here was zero from when resistance
        # could not be negative, and it silently ate every vulnerability:
        # _apply_cast_affinity would set an Ember Wisp's frost to -40 and
        # this property handed back 0, so the whole negative half of the
        # scale was invisible no matter what anything wrote.
        return max(Character.RESIST_MIN, min(Character.RESIST_MAX,
                          self.base_nature_resist
                          + int(self.get_status_stat_mod("nature_resistance"))))

    @nature_resistance.setter
    def nature_resistance(self, value):
        from entities.character import Character
        self.base_nature_resist = max(Character.RESIST_MIN,
                                  min(Character.RESIST_MAX, int(value)))

    @property
    def shadow_resistance(self):
        from entities.character import Character
        # RESIST_MIN, not 0. The floor here was zero from when resistance
        # could not be negative, and it silently ate every vulnerability:
        # _apply_cast_affinity would set an Ember Wisp's frost to -40 and
        # this property handed back 0, so the whole negative half of the
        # scale was invisible no matter what anything wrote.
        return max(Character.RESIST_MIN, min(Character.RESIST_MAX,
                          self.base_shadow_resist
                          + int(self.get_status_stat_mod("shadow_resistance"))))

    @shadow_resistance.setter
    def shadow_resistance(self, value):
        from entities.character import Character
        self.base_shadow_resist = max(Character.RESIST_MIN,
                                  min(Character.RESIST_MAX, int(value)))

    @property
    def arcane_resistance(self):
        from entities.character import Character
        # RESIST_MIN, not 0. The floor here was zero from when resistance
        # could not be negative, and it silently ate every vulnerability:
        # _apply_cast_affinity would set an Ember Wisp's frost to -40 and
        # this property handed back 0, so the whole negative half of the
        # scale was invisible no matter what anything wrote.
        return max(Character.RESIST_MIN, min(Character.RESIST_MAX,
                          self.base_arcane_resist
                          + int(self.get_status_stat_mod("arcane_resistance"))))

    @arcane_resistance.setter
    def arcane_resistance(self, value):
        from entities.character import Character
        self.base_arcane_resist = max(Character.RESIST_MIN,
                                  min(Character.RESIST_MAX, int(value)))

    @property
    def holy_resistance(self):
        from entities.character import Character
        # RESIST_MIN, not 0. The floor here was zero from when resistance
        # could not be negative, and it silently ate every vulnerability:
        # _apply_cast_affinity would set an Ember Wisp's frost to -40 and
        # this property handed back 0, so the whole negative half of the
        # scale was invisible no matter what anything wrote.
        return max(Character.RESIST_MIN, min(Character.RESIST_MAX,
                          self.base_holy_resist
                          + int(self.get_status_stat_mod("holy_resistance"))))

    @holy_resistance.setter
    def holy_resistance(self, value):
        from entities.character import Character
        self.base_holy_resist = max(Character.RESIST_MIN,
                                  min(Character.RESIST_MAX, int(value)))

    @property
    def magic_resistance(self):
        """Same story as `armor`, one stat later, and it stayed broken when
        armor was fixed.

        Every "Ward"/"Shroud"/"Aegis"/"Barrier" in the bestiary is a
        self_only buff or a buff rider granting `magic_resistance`, and
        take_damage DOES read self.magic_resistance (the "magic" branch) -
        but it was a plain attribute, so the status mod went nowhere. 29
        abilities across 29 kits, 696 points of magic resistance in total,
        all of it flavour text: Flame Ward, Fel Armor, Tidal Ward, Mana Ward,
        Amber Ward, Spirit Ward, Hollow Ward, Prismatic Ward, Storm Feathers,
        Chitin Veil, Lightning Shield and the rest.

        Measured before this existed, with a +200 magic_resistance buff on a
        humanoid_caster: a 1000-point magic hit landed for 893 both with and
        without the buff, while the same +200 through `armor` took a physical
        hit from 1000 to 523. tools/audit_monster_combat.py reports the whole
        set under INERT MONSTER BUFF; this moves the magic_resistance half of
        that list out of it.

        Floored at 0 so a future resistance-stripping debuff can strip the
        pool bare but never invert into bonus damage, exactly as `armor` does.
        """
        return max(0, self.base_magic_resist
                   + int(self.get_status_stat_mod("magic_resistance")))

    @magic_resistance.setter
    def magic_resistance(self, value):
        # Same reason as armor's setter: older code and the tools assign
        # straight to it (tools/monster_templates.py's elemental overrides,
        # any boss tuning pass), and a property with no setter would turn
        # those into AttributeError.
        self.base_magic_resist = value

    @property
    def ability_power_bonus(self):
        """Flat damage/healing swing from active buffs and debuffs."""
        return int(self.get_status_stat_mod("attack_power"))

    @property
    def health(self):
        """Maximum health, under the name a Character uses for it.

        A Monster only ever had max_health, and everything that asks "how hurt is the target"
        reads target.health - so against a real monster none of it fired: the 48 talents
        worded "more damage to enemies below 35% health", execute thresholds, a recruit's
        "+20% for each quarter of its health it has lost". The checks passed because their
        harness wrote m.health onto the test monster by hand. Found 13 Nov 2026.
        """
        return self.max_health

    @health.setter
    def health(self, value):
        self.max_health = value

    @property
    def damage_output_multiplier(self):
        """Multiplier on this monster's outgoing damage from buffs/debuffs.

        A monster had NO percentage on its own output - only the flat
        attack_power swing above - so a debuff reading "every enemy deals
        25% less damage" could not be expressed at all. Half a dozen
        personal-kit abilities are written that way (Gianluca's "Defused
        More Fights With a Joke", Fiona's "Unbearable Until Somebody
        Checks", Pieter's "Exclusion Zone"), and the player-side
        equivalent, damage_dealt_pct, is read in Ability._damage_multiplier
        for a Character and reached a Monster nowhere.

        Kyle, 7 Nov, on why that gap is not a reason to redesign the
        abilities: "enemies are different that players". The monster side is
        its own implementation, so the absence of a multiplier was simply
        something nobody had added rather than a constraint to design
        around. The alternative on the table - flipping those abilities to
        target the party instead - would have moved where the status icon
        sits and what can dispel it, to express the same arithmetic.

        SAME KEY AND SAME UNIT as the player side: damage_dealt_pct in
        PERCENT POINTS, so -25 is 25% less. One vocabulary, so an ability
        author does not have to know whether the recipient is a Character
        or a Monster.

        Floored at zero: a debuff can reduce a monster's damage to nothing
        but never invert it into healing the target.
        """
        pct = self.get_status_stat_mod("damage_dealt_pct") or 0.0
        # Global difficulty for where this monster stands (world/difficulty.py, 14 Nov 2026).
        from world.difficulty import factor
        # enemy tempo: acting up to 3x as often against a big party, each hit is that much smaller
        # and an everyday swing under tempo is split once more (MonsterAbility.use, 5 Dec 2026)
        return (max(0.0, 1.0 + pct / 100.0) * factor(self, "damage") / max(1.0, getattr(self, "_tempo", 1.0))
                / max(1, getattr(self, "_swing_split", 1)))

    def is_alive(self):
        return self.current_health > 0

    def get_resistance(self, school):
        """Real per-school resistance lookup - mirrors Character.
        get_resistance exactly (same combined-school "lowest resist"
        rule), kept as Monster's own method rather than importing
        Character, since Monster's mitigation curve is already its own
        inline formula (take_damage's `rating / (rating + 100)`) rather
        than sharing Character.mitigation_from as a classmethod.

        HELD INSIDE THE LEVEL'S CEILING, which is the single place that
        rule is enforced for creatures. Kyle, 6 Nov: "We only set anything
        UNDER lvl 60 at a max of 30 resistances. So these spell pen issues
        are only critical end game and we can have some spell penetration
        while leveling." Done here rather than at authoring time so it holds
        however the number arrived - template baseline, cast affinity, a
        status effect, or a hand-authored value added later - and so the
        character sheet and the damage path can never disagree about it.
        """
        if isinstance(school, (tuple, list)):
            return min(self.get_resistance(s) for s in school) if school else 0
        raw = {
            "fire": self.fire_resistance,
            "frost": self.frost_resistance,
            "nature": self.nature_resistance,
            "shadow": self.shadow_resistance,
            "arcane": self.arcane_resistance,
            "holy": self.holy_resistance,
        }.get(school, 0)
        from entities.character import Character
        return Character.clamp_resistance_for_level(raw, getattr(self, "level", 0))

    def take_damage(self, amount, damage_type="physical", attacker_level=None, attacker=None):
        """Apply damage with armor/resist reduction. Returns damage taken.

        attacker_level (optional): the level of whatever dealt this damage.
        Applies the same symmetric level-difference multiplier as
        Character.take_damage, so an overleveled party actually flattens
        low-level content instead of trading evenly with it.

        attacker (optional): accepted for call-signature parity with
        Character.take_damage (combat/abilities.py calls take_damage
        uniformly across target types - Character, Monster, Pet - and
        passes attacker= for Character's absorb-shield bookkeeping). Also
        read here for attacker-side armor/spell penetration - see below.
        """
        from combat.status_effects import DamageSchool

        # A CONVERSION OR CHAOS CAPSTONE (world/runes.py) changes the school the hit LANDS as,
        # here and only here: the ability kept its own school for every talent and bonus already
        # applied, and from this line on the target's resistance to the new school decides it.
        # landed_as is the school it turned into, for the combat log's "(as Frost)", or None when it landed as cast.
        self.landed_as = None
        if attacker is not None and damage_type is not None:
            from world.runes import landing_school
            cast_as = damage_type
            damage_type = landing_school(attacker, damage_type)
            if damage_type != cast_as and isinstance(damage_type, str):
                self.landed_as = damage_type

        # TESTING (world/testing.py, Kyle 20 Nov 2026): one-hit kills. Our side's hit takes everything that's left,
        # past dodge, shields and anything that would hold it at 1. Phases still happen: the blow stops on the next
        # phase's line, so a phased boss takes one hit a phase.
        from world import testing as _testing
        if amount > 0 and _testing.on("one_hit") and _testing.on_our_side(attacker):
            actual = self._phase_cap(max(1, int(self.current_health)))
            self.current_health = max(0, self.current_health - actual)
            if getattr(self, "_phase_due", False):
                self._enter_phase()
            return actual

        # Attacker penetration, matching Character.take_damage. The docstring
        # above used to say Monster "has no use for" the attacker and only
        # accepted it for call-signature parity - but armor penetration is
        # attacker-side, and a monster is what the player actually attacks, so
        # ignoring it here is precisely where the stat mattered most. Tinker's
        # Piercing Augmentation and Round Armor Pen, and every gear roll of
        # the stat, did nothing against any enemy in the game.
        def _pen_flat(name):
            return (getattr(attacker, name, 0) or 0) if attacker is not None else 0
        def _pen_pct(name):
            return (getattr(attacker, name, 0.0) or 0.0) if attacker is not None else 0.0

        # ONE CURVE FOR EVERYONE. This used to be its own inline `rating / (rating + 100)`, a
        # second copy of a formula Character already owned, and when that formula changed to scale
        # with attacker level the two would silently have disagreed - players mitigating one way
        # and the creatures they fight mitigating another. It calls the shared classmethod now.
        from entities.character import Character

        if damage_type == "physical":
            # Percentage first, then flat, floored at 0 so penetration can
            # strip armour but never grant bonus damage on its own.
            armor = max(0, int(self.armor * (1.0 - min(1.0, _pen_pct("armor_penetration_pct")))
                               - _pen_flat("armor_penetration")))
            reduction = Character.mitigation_from(armor, attacker_level)
        elif damage_type == "magic":
            mr = max(0, int(self.magic_resistance
                            - _pen_flat("spell_penetration")
                            * Character.SPELL_PEN_PER_RESIST))
            reduction = Character.resist_mitigation_from(mr, attacker_level)
        elif damage_type in DamageSchool.ALL_SCHOOLS or isinstance(damage_type, (tuple, list)):
            # Penetration eats resistance and never creates or removes
            # vulnerability - Character.apply_spell_penetration holds the
            # rule, and flooring at zero here would cancel every negative
            # resistance the moment one is authored.
            resist = self.get_resistance(damage_type)
            # "weakest_school" on the ATTACKER (Sophia Dias, Get the Register Right): the spell
            # is dealt as whichever school this target resists least - so a fire spell into a
            # fire elemental lands as if it were its weakest school, vulnerability included.
            if (attacker is not None and hasattr(attacker, "get_status_stat_mod")
                    and attacker.get_status_stat_mod("weakest_school") > 0):
                resist = min([resist] + [self.get_resistance(s) for s in DamageSchool.ALL_SCHOOLS
                                         if s != "physical"])
            if resist > 0:
                resist = max(0, int(resist - _pen_flat("spell_penetration")
                                    * Character.SPELL_PEN_PER_RESIST))
            reduction = Character.resist_mitigation_from(resist, attacker_level)
        else:
            reduction = 0

        # AVOIDANCE (Dodge/Parry/Block), physical only - see the block in
        # __init__ for the design and why monsters had none of it.
        #
        # Deliberately the SAME SHAPE as Character.take_damage: one
        # uniform(0,100) roll walked down the combat table rather than three
        # independent rolls, dodge then parry then block, with dodge/parry
        # negating the hit outright and block SUBTRACTING block_value instead.
        # A second, disagreeing copy of this resolution would be worse than
        # none - which is the lesson the armor-mitigation comment above
        # records - so the order and the units match Character exactly.
        #
        # EXPERTISE IS WHAT THIS MAKES LIVE. In WoW expertise reduces the
        # target's chance to dodge or parry, so it is read off the ATTACKER
        # here and subtracted from both, floored at 0. It is in PERCENTAGE
        # POINTS, matching dodge/parry/block themselves: 4 expertise removes 4
        # points of avoidance, so it cannot reduce block (which is not
        # avoidance in WoW either) and cannot push avoidance negative into a
        # bonus. Read from talents and from a plain attribute, so a future
        # gear roll of the stat works here with no further change.
        #
        # Physical-only matches Character: dodge, parry and block have never
        # been magic mechanics. A physical DoT ticking will roll this, exactly
        # as it does against a Character - consistent rather than correct, and
        # noted here rather than silently differing.
        # ABSORB SHIELDS, WHICH MONSTER COULD NOT USE UNTIL NOW.
        #
        # StatusEffect.absorb has existed since Tinker's Reactive Plating,
        # and Character.take_damage drains it - but MONSTER HAS ITS OWN
        # take_damage, and that copy never looked at shields. It did not
        # matter while only a player talent granted one. It mattered the
        # moment 66 bosses were given one tonight: the shield was applied,
        # the chip appeared, the log announced it, and it absorbed nothing.
        #
        # I verified absorbs on a Character and shipped them on Monsters.
        # Two take_damage implementations is the shape this repo keeps
        # getting caught by - the same bug as the two block formulas and
        # the two XP curves before it.
        #
        # Placed before avoidance and mitigation for the same reason as
        # Character's: a shield soaks the full incoming hit, not one already
        # discounted by armour.
        if amount > 0 and hasattr(self, "_effects"):
            soaked_total, broke = 0, []
            for effect in list(self._effects()):
                if amount <= 0:
                    break
                if getattr(effect, "absorb", 0) <= 0:
                    continue
                soaked = min(effect.absorb, amount)
                effect.absorb -= soaked
                amount -= soaked
                soaked_total += soaked
                if effect.absorb <= 0:
                    broke.append(effect.name)
                    self._effects().remove(effect)
            if soaked_total:
                note = f"{self.name}'s shield absorbs {int(soaked_total)}"
                if broke:
                    note += " and breaks"
                pending = getattr(self, "_pending_proc_messages", None)
                if pending is None:
                    pending = []
                    self._pending_proc_messages = pending
                pending.append(note + "!")
            if amount <= 0:
                return 0

        # A BOMB ISN'T DODGED. An explosive (entities/consumable.py) sets _unavoidable_hit for its one call: a
        # Shrapnel Charge landed for 0 on a boar that "parried" it (qa_engineering, 15 Nov 2026).
        if damage_type == "physical" and not getattr(self, "_unavoidable_hit", False) and (
                self.dodge or self.parry or self.block_chance):
            import random
            expertise = expertise_of(attacker)
            # A debuff on the monster itself ("cannot dodge or parry for 3 turns") counts the
            # same way: dodge and parry in stat_mods, in percent points.
            dodge = max(0.0, self.dodge + (self.get_status_stat_mod("dodge") or 0.0) - expertise)
            parry = max(0.0, self.parry + (self.get_status_stat_mod("parry") or 0.0) - expertise)

            roll = random.uniform(0, 100)
            if roll < dodge:
                return 0
            roll -= dodge
            if roll < parry:
                return 0
            roll -= parry
            if roll < self.block_chance and self.block_value > 0:
                amount = max(0, amount - self.block_value)

        from combat.abilities import level_diff_multiplier
        level_mult = level_diff_multiplier(attacker_level, self.level)

        # DAMAGE-TAKEN DEBUFFS DID NOTHING TO MONSTERS. This method read no
        # damage_taken_pct key of any kind, so every "the target now takes N%
        # more damage" effect in the game was inert against the only thing
        # players actually fight. 29 talent procs across 23 trees apply one of
        # these to their target - Mage Arcane alone has three - plus the
        # debuff abilities that do the same. All of them were correct in PvP
        # and silent in PvE.
        #
        # Conventions copied EXACTLY from Character.take_damage, because they
        # differ per key and a second, disagreeing copy is worse than none:
        # the bare damage_taken_pct is read UNDIVIDED (a fraction, 0.5 = +50%)
        # while every school-specific sibling is in percent POINTS and
        # divided by 100. Positive increases damage taken, matching how all
        # 29 are authored.
        taken_mult = 1.0
        if hasattr(self, "get_status_stat_mod"):
            taken_mult += self.get_status_stat_mod("damage_taken_pct")
            if damage_type == "physical":
                taken_mult += self.get_status_stat_mod("physical_damage_taken_pct") / 100.0
            else:
                taken_mult += self.get_status_stat_mod("magic_damage_taken_pct") / 100.0
                taken_mult += self.get_status_stat_mod("spell_damage_taken_pct") / 100.0
                if isinstance(damage_type, str):
                    taken_mult += self.get_status_stat_mod(
                        f"{damage_type}_damage_taken_pct") / 100.0
        taken_mult = max(0.0, taken_mult)

        actual = max(1, int(amount * (1.0 - reduction) * level_mult * taken_mult))

        # THE SAME FIVE INTERCEPTION HOOKS THE PLAYER SIDE USES, in the same
        # order, from the shared StatusEffectMixin. Kyle, 8 Nov 2026: "I see
        # no reason bosses can't do some of them too. It'll allow for more
        # dungeon/raid boss variety."
        #
        # What this unlocks for encounter design, with no new mechanics:
        #   damage sharing      a boss soaking damage aimed at its adds, so
        #                       the adds have to die first
        #   death prevention    a boss held at 1 health once, so the kill
        #                       needs a second commitment
        #   reflect             a boss that punishes melee into a ranged phase
        #   low-health trigger  a boss that shields itself the first time it
        #                       drops below a threshold
        #   damage->shield      a boss that turns incoming magic into armour,
        #                       so the casters have to stop
        #
        # Every one is inert unless a status effect on this monster carries
        # the matching field, so the whole existing bestiary is untouched.
        actual = self._share_damage_out(actual, damage_type, attacker)
        actual = self._prevent_death(actual)
        self._convert_damage_to_shield(actual, damage_type)
        self._convert_damage_to_heal(actual, damage_type)
        self._arm_damage_hot(actual)

        actual = self._phase_cap(actual)
        if _fight_meter.LIVE is not None:
            _fight_meter.LIVE.dealt(attacker, min(actual, self.current_health))
        self.current_health = max(0, self.current_health - actual)
        if getattr(self, "_phase_due", False):
            self._enter_phase()

        self._reflect_damage(actual, damage_type, attacker)
        self._check_low_health_trigger()
        return actual

    # ------------------------------------------------------------------ phases
    #: what a new form brings with it (everything that makes it that creature and nothing the fight tracks)
    _FORM_ATTRS = ("name", "monster_type", "kit_id", "abilities", "max_health", "current_health", "base_armor",
                   "base_magic_resist", "base_fire_resist", "base_frost_resist", "base_nature_resist",
                   "base_shadow_resist", "base_arcane_resist", "base_holy_resist", "attack_power", "spell_power",
                   "max_mana", "current_mana", "resource_type", "speed", "turn_speed", "crit_chance",
                   "exp_reward_base", "dodge", "parry", "block_chance", "block_value", "is_boss", "row",
                   "_difficulty_health", "_difficulty_kind", "loot_ilvl_bonus", "loot_epic_chance")
    _creature_manager = None

    def _phase_cap(self, actual):
        """A blow that crosses the next phase's line stops on it, however big it was: Dathrohan doesn't die
        to the hit that tears his disguise off. The phase itself starts once the health is set."""
        phases = getattr(self, "phases", None) or []
        i = getattr(self, "phase_index", 0)
        if i >= len(phases) or actual <= 0 or self.max_health <= 0:
            return actual
        line = max(1, int(self.max_health * float(phases[i].get("at_pct", 0)) / 100.0))
        if self.current_health > line and self.current_health - actual <= line:
            self._phase_due = True
            return self.current_health - line
        return actual

    def _enter_phase(self):
        """Become the next phase: another creature ("into": name, level, kit, health and all, at its full
        health unless "keep_health" is set) or the same one fighting with another kit ("kit"). The combat log
        gets the phase's "text"."""
        self._phase_due = False
        ph = self.phases[self.phase_index]
        self.phase_index += 1
        if ph.get("into"):
            if Monster._creature_manager is None:
                from world.creature_manager import CreatureManager
                Monster._creature_manager = CreatureManager()
            new = Monster._creature_manager.spawn_creature(ph["into"], level=ph.get("level") or self.level,
                                                           zone_name=getattr(self, "spawn_zone", None))
            if new is None:
                raise KeyError(f"phase of '{self.name}' turns into '{ph['into']}', which isn't a creature")
            if getattr(self, "location_type", None):
                new.location_type = self.location_type
                from world.difficulty import apply_health
                apply_health(new)
            pct = self.current_health / max(1, self.max_health)
            self.former_names.append(self.name)
            for k in self._FORM_ATTRS:
                if hasattr(new, k):
                    setattr(self, k, getattr(new, k))
            if ph.get("keep_health"):
                self.current_health = max(1, int(self.max_health * pct))
            # a new body sheds what was on the old one
            self.active_effects = []
            self.status_effects = []
            # the new creature's own phases (if any) are what's left; its lines are shares of its own health
            self.phases = [dict(p) for p in getattr(new, "phases", None) or []]
            self.phase_index = 0
        if ph.get("kit"):
            kits = get_kits()
            if ph["kit"] not in kits:
                raise KeyError(f"phase kit '{ph['kit']}' for '{self.name}' isn't in ability_kits.json")
            tmp = Monster(self.name, self.monster_type, self.level, kit=ph["kit"])
            self.kit_id, self.abilities = tmp.kit_id, tmp.abilities
        if ph.get("text"):
            self._note_proc(ph["text"])

    def heal(self, amount):
        # Oroken's world turned over (combat/encounters/fallen_bluff.py): for two turns, healing him hurts him
        hurts = getattr(self, "_heal_hurts", 0)
        if hurts:
            self.current_health = max(0, self.current_health - int(amount * hurts))
            return
        # healing_taken_pct, same as Character.heal - recipient-side, percent
        # POINTS, negative being the anti-heal that almost every real use of
        # it is. Four talent procs apply one to their target and none of them
        # reached a monster before this.
        mult = 1.0
        if hasattr(self, "get_status_stat_mod"):
            mult += self.get_status_stat_mod("healing_taken_pct") / 100.0
        self.current_health = min(self.max_health,
                                  self.current_health + amount * max(0.0, mult))

    def restore_resources_between_turns(self):
        """Mana regen so long fights don't leave a caster permanently dry
        after its opening burst. Roughly 5% of pool per turn, matching the
        'casters get a handful of spells then fall back to autoattack'
        pacing the template data was written for."""
        if self.max_mana > 0:
            self.current_mana = min(
                self.max_mana, self.current_mana + max(1, int(self.max_mana * 0.05)))

    def get_exp_reward(self):
        return int(self.exp_reward_base * (1.0 + (self.level - 1) * 0.5))

    def choose_action(self, target):
        """
        Priority AI.

        Order:
          1. Heal when badly hurt.
          2. Phase abilities (hp_below gate: enrage / desperation) the moment they unlock.
          3. Apply a DoT the target isn't carrying yet (and, for ordinary mobs, plain
             debuffs / self-buffs - see below).
          4. Damage abilities: first any with a rider whose effect has lapsed (the hit
             that re-applies the buff/debuff), otherwise the biggest hit available.
          5. Basic attack.

        Bosses never spend a turn on a pure self-buff or debuff while they have an
        attack to throw: a "glorified punching bag" was exactly a boss that burned
        a third of its turns re-casting +20 Attack Power. Their buffs/debuffs ride
        on attacks (see MonsterAbility.rider); any plain one left in a kit is only
        cast in place of the basic attack.
        """
        basic = self.abilities[0]
        options = [a for a in self.abilities[1:] if a.is_available(self)]
        boss = getattr(self, "is_boss", False)

        # SILENCED: nothing but the basic attack. There was no silence in the engine at all
        # (only stun), so the two recruit abilities that interrupt and silence had nothing to
        # set. A silenced monster keeps swinging; it just cannot reach for anything in its
        # kit. (If the basic attack itself is unavailable the engine logs a hesitation.)
        if self.get_status_stat_mod("silenced") > 0:
            return basic

        hurt = self.current_health < self.max_health * 0.45
        for a in options:
            if a.kind == "heal" and hurt:
                return a

        for a in options:
            if a.hp_below is not None:
                return a

        # CALL FOR HELP BEFORE THROWING A PUNCH. A summon is worth a turn
        # precisely because the adds then take turns of their own, so it
        # wants to land early rather than as the thing a boss does once it
        # has run out of attacks. It still sits below the heal and the
        # phase gate - a boss about to die should save itself first - and
        # _summon's own max_alive cap stops this looping.
        for a in options:
            if a.kind == "summon":
                return a

        # A PURE SELF-BUFF IS NEVER THE OPENING MOVE, FOR ANYBODY.
        #
        # Bosses already had this rule - it was added when they were
        # "glorified punching bags" burning a third of their turns recasting
        # +20 Attack Power - and it was never extended to trash, so for every
        # non-boss the buff branch sat ABOVE the damage branch and fired on
        # turn one. Traced across 14 level-40 mobs: thirteen of fourteen
        # dealt zero damage on their first turn, every one of them a self-buff.
        #
        # Kyle, 7 Nov: "most dungeon mobs just shit out loot as they either
        # buff themselves for piddly shit then proceed to hit like a wet
        # noodle." The opening move of literally every normal mob in the game
        # was to preen at the party.
        #
        # The buffs are kept - they work and they are flavour - they just
        # fall through to the same place the boss rule puts them: cast when
        # there is no real attack available, below. Trash keeps its DoT and
        # debuff priority, which open a fight fine because they do something
        # to the player.
        for a in options:
            if a.kind == "dot" or (a.kind == "debuff" and not boss):
                recipient = self if a.self_only else target
                if not recipient.has_status_effect(a.effect_id):
                    return a

        damage_options = [a for a in options if a.kind == "damage"]
        if damage_options:
            lapsed = []
            for a in damage_options:
                if not a.rider:
                    continue
                recipient = self if a.rider.get("effect") == "buff" else target
                if not recipient.has_status_effect(a.rider_effect_id):
                    lapsed.append(a)
            if lapsed:
                return max(lapsed, key=lambda a: a.amount)
            return max(damage_options, key=lambda a: a.amount)

        # Buffs and debuffs land here for EVERYBODY now, not just bosses -
        # cast when there is no real attack to throw instead of ahead of one.
        # See the note above the dot/debuff branch.
        for a in options:
            if a.kind in ("buff", "debuff"):
                recipient = self if a.self_only else target
                if not recipient.has_status_effect(a.effect_id):
                    return a

        if basic.is_available(self):
            return basic

        # SLOT 0 IS NOT ALWAYS CASTABLE, and this used to be a bare
        # `return basic`. The fallback never asked is_available, so a slot 0
        # the monster could not afford was handed to the engine anyway,
        # execute_monster_action got (False, "... unavailable") back, and the
        # turn became "Shadow Corruption hesitates." - while an affordable
        # ability was sitting off cooldown in the same kit. Slot 0 costs mana
        # in 181 of 842 kits and nothing else in the game guarantees a free
        # swing, so this is not a theoretical gap: tools/audit_monster_combat.py
        # caught Shadow Corruption doing exactly that, holding 30 mana with
        # Corrupting Bolt at 42 and Decay at 23 both on the table.
        #
        # This is the same bug the pet AI had (its fallback returned hotbar
        # slot 0 without checking it was castable, which made one pet hesitate
        # every other turn), and it is fixed the same way.
        #
        # It can only ever replace a turn that was ALREADY a guaranteed
        # hesitate - every path above returns before reaching here, and this
        # branch is entered only when slot 0 itself is unavailable - so no
        # currently-working rotation changes. The kind ordering keeps the
        # replacement sensible rather than merely non-empty: throw a hit,
        # re-apply a DoT or debuff, and only then spend the turn on a buff or
        # a heal the priority list already declined (an unhurt monster
        # "healing" to full is a wasted turn too, just a noisier one).
        FALLBACK_ORDER = {"damage": 0, "dot": 1, "debuff": 2, "buff": 3, "heal": 4}
        castable = [a for a in self.abilities if a.is_available(self)]
        if castable:
            return min(castable,
                       key=lambda a: (FALLBACK_ORDER.get(a.kind, 9), -a.amount))

        # Genuinely nothing to cast. Returning basic keeps the existing
        # contract with execute_monster_action, which logs the hesitate - that
        # is an out-of-resources monster, which is a tuning question (see the
        # NOTHING CASTABLE section of tools/audit_monster_combat.py), not
        # something the AI can route around.
        return basic

    def decrement_all_cooldowns(self):
        for ability in self.abilities:
            ability.decrement_cooldown()
