"""Auto-Battle: recruits who play their own turns.

Kyle, 25 Dec 2026: "I'm curious if we could make recruits act on their own... so you don't need to play them. I can not stress enough
how this can be activated or deactivated. Since I'd never personally want my characters automatically controlled. But I know my friend does."

THE SWITCH. It's off, and there are two of them. The game's own is on the Menu ("Auto-Battle", saved on your character as
`auto_battle_allowed`), and until that's on nothing anywhere else even mentions it. With it on, each companion has a button of their
own on the Party screen (`auto_battle`), and those start off too. Your own character never has one, and neither has a friend's in co-op.
In a fight, click somebody's tag to play them yourself for the rest of it, and click it again to hand them back.

HOW THEY PLAY. It's the careful player out of the simulators that every fight in the game was fitted with (tools/sim_viability.py, "smart"),
playing by the same rules as you: the same abilities, costs, cooldowns, targets and bags. In order:
  1. a potion of their own when they're nearly dead or out of mana
  2. a tank takes back whatever has walked off it
  3. a cast that has to be stopped gets stopped; whoever's about to be hit hard braces, and gets shielded
  4. what the fight's asking for (combat/encounters hints: kill this one first, don't touch that, get her out)
  5. heals, worst off first; then cleansing, when nobody's in danger
  6. a mana tool, a defensive, a stun, a big cooldown on a big enemy
  7. the best attack they've got
When a boss asks the party a question it's still you who answers.

HOW GOOD THEY ARE: middling, on purpose. "I don't want auto to be better than players though. Can we... midline? Like sure, quests and shit,
perhaps. Some Dungeons. But if auto players can clear raids easily... maybe not." (Kyle, the same evening; the first version played every
hint in the game perfectly and beat the careful simulator.) So they miss things, the way people do: each of them notices a warning, a cast,
or a loose enemy only some of the time, and doesn't look again for a few turns. They press the wrong button sometimes, and they heal later than
a good healer would. It's worse in a heroic, and in a mythic or a raid they're out of their depth (SKILL). Nothing they do hits any softer. tools/sim_autoplay.py measures where that leaves them.
"""
import random

from combat.status_effects import EffectType

OFFENSIVE = {"damage", "spell_damage", "spell_dot", "dot", "ranged_damage", "damage_and_heal", "damage_and_restore_mana"}
RESTORATIVE = {"heal", "hot", "damage_and_heal", "damage_and_restore_mana"}
MITIGATION = {"damage_taken_pct", "physical_damage_taken_pct", "magic_damage_taken_pct", "spell_damage_taken_pct", "armor_pct", "armor",
              "block", "dodge", "parry", "block_value_pct", "max_health_pct"}
POWER = ("attack_power", "spell_power", "crit", "damage_pct", "damage_dealt", "haste", "strength", "agility", "intellect", "healing_power")
LOW_MANA, FULL_MANA = 0.25, 0.9
#: how good they are, by the kind of fight: how often each of them notices what it's asking for, how often they reach for one of their next
#: few best buttons instead of the best, the health a healer starts healing at, and how often they lose their head and only swing at something
SKILL = {"normal": (0.2, 0.35, 0.6, 0.0), "heroic": (0.12, 0.45, 0.55, 0.05), "raid": (0.03, 0.75, 0.45, 0.2)}
#: how many of their own turns go by before they look again, and the health that anybody else starts looking after themselves at
LOOK_AGAIN, SELF_AT = 3, 0.4
#: a member's own turns between two potions, and between two ordinary defensives
POTION_EVERY, DEFEND_EVERY = 6, 4
#: a companion only drinks out of the hero's bags while there are more than this many of that potion in the stack
LEAVES = 3
#: the form each druid fights in when no spell of theirs says so
SPEC_FORM = {"druid_balance": "moonkin", "druid_feral": "cat", "druid_guardian": "bear", "druid_restoration": "tree_of_life"}


# ------------------------------------------------------------------------------------------------ the switch
def allowed(player):
    """The game's own switch, on the Menu."""
    return bool(getattr(player, "auto_battle_allowed", False))


def allow(player, party, on):
    """Turn it on or off. Off puts everybody back in your hands, so turning it on again starts from nobody."""
    player.auto_battle_allowed = bool(on)
    if not on:
        for m in list(party.members) + list(getattr(party, "bench", []) or []):
            m.auto_battle = False


def can_have(member, player):
    """Only recruits, and only when the game's own switch is on: never your own character, never a friend's."""
    return allowed(player) and bool(getattr(member, "recruit_id", None) or getattr(member, "finder_guest", None)) and member is not player


def is_on(member, player):
    return can_have(member, player) and bool(getattr(member, "auto_battle", False))


def acting_auto(engine, actor):
    """This member's turn is theirs to take."""
    return is_on(actor, engine.player) and id(actor) not in getattr(engine, "_taken_back", ())


def take_back(engine, actor):
    """You play this one for the rest of the fight. A second time hands them back."""
    held = engine.__dict__.setdefault("_taken_back", set())
    held.symmetric_difference_update({id(actor)})
    return id(actor) in held


# ------------------------------------------------------------------------------------------------ reading a character
def _mods(a):
    return getattr(a, "stat_mods", None) or {}


def _live(who):
    return {getattr(e, "effect_id", None) for e in who._effects()} if hasattr(who, "_effects") else set()


def _frac(who):
    return who.current_health / max(1, who.health)


def _per_turn(char, a):
    """What one turn of this attack is worth: its whole number for a hit, three quarters of it for something over time, by the time and energy it takes."""
    ev, dur, et = getattr(a, "effect_value", 0) or 0, getattr(a, "duration", 0) or 0, getattr(a, "effect_type", "")
    per = ev * 0.75 if dur > 1 and et in ("dot", "spell_dot") else (ev if et in ("damage", "spell_damage") or dur <= 1 else ev / dur)
    bonus = 0.0
    try:
        bonus = float(char.get_talent_effect(f"ability_{a.ability_id}_damage", 0.0) or 0.0) + float(a._school_damage_bonus(char) or 0.0)
    except Exception:                                               # noqa: BLE001 - an ability with no school to ask about
        pass
    turns = getattr(a, "cast_speed", 1.0) or 1.0
    if getattr(getattr(a, "resource_type", None), "value", "") == "energy" and (a.cost or 0) > 0:
        turns = max(turns, a.cost / float(getattr(char, "ENERGY_PER_TURN", 25) or 25))
    return per * (1.0 + bonus) / turns


def _weight(a):
    return sum(abs(v) for k, v in _mods(a).items() if k in MITIGATION and isinstance(v, (int, float))) + (getattr(a, "absorb_pct_max_health", 0) or 0) * 100 \
        + (getattr(a, "absorb", 0) or 0) / 20.0


class Kit:
    """What somebody can do, sorted into jobs. Made at the start of a fight, and again when they change form."""

    def __init__(self, char, role):
        self.form = getattr(char, "current_form", None)
        learned = char.get_learned_abilities()
        needed = set()
        for a in learned:
            rf = getattr(a, "requires_form", None)
            needed.update(rf if isinstance(rf, (list, tuple)) else [rf] if rf else [])

        def usable(a):
            if self.form is None:
                return True
            from combat.abilities import ResourceType
            from combat.forms import resource_for_form
            if resource_for_form(self.form) in (None, ResourceType.MANA):
                return True
            rf = getattr(a, "requires_form", None)
            return self.form in (rf if isinstance(rf, (list, tuple)) else [rf]) or a.ability_id.endswith("_attack")
        self.heals = [a for a in learned if a.effect_type in RESTORATIVE and getattr(a, "target_type", None) != "pet" and usable(a)]
        self.heals.sort(key=lambda a: -((getattr(a, "heal_value", 0) or a.effect_value or 0) / (getattr(a, "cast_speed", 1.0) or 1.0)))
        attacks = [a for a in learned if a.effect_type in OFFENSIVE]
        attacks = [a for a in attacks if usable(a)] or attacks
        if role == "tank" or _is_melee(char):
            attacks = [a for a in attacks if not getattr(a, "requires_ranged_weapon", None)] or attacks
        attacks.sort(key=lambda a: -_per_turn(char, a))
        attacks.sort(key=lambda a: getattr(a, "tide", None) != "break")
        self.attacks = attacks
        own = [a for a in learned if a.effect_type == "buff" and getattr(a, "target_type", None) in (None, "self")]
        stances = [a for a in own if getattr(a, "exclusive_group", None) or getattr(a, "shapeshift_form_id", None) in needed]
        self.defensives = sorted([a for a in own if a not in stances and _weight(a) > 0 and usable(a)
                                  and (_mods(a).get("damage_taken_pct", 0) or 0) <= 0], key=lambda a: -_weight(a))
        self.cooldowns = [a for a in own if a not in stances and a not in self.defensives and (getattr(a, "cooldown", 0) or 0) >= 5 and usable(a)
                          and any(p in k and isinstance(v, (int, float)) and v > 0 for k, v in _mods(a).items() for p in POWER)]
        self.mana = [a for a in learned if (a.effect_type == "restore_resource" and getattr(getattr(a, "restore_resource_type", None), "value",
                                            getattr(a, "restore_resource_type", None)) in (None, "mana"))
                     or (a.effect_type == "buff" and _mods(a).get("mp5") and not getattr(a, "exclusive_group", None))]
        self.breaks = sorted([a for a in learned if getattr(a, "target_type", "enemy") in (None, "enemy", "single_enemy", "enemy_aoe", "all_enemies")
                              and (getattr(a, "is_stun", False) or _mods(a).get("silenced") or (_mods(a).get("hit_chance_spell", 0) or 0) <= -50)],
                             key=lambda a: getattr(a, "cooldown", 0) or 0)
        self.taunts = [a for a in learned if _mods(a).get("taunt")]
        self.dispels = [a for a in learned if a.effect_type == "dispel"]
        self.revives = [a for a in learned if a.effect_type == "revive"]


def _is_melee(char):
    """Whoever swings what they're holding, by their basic attack."""
    basic = char.ability_book.get_ability(char.get_basic_attack_id() or "") if hasattr(char, "get_basic_attack_id") else None
    return basic is not None and not getattr(basic, "requires_ranged_weapon", None)


def kind_of(engine):
    """normal, heroic, or raid (which is a mythic, a leviathan and the end of the world's bosses too)."""
    kind = engine.__dict__.get("_auto_kind")
    if kind is None:
        from combat.encounters.raid import RaidBoss, RaidTrash
        from world import heroic, mythic
        hard = any(isinstance(s, (RaidBoss, RaidTrash)) for s in getattr(engine, "_encounters", None) or [])
        kind = engine.__dict__["_auto_kind"] = "raid" if hard or mythic.active() else "heroic" if heroic.active() else "normal"
    return kind


# ------------------------------------------------------------------------------------------------ taking a turn
class Turn:
    """One turn for one recruit, by the same calls the combat screen makes."""

    def __init__(self, engine, actor):
        from combat import encounters
        from combat.encounters.base import is_removed
        from combat.party_role import role_of
        self.engine, self.actor, self.role = engine, actor, role_of(actor)
        kit = actor.__dict__.get("_auto_kit")
        if kit is None or kit[0] is not engine or kit[1].form != getattr(actor, "current_form", None):
            kit = actor.__dict__["_auto_kit"] = (engine, Kit(actor, self.role))
        self.kit = kit[1]
        self.notice, self.slip, self.heal_at, self.panic = SKILL[kind_of(engine)]
        self.allies = [c for c in engine.living_allies() if not is_removed(c)] or [actor]
        self.people = [c for c in self.allies if hasattr(c, "ability_book") and c not in engine.pets] or [actor]
        self.foes = engine.enemies_in_reach(actor)
        self.hurt = min(self.people, key=_frac)
        self.memo = actor.__dict__.setdefault("_auto_memo", {})
        if self.memo.get("engine") is not engine:
            self.memo.clear()
            self.memo.update(engine=engine, turn=0)
        self.memo["turn"] += 1
        self.turn = self.memo["turn"]
        try:
            self.asked = self._spotted(encounters.hints(engine))
        except Exception:                                           # noqa: BLE001 - a hint is a help, never a reason to stop
            self.asked = {}

    def _spotted(self, hints):
        """What the fight's asking for, less whatever this one hasn't noticed."""
        out = {}
        for k, v in hints.items():
            if isinstance(v, (list, tuple)):
                v = [x for x in v if self.noticed(k, x[0] if isinstance(x, tuple) else x)]
            elif isinstance(v, dict):
                v = v if self.noticed(k) else {}
            elif v is not None and not self.noticed(k, None if isinstance(v, str) else v):
                v = None
            out[k] = v
        return out

    # ---- casting, by the player's own rules
    def cast(self, ability, target):
        """True when it went off. A free one leaves the turn with them (self.done says whether it's over)."""
        if (getattr(ability, "turns_remaining", 0) or 0) > 0:
            return False
        kind = getattr(ability, "target_type", "enemy")
        if kind in ("self", "pet"):
            target = self.actor
        elif kind == "party":
            target = self.engine.living_allies() or [self.actor]
        elif kind == "all_enemies":
            target = self.foes
        elif kind in ("enemy", "enemy_aoe", None, "single_enemy"):
            from combat import rows
            can = rows.reachable(self.actor, ability, self.foes) if kind != "enemy_aoe" else [
                f for f in self.foes if rows.row_of(f) in rows.targetable_rows(self.actor, ability, self.foes)]
            if target not in can:
                if not can or kind != "enemy_aoe":
                    return False
                target = can[0]
        if not target:
            return False
        return bool(self.engine.execute_ability(self.actor, ability.ability_id, target)[0])

    def noticed(self, what, who=None):
        """Whether this one's spotted it. They get one look, and then not another for LOOK_AGAIN turns."""
        seen = self.memo.setdefault("seen", {})
        key = (what, id(who))
        if key not in seen or self.turn - seen[key][1] >= LOOK_AGAIN:
            seen[key] = (random.random() < self.notice, self.turn)
        return seen[key][0]

    def first(self, abilities, target):
        abilities = list(abilities)
        if len(abilities) > 1 and random.random() < self.slip:
            i = random.randrange(1, min(4, len(abilities)))
            abilities.insert(0, abilities.pop(i))
        return any(self.cast(a, target) for a in abilities)

    @property
    def done(self):
        return self.engine.current_actor is not self.actor or not self.engine.is_active

    # ---- the jobs, in order
    def play(self):
        if self.panic and random.random() < self.panic and self.foes:
            basic = self.actor.ability_book.get_ability(self.actor.get_basic_attack_id() or "")
            if basic is not None and self.cast(basic, random.choice(self.foes)) and self.done:
                return
        self.potion()
        self.bandage()
        for job in (self.tank, self.stop_a_cast, self.brace, self.asked_for, self.heal, self.cleanse, self.raise_up, self.stay_alive, self.fight):
            for _ in range(3):                                      # a free action leaves the turn with them: go round again
                if self.done:
                    return
                if not job():
                    break
        if not self.done:
            self.engine.execute_defend(self.actor)

    def potion(self):
        """Out of their own bags, and only the ordinary kind."""
        if self.turn - self.memo.get("potion", -99) < POTION_EVERY or getattr(self.engine, "_unmapped_no_consumables", False):
            return False
        a = self.actor
        kind = "health_potion" if _frac(a) < 0.35 else "mana_potion" if getattr(a, "mana", 0) and a.current_mana < a.mana * 0.2 else None
        if kind is None:
            return False
        from entities.consumable import Consumable
        shared = []
        hero = getattr(getattr(self.engine, "party", None), "player", None)
        if getattr(a, "recruit_id", None) and hero is not None and hero is not a:          # the party's potions are in the hero's bags, and they leave the last few for the hero
            shared = [c for c in hero.consumables if c.quantity > LEAVES]
        bags = [c for c in shared + list(a.consumables) + [s for s in list(a.hotbar) + list(getattr(a, "extra_slots", []) or []) if isinstance(s, Consumable)]
                if c.consumable_type == kind and c.quantity > 0 and c.can_use(a)]
        if not bags:
            return False
        pot = max(bags, key=lambda c: c.restore_amount(a.level))
        if not pot.use(a, self.engine.combat_log):
            return False
        self.memo["potion"] = self.turn
        a.consumable_cooldown = pot.cooldown_seconds
        if pot.quantity <= 0:
            if pot in a.consumables:
                a.consumables.remove(pot)
            for bar in (a.hotbar, getattr(a, "extra_slots", None) or []):
                for i, s in enumerate(bar):
                    if s is pot:
                        bar[i] = None
        return True

    def bandage(self):
        """Theirs, or the party's out of the hero's bags (31 Dec 2026). It goes on whoever's hurt worst, and it doesn't take the turn."""
        if getattr(self.engine, "_unmapped_no_consumables", False):
            return False
        a = self.actor
        party = [m for m in self.engine.living_allies() if m not in self.engine.pets]
        low = [m for m in party if _frac(m) < 0.6]
        if not low or min(_frac(m) for m in low) >= 0.5 and len(low) < 3:
            return False
        from entities.consumable import Consumable
        hero = getattr(getattr(self.engine, "party", None), "player", None)
        shared = [c for c in hero.consumables if c.quantity > LEAVES] if getattr(a, "recruit_id", None) and hero is not None and hero is not a else []
        bags = [c for c in shared + list(a.consumables) + [s for s in list(a.hotbar) + list(getattr(a, "extra_slots", []) or []) if isinstance(s, Consumable)]
                if c.consumable_type == "bandage" and c.quantity > 0 and c.can_use(a, party) and any(m in low for m in c.bandages(a, party))]
        if not bags:
            return False
        # a kit when three of them need it, and one good bandage when it's one
        roll = max(bags, key=lambda c: (c.effect_value or 0) * (sum(m in low for m in c.bandages(a, party))))
        if not roll.use(a, self.engine.combat_log, party=party):
            return False
        if roll.quantity <= 0:
            for bag in (a.consumables, getattr(hero, "consumables", None) or []):
                if roll in bag:
                    bag.remove(roll)
            for bar in (a.hotbar, getattr(a, "extra_slots", None) or []):
                for i, s in enumerate(bar):
                    if s is roll:
                        bar[i] = None
        return True

    def tank(self):
        if self.role != "tank":
            return False
        want = self.asked.get("taunt")
        loose = [want] if want is not None and want.is_alive() else []
        loose += [f for f in self.foes if self.engine._aggro.get(f) not in (None, self.actor) and f not in loose]
        return any(self.noticed("loose", f) and self.first(self.kit.taunts, f) for f in loose)

    def stop_a_cast(self):
        from combat.windup import winding
        for f in [f for f in self.foes if winding(f) and self.noticed("cast", f)] + list(self.asked.get("interrupt", [])):
            held = getattr(f, "_windup", None)
            if f.is_alive() and not (held and held.get("kind") == "cast") and self.first(self.kit.breaks, f):
                return True
        return False

    def brace(self):
        from combat.boss_tricks import bracing_on
        from combat.encounters.base import braced, is_defensive
        coming = [t for t in (bracing_on(f) for f in self.foes) if t is not None and t.is_alive() and self.noticed("crush", t)]
        coming += [a for a in self.asked.get("defend", []) if a.is_alive() and a not in coming]
        if self.actor in coming and not braced(self.actor) and self.first(self.kit.defensives, self.actor):
            return True
        others = [a for a in coming + list(self.asked.get("save", [])) if a is not self.actor and a.is_alive() and not braced(a)]
        if _frac(self.hurt) < 0.4 and self.hurt not in others:
            return False                                            # somebody needs a heal more than somebody else needs a shield
        for ally in others:
            shields = [a for a in self.actor.get_learned_abilities() if getattr(a, "target_type", None) == "ally" and is_defensive(a)]
            if self.first(shields, ally) or (self.role == "healer" and _frac(ally) < 0.95 and self.first(self.kit.heals, ally)):
                return True
        return False

    def asked_for(self):
        """Hold off, heal somebody out of a mouth, leave that one alone."""
        h = self.asked
        if self.role == "healer":
            for ally in h.get("mend", []):
                if ally.is_alive() and self.first([a for a in self.kit.heals if a.effect_type != "absorb"], ally):
                    return True
            foe = h.get("mend_foe")
            if foe is not None and _frac(self.hurt) > 0.55 and self.first(self.kit.heals, foe):
                return True
        if h.get("hold") == "attack" or self.actor in (h.get("hold_for") or []):
            if _frac(self.hurt) < 0.98 and self.first(self.kit.heals, self.hurt):
                return True
            self.engine.execute_defend(self.actor)
            return True
        return False

    def heal(self):
        line = self.heal_at if self.role == "healer" else SELF_AT
        if _frac(self.hurt) >= line or not (self.role == "healer" or self.hurt is self.actor):
            return False
        heals = self._not_again(self.kit.heals)
        low = [c for c in self.people if _frac(c) < line]
        if len(low) >= 3:                                           # three of them down: something for everybody first
            wide = [a for a in heals if getattr(a, "target_type", None) == "party"]
            if self.first(wide, self.hurt):
                return True
        if _frac(self.hurt) < 0.5:                                  # it has to land now
            heals = sorted(heals, key=lambda a: a.effect_type == "hot")
        live = _live(self.hurt)
        return self.first([a for a in heals if not (a.effect_type == "hot" and a.ability_id in live)], self.hurt)

    def cleanse(self):
        if not self.kit.dispels or _frac(self.hurt) < 0.5:
            return False
        want = [(a, s) for a, s in self.asked.get("dispel", []) if a.is_alive()]
        for c in sorted(self.people, key=_frac):
            for e in list(getattr(c, "active_effects", []) or []):
                if getattr(e, "dispel_type", None) and self.noticed("illness", e) and e.effect_type in (EffectType.DEBUFF, EffectType.DOT) and (self.role == "healer" or c is self.actor):
                    want.append((c, e.dispel_type))
        for ally, school in want:
            for a in self.kit.dispels:
                dt = getattr(a, "dispel_type", None)
                if school in (dt if isinstance(dt, (list, tuple)) else [dt]) and self.cast(a, ally):
                    return True
        return False

    def raise_up(self):
        if not self.kit.revives or _frac(self.hurt) < 0.6:
            return False
        fallen = [m for m in self.engine.party.members if not m.is_alive()]
        return any(self.first(self.kit.revives, m) for m in fallen)

    def stay_alive(self):
        a = self.actor
        if getattr(a, "mana", 0) and a.current_mana < a.mana * LOW_MANA:
            live = _live(a)
            if self.first([m for m in self.kit.mana if m.ability_id not in live], a):
                return True
        big = any(getattr(f, "is_boss", False) for f in self.foes)
        # a tank keeps the big one for the hit that it can see coming, and only panics under 30%
        floor = 0.3 if self.role == "tank" and big else SELF_AT
        if _frac(a) < floor and self.turn - self.memo.get("defend", -99) >= DEFEND_EVERY and self.first(self.kit.defensives, a):
            self.memo["defend"] = self.turn
            return True
        return False

    def _not_again(self, abilities):
        seen = (self.asked.get("not") or {}).get(self.actor)
        return [a for a in abilities if a.ability_id != seen] or abilities

    def _order(self):
        """Who to hit: what's asked for, then what the tank's on, then the weakest."""
        h, a = self.asked, self.actor
        mine = (h.get("mine") or {}).get(a)
        foes = [f for f in self.foes if f not in h.get("leave", []) or f is mine] or list(self.foes)
        if h.get("hold") == "boss":
            foes = [f for f in foes if not getattr(f, "is_boss", False)]
        focus = [f for f in ([mine] if mine else []) + list(h.get("focus", [])) if f in foes]
        rest = [f for f in foes if f not in focus]
        if self.role == "tank":
            rest.sort(key=lambda f: not getattr(f, "is_boss", False))
        else:
            tanks = [m for m in self.people if m is not a and _tanking(m)]
            rest.sort(key=lambda f: (bool(tanks) and self.engine._aggro.get(f) not in tanks, f.current_health))
        return focus + rest

    def fight(self):
        foes = self._order()
        if not foes:
            return _frac(self.hurt) < 0.98 and self.first(self.kit.heals, self.hurt)
        attacks = self._not_again(self.kit.attacks)
        if self.asked.get("hold") == "spells":
            from combat.encounters.base import is_spell
            attacks = [a for a in attacks if not is_spell(a)]
        elif self.asked.get("hold") == "fire":
            from combat.encounters.batch3_north import is_fire
            attacks = [a for a in attacks if not is_fire(a)]
        if self.asked.get("dot") in foes:
            attacks = sorted(attacks, key=lambda a: a.effect_type not in ("dot", "spell_dot"))
        foe = foes[0]
        big = getattr(foe, "is_boss", False)
        if ((big and _frac(foe) > 0.15) or len(foes) >= 4) and self.noticed("moment", foe):
            live = _live(self.actor)
            if self.first([c for c in self.kit.cooldowns if c.ability_id not in live], self.actor):
                return True
        if not big and self._stun(attacks, foe):                    # a boss's stun is kept for the cast that has to be stopped
            return True
        if self.actor.char_class == "Legionnaire":                  # what he does next goes by his Force, a draw, and what's on the ground
            from combat.force import next_moves
            book = {x.ability_id: x for x in self.actor.get_learned_abilities()}
            moves = [book[i] for i in next_moves(self.actor, foes) if i in book]
            if self.asked.get("hold") is None and self.first(moves, foe):
                return True
        if len(foes) >= 3:                                          # a crowd: whatever hits all of them, before the biggest single hit
            crowd = [a for a in attacks if getattr(a, "target_type", None) in ("enemy_aoe", "all_enemies")]
            if self._hit(crowd, foe):
                return True
        return any(self._hit(attacks, f) for f in foes)

    def _hit(self, attacks, foe):
        live = _live(foe)
        return self.first([a for a in attacks if not (a.effect_type in ("dot", "spell_dot") and a.ability_id in live)], foe)

    def _stun(self, attacks, foe):
        if getattr(foe, "is_stunned", False):
            return False
        from combat.status_effects import STUN_DR_WINDOW
        now = getattr(foe, "_turns_taken", 0)
        if len([t for t in (getattr(foe, "_stun_history", None) or []) if now - t < STUN_DR_WINDOW]) >= 2:
            return False
        return self.first([a for a in attacks if getattr(a, "is_stun", False)], foe)


def _tanking(member):
    from combat.party_role import is_tanking
    try:
        return is_tanking(member)
    except Exception:                                               # noqa: BLE001
        return False


def take_turn(engine, actor):
    """Play this member's whole turn. Whatever goes wrong, the fight goes on: at worst they wait."""
    try:
        Turn(engine, actor).play()
    except Exception as exc:                                        # noqa: BLE001 - one recruit's bad idea never stops a fight
        print(f"{actor.name} couldn't decide: {type(exc).__name__}: {exc}")
        if engine.current_actor is actor and engine.is_active:
            engine.execute_defend(actor)


# ------------------------------------------------------------------------------------------------ before a fight
def get_ready(party):
    """The stances, forms and long blessings that somebody playing them would've put up on the walk, at the price they'd have paid for them."""
    from combat.party_role import role_of
    alone = [m for m in party.members if is_on(m, party.player) and m.is_alive()]
    for m in alone:
        role = role_of(m)
        _bless(m, party)
        _stances(m, role)


def _cast_outside(member, ability, target):
    try:
        return bool(ability.use(member, target, in_combat=False)[0])
    except Exception:                                               # noqa: BLE001
        return False


def _bless(m, party):
    for a in m.get_learned_abilities():
        if a.effect_type != "buff" or getattr(a, "target_type", None) not in ("party", "ally") or getattr(a, "buff_scope", None) not in ("raid", "party"):
            continue
        need = [t for t in party.members if t.is_alive() and a.ability_id not in _live(t) and a.name not in {getattr(e, "name", None) for e in t._effects()}]
        if not need:
            continue
        if a.target_type == "party":
            _cast_outside(m, a, [t for t in party.members if t.is_alive()])
        else:
            for t in need:
                _cast_outside(m, a, t)


def _stances(m, role):
    from combat.tank_stance import TANK_FORMS
    from entities.proficiency import active_spec
    learned = m.get_learned_abilities()
    spec = active_spec(m)
    forms = [a for a in learned if getattr(a, "shapeshift_form_id", None)]
    form = None
    if forms:
        tank_forms = [a.shapeshift_form_id for a in forms if a.shapeshift_form_id in TANK_FORMS]
        if role == "tank" and tank_forms:
            form = "dire_bear" if "dire_bear" in tank_forms else tank_forms[0]
        else:
            own = [a for a in learned if spec and spec in (getattr(a, "specs", None) or ())]
            form = next((a.shapeshift_form_id for a in own if getattr(a, "shapeshift_form_id", None)), None) or SPEC_FORM.get(spec)
            if form is None:
                count = {}
                for a in own:
                    rf = getattr(a, "requires_form", None)
                    for f in (rf if isinstance(rf, (list, tuple)) else [rf] if rf else []):
                        count[f] = count.get(f, 0) + 1
                form = max(count, key=count.get) if count else None
    if getattr(m, "current_stance", None) is not None and role == "tank" and m.current_stance != "defensive":
        m.set_stance("defensive", free=True)
    if role == "tank" and not getattr(m, "tank_stance", None):
        for a in learned:
            if a.effect_type == "tank_stance" and _cast_outside(m, a, m):
                break
    # one from each group they've got nothing up from: their own spec's first
    groups = {}
    for a in learned:
        if a.effect_type == "buff" and getattr(a, "target_type", None) in (None, "self") and getattr(a, "exclusive_group", None) \
                and not getattr(a, "shapeshift_form_id", None):
            groups.setdefault(a.exclusive_group, []).append(a)
    from ui.hand_picker import cast_on_hand, needs_hand_pick
    for options in groups.values():
        live, names = _live(m), {getattr(e, "name", None) for e in m._effects()}
        if any(a.ability_id in live or a.name in names for a in options):
            continue
        for a in sorted(options, key=lambda a: not (spec and spec in (getattr(a, "specs", None) or ()))):
            if cast_on_hand(a, "main", lambda a=a: _cast_outside(m, a, m)) if needs_hand_pick(m, a) else _cast_outside(m, a, m):
                break
    if form and getattr(m, "current_form", None) != form:
        for a in forms:
            if a.shapeshift_form_id == form and _cast_outside(m, a, m):
                break
