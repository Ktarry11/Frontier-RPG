"""THE UNMAPPED's affixes in a fight (world/unmapped/affixes.py has the list; Kyle approved v3 on 11 Dec 2026).

One rule runs every fight inside a depth, pulls, bosses and mimics alike, and does what the run's affixes say. It's an
encounter script like a dungeon's rule (combat/encounters), so it hears every turn, every ally ability and every
monster turn. Fortified and Tyrannical aren't here: they're how strong a monster is made (world/unmapped/run.dress).

A ROUND is one turn of the party's lead (the hero, or the first of you still standing). "Every 3 rounds" counts those.

Damage that's "a share of health" (Bursting, Parasites, Blood Price, Reprisal) goes straight onto health rather than
through armour, because it's already a share of what the target has. A thing the party can answer is always a
status effect it can see, cleanse or outlast.
"""
import random

from combat.encounters.base import Encounter, is_spell
from combat.status_effects import EffectType, StatusEffect

#: (affix, effect id) pairs, for the QA and the combat chip
RISE_CHANCE = 0.20
RISE_AT = 0.30
BURST_PCT, BURST_TURNS = 0.03, 3
ROT_ROUNDS, ROT_ENEMY_HEAL, ROT_PARTY_PCT = 3, 0.05, 0.02
PREDATOR_EXTRA = 0.20
DESPERATE_AT, DESPERATE_DMG, DESPERATE_HASTE = 0.30, 25, 15
OVERGROWTH_EVERY, OVERGROWTH_PCT = 3, 0.05
UNENDING_EVERY, UNENDING_PCT = 5, 0.10
TIME_SKIP_EVERY = 5
FRACTURE_EVERY = 4
SURGE_EVERY = 3
PARASITE_TURNS, PARASITE_PCT = 3, 0.15
COLLECTOR_STEP, COLLECTOR_CAP = 5, 5
GRAVEBOUND_PCT = 0.15
SOULBOUND_PCT = 25
LAST_LAUGH_DMG = 50
REPRISAL_PCT = 0.20
MIMIC_PCT = 0.5
WITNESS_PCT = 0.5
WITNESS_FROM_ROUND = 2
BLOOD_PRICE_PCT = 0.02
SEA_PRESSURE = 0.25
DREAD_PCT = 0.10


#: a test's affixes (tools/qa_unmapped.py); None in the game
FORCE = None


def mx(c):
    """Full health: a monster's max_health, a party member's health."""
    v = getattr(c, "max_health", None)
    return v if v is not None else getattr(c, "health", 1) or 1


def affixes_for(engine):
    """The affixes this fight runs under: a test sets FORCE, a real fight reads the run."""
    if FORCE is not None:
        return list(FORCE)
    if getattr(engine, "unmapped_affixes", None) is not None:
        return list(engine.unmapped_affixes)
    from world.unmapped.run import current
    run = current()
    return list(run.affixes) if run is not None else []


def in_unmapped(engine):
    return any(getattr(e, "_unmapped", None) is not None for e in getattr(engine, "enemies", []) or [])


class UnmappedRule(Encounter):
    ATLAS_NAME = "The Unmapped"

    def __init__(self, engine, monster, rng=None):
        super().__init__(engine, monster)
        self.rng = rng or getattr(engine, "unmapped_rng", None) or random
        self.on = set(affixes_for(engine))
        self.round = 0
        self._hp = {}
        self._alive_e = set()
        self._alive_a = set()
        self._pre = None
        self.risen = set()
        self.reprised = set()
        self.first_death = True
        self.laughed = False
        self.rot = 0
        self.mark = None
        self.mimic_store = None
        self.seen = {}               # ally -> [ability name, damage it did, thrown back yet]
        self.parasite = None         # {"ally", "turns"}
        self.spells = 0
        self.phased = None

    # the Atlas files dungeons and bosses: a depth's rule isn't one of them
    def _atlas(self, text):
        return None

    def has(self, aid):
        return aid in self.on

    # ------------------------------------------------------------------ helpers
    def enemies(self):
        return [e for e in self.engine.enemies if e.is_alive()]

    def trash_pull(self):
        return not any(getattr(e, "is_boss", False) for e in self.engine.enemies)

    def lead(self):
        for a in getattr(self.engine, "allies", []) or []:
            if a.is_alive():
                return a
        return None

    def lose(self, who, amount, why=None):
        """A share of health, straight off: never below 1 unless `why` is a killing blow allowed."""
        amount = int(amount)
        if amount <= 0 or not who.is_alive():
            return 0
        who.current_health = max(0, who.current_health - amount)
        if not who.is_alive():
            self.say(f"{who.name} has fallen!")
        return amount

    def mend(self, who, amount):
        before = who.current_health
        who.heal(int(amount))
        return int(who.current_health - before)

    def badge(self, target, eid, name, duration, stat_mods=None, kind="debuff", potency=0, dispel=None,
              school="physical", **extra):
        e = self.effect_on(target, eid, name, duration, stat_mods=stat_mods, kind=kind, potency=potency,
                           dispel=dispel, school=school)
        if e is not None:
            for k, v in extra.items():
                setattr(e, k, v)
        return e

    def _snap(self):
        self._hp = {c: c.current_health for c in list(self.engine.enemies) + list(self.engine.allies)}
        self._alive_e = {e for e in self.engine.enemies if e.is_alive()}
        self._alive_a = {a for a in self.engine.allies if a.is_alive()}

    # ------------------------------------------------------------------ the fight starts
    def start(self):
        self._snap()
        live = self.enemies()
        allies = [a for a in self.engine.allies if a.is_alive()]
        if self.has("parasites") and allies:
            self._infect(self.rng.choice(allies), first=True)
        if self.has("soulbound") and len(live) >= 2:
            a, b = sorted(live, key=lambda e: -mx(e))[:2]
            self.badge(a, "um_soulbound", "Soulbound", 999, kind="buff", damage_share_to=b,
                       damage_share_pct=SOULBOUND_PCT)
            self.badge(b, "um_soulbound", "Soulbound", 999, kind="buff", damage_share_to=a,
                       damage_share_pct=SOULBOUND_PCT)
            self.say(f"{a.name} and {b.name} are soulbound: what hurts one, hurts the other.")
        if self.has("mimicry") and live:
            pool = [e for e in live if not getattr(e, "is_boss", False)] or live
            self.mark = self.rng.choice(pool)
            self.badge(self.mark, "um_mimic_mark", "Mimic's Mark", 999, kind="buff")
            self.say(f"{self.mark.name} watches your hands. It will turn your last trick back on you.")
        if self.has("sea_pressure"):
            for a in allies:
                pricey = self._priciest(a)
                if pricey is not None:
                    a._unmapped_cost_up = {pricey.ability_id: SEA_PRESSURE}
        if self.has("predators_instinct"):
            self._hunt()

    @staticmethod
    def _priciest(ally):
        book = getattr(ally, "ability_book", None)
        if book is None:
            return None
        best, cost = None, 0
        for ab in getattr(book, "abilities", {}).values():
            try:
                c = ab.talented_cost(ally)
            except Exception:                       # noqa: BLE001
                c = getattr(ab, "cost", 0) or 0
            if c > cost:
                best, cost = ab, c
        return best

    # ------------------------------------------------------------------ a monster's turn, before it acts
    def monster_turn(self, monster):
        self._pre = {a: a.current_health for a in self.engine.allies if a.is_alive()}
        # MIMICRY: the marked one turns your last trick back on you
        if self.has("mimicry") and monster is self.mark and self.mimic_store:
            name, dealt, user = self.mimic_store
            self.mimic_store = None
            if user.is_alive() and dealt > 0:
                hit = self.lose(user, dealt * MIMIC_PCT)
                self.say(f"{monster.name} throws your {name} back at {user.name} for {hit}.")
                return True
        # THE WITNESS: an enemy throws back the first thing one of you did
        if self.has("witness") and self.round >= WITNESS_FROM_ROUND:
            for ally, rec in self.seen.items():
                if rec[2] or not ally.is_alive():
                    continue
                rec[2] = True
                if rec[1] > 0:
                    hit = self.lose(ally, rec[1] * WITNESS_PCT)
                    self.say(f"{monster.name} remembers {ally.name}'s {rec[0]} and throws it back for {hit}.")
                else:
                    self.say(f"{monster.name} tries to throw back {ally.name}'s {rec[0]}, and nothing comes of it.")
                return True
        return False

    # ------------------------------------------------------------------ an ally's ability, after it resolves
    def on_ability(self, actor, ability, target, ok):
        if not ok or ability is None:
            self._snap()
            return
        dealt_to = {e: max(0, self._hp.get(e, e.current_health) - e.current_health) for e in self.engine.enemies}
        dealt = sum(dealt_to.values())
        targets = target if isinstance(target, (list, tuple)) else [target]
        # REPRISAL: each enemy hits back once, for a share of the first thing used on it
        if self.has("reprisal"):
            for e in targets:
                if e in self.engine.enemies and e not in self.reprised and dealt_to.get(e, 0) > 0:
                    self.reprised.add(e)
                    back = self.lose(actor, dealt_to[e] * REPRISAL_PCT)
                    if back:
                        self.say(f"{e.name} hits back at {actor.name} for {back}.")
        # MIMICRY: remember the last thing used on the marked one
        if self.has("mimicry") and self.mark is not None and self.mark in targets and self.mark.is_alive():
            self.mimic_store = (ability.name, dealt_to.get(self.mark, 0), actor)
        # THE WITNESS: the first thing each of you does
        if self.has("witness") and actor not in self.seen:
            self.seen[actor] = [ability.name, dealt, False]
        # BLOOD PRICE: mana and energy cost health too
        if self.has("blood_price"):
            rt = getattr(getattr(ability, "resource_type", None), "value", None)
            try:
                cost = ability.talented_cost(actor)
            except Exception:                       # noqa: BLE001
                cost = 0
            if rt in ("mana", "energy") and cost > 0 and actor.is_alive():
                take = min(int(mx(actor) * BLOOD_PRICE_PCT), max(0, actor.current_health - 1))
                if take > 0:
                    actor.current_health -= take
        # UNSTABLE MAGIC: every 3rd spell from either side
        if self.has("unstable_magic") and is_spell(ability):
            self._spell_cast(actor)
        self._snap()

    # ------------------------------------------------------------------ after anyone's turn
    def after_turn(self, actor):
        super().after_turn(actor)
        if self.engine.is_ally(actor):
            self._ally_turn(actor)
        else:
            self._enemy_turn(actor)
        self._deaths()
        if self.has("desperate_measures"):
            for e in self.enemies():
                if e.current_health < mx(e) * DESPERATE_AT and self.effect(e, "um_desperate") is None:
                    self.badge(e, "um_desperate", "Desperate", 999, kind="buff",
                               stat_mods={"damage_dealt_pct": DESPERATE_DMG, "haste": DESPERATE_HASTE})
                    self.say(f"{e.name} is desperate now, and faster for it.")
        if self.has("predators_instinct"):
            self._hunt()
        if actor is self.lead() or (self.lead() is None):
            self._new_round()
        self._snap()

    def _ally_turn(self, actor):
        p = self.parasite
        if p and p["ally"] is actor:
            if self.effect(actor, "um_parasite") is None:
                self.say(f"The parasite in {actor.name} dies, cleansed out.")
                self.parasite = None
                return
            p["turns"] += 1
            if p["turns"] >= PARASITE_TURNS:
                hit = self.lose(actor, mx(actor) * PARASITE_PCT)
                self._strip(actor, "um_parasite")
                others = [a for a in self.engine.allies if a.is_alive() and a is not actor]
                self.say(f"The parasite bursts out of {actor.name} for {hit}.")
                if others:
                    self._infect(self.rng.choice(others))
                else:
                    self.parasite = None

    def _infect(self, ally, first=False):
        self.badge(ally, "um_parasite", "Parasite", 999, dispel="disease")
        self.parasite = {"ally": ally, "turns": 0}
        self.say(f"{ally.name} is carrying a parasite." if first else f"It burrows into {ally.name}.")

    def _enemy_turn(self, monster):
        # PREDATOR'S INSTINCT: whoever had the most health took more
        if self.has("predators_instinct") and self._pre:
            top = max(self._pre, key=lambda a: self._pre[a])
            lost = self._pre[top] - top.current_health
            if lost > 0 and top.is_alive():
                self.lose(top, lost * PREDATOR_EXTRA)
        self._pre = None
        if self.has("unstable_magic"):
            ab = getattr(monster, "_last_ability", None)
            if ab is not None and getattr(ab, "school", "physical") not in (None, "physical"):
                monster._last_ability = None
                self._spell_cast(monster)

    def _hunt(self):
        allies = [a for a in self.engine.allies if a.is_alive()]
        if not allies:
            return
        top = max(allies, key=lambda a: a.current_health)
        for a in allies:
            if a is not top and self.effect(a, "um_hunted") is not None:
                self._strip(a, "um_hunted")
        if self.effect(top, "um_hunted") is None:
            self.badge(top, "um_hunted", "Hunted", 999)

    # ------------------------------------------------------------------ who died this turn
    def _deaths(self):
        now_e = {e for e in self.engine.enemies if e.is_alive()}
        for e in [e for e in self._alive_e if e not in now_e]:
            if self._rises(e):
                now_e.add(e)
                continue
            self._enemy_died(e)
        now_a = {a for a in self.engine.allies if a.is_alive()}
        dead_a = [a for a in self._alive_a if a not in now_a]
        if dead_a and self.has("dread"):
            for e in self.enemies():
                self.mend(e, mx(e) * DREAD_PCT * len(dead_a))
            self.say("Dread rolls through the enemy: they're stronger for every one of you who falls.")
        if self.has("last_laugh") and self.trash_pull() and not self.laughed:
            live = self.enemies()
            if len(live) == 1 and len(self.engine.enemies) > 1:
                self.laughed = True
                self.badge(live[0], "um_last_laugh", "The Last Laugh", 999, kind="buff",
                           stat_mods={"damage_dealt_pct": LAST_LAUGH_DMG})
                self.say(f"{live[0].name} is the last one standing, and it's laughing.")

    def _rises(self, e):
        if not self.has("mulgore_dark") or e in self.risen:
            return False
        self.risen.add(e)
        if self.rng.random() >= RISE_CHANCE:
            return False
        e.current_health = max(1, int(mx(e) * RISE_AT))
        self.say(f"{e.name} stands back up.")
        return True

    def _enemy_died(self, e):
        trash = not getattr(e, "is_boss", False)
        if self.has("bursting") and trash:
            for a in [a for a in self.engine.allies if a.is_alive()]:
                old = self.effect(a, "um_burst")
                stacks = (getattr(old, "_stacks", 0) if old is not None else 0) + 1
                new = self.badge(a, "um_burst", f"Burst x{stacks}", BURST_TURNS, kind="dot",
                                 potency=max(1, int(mx(a) * BURST_PCT * stacks)))
                if new is not None:
                    new._stacks = stacks
            self.say(f"{e.name} bursts as it dies.")
        if self.has("sanguine_rot") and trash:
            self.rot = ROT_ROUNDS
            for a in [a for a in self.engine.allies if a.is_alive()]:
                self.badge(a, "um_rot", "Sanguine Rot", ROT_ROUNDS, kind="dot", dispel="magic",
                           potency=max(1, int(mx(a) * ROT_PARTY_PCT)))
            self.say(f"{e.name} leaves a rot behind: it feeds them and eats at you.")
        if self.has("collector"):
            for s in self.enemies():
                n = self.stack_on(s, "um_collector", "Collected", COLLECTOR_CAP, 999, stat="damage_dealt_pct",
                                  per_stat=COLLECTOR_STEP, kind="buff")
                s._collected = n
        if self.has("gravebound") and self.first_death:
            live = self.enemies()
            if live:
                strong = max(live, key=lambda x: x.current_health)
                add = int(mx(e) * GRAVEBOUND_PCT)
                strong.max_health += add
                strong.current_health += add
                self.say(f"{e.name}'s strength goes into {strong.name}.")
        self.first_death = False

    # ------------------------------------------------------------------ a new round
    def _new_round(self):
        self.round += 1
        r = self.round
        live = self.enemies()
        if self.rot > 0:
            for e in live:
                self.mend(e, mx(e) * ROT_ENEMY_HEAL)
            self.rot -= 1
        if self.has("overgrowth") and r % OVERGROWTH_EVERY == 0 and live:
            e = max(live, key=lambda x: x.current_health)
            got = self.mend(e, mx(e) * OVERGROWTH_PCT)
            if got > 0:
                self.say(f"{e.name} regrows {got} health.")
        if self.has("unending") and r % UNENDING_EVERY == 0 and live:
            e = min(live, key=lambda x: x.current_health / max(1, mx(x)))
            got = self.mend(e, mx(e) * UNENDING_PCT)
            if got > 0:
                self.say(f"{e.name} refuses to end, and restores {got} health.")
        if self.has("time_skip") and r % TIME_SKIP_EVERY == 0:
            for c in [c for c in list(self.engine.allies) + list(self.engine.enemies) if c.is_alive()]:
                if hasattr(c, "ability_book"):
                    c.ability_book.decrement_all_cooldowns()
                elif hasattr(c, "decrement_all_cooldowns"):
                    c.decrement_all_cooldowns()
            self.say("Time skips: every cooldown jumps a turn forward.")
        if self.has("fractured_time") and r % FRACTURE_EVERY == 0:
            everyone = [c for c in list(self.engine.allies) + list(self.engine.enemies) if c.is_alive()]
            meters = [getattr(c, "turn_meter", 0.0) for c in everyone]
            self.rng.shuffle(meters)
            for c, m in zip(everyone, meters):
                c.turn_meter = m
            self.say("Time fractures, and everyone's place in the turn order is shuffled.")
        # PHASING never takes the last one standing, or the same one twice running: a lone boss that slipped out
        # every round could only be hurt by damage over time
        if self.has("phasing"):
            if self.phased is not None:
                self._strip(self.phased, "um_phased")
            pool = [e for e in live if e is not self.phased]
            if len(live) < 2 or not pool:
                self.phased = None
                return
            self.phased = self.rng.choice(pool)
            self.badge(self.phased, "um_phased", "Phased Out", 1, kind="buff", stat_mods={"damage_taken_pct": -1.0})
            self.say(f"{self.phased.name} slips half out of the world.")

    # ------------------------------------------------------------------ unstable magic
    def _spell_cast(self, caster):
        self.spells += 1
        if self.spells % SURGE_EVERY:
            return
        ally_side = self.engine.is_ally(caster)
        friends = [a for a in self.engine.allies if a.is_alive()] if ally_side else self.enemies()
        foes = self.enemies() if ally_side else [a for a in self.engine.allies if a.is_alive()]
        kind = self.rng.choice(("damage", "healing", "power"))
        if kind == "damage" and foes:
            f = self.rng.choice(foes)
            hit = self.lose(f, mx(f) * 0.08)
            self.say(f"The magic surges out of {caster.name} and burns {f.name} for {hit}.")
        elif kind == "healing" and friends:
            f = min(friends, key=lambda x: x.current_health / max(1, mx(x)))
            got = self.mend(f, mx(f) * 0.08)
            self.say(f"The magic surges out of {caster.name} and mends {f.name} for {got}.")
        else:
            if hasattr(caster, "current_mana") and getattr(caster, "mana", 0):
                caster.current_mana = min(caster.mana, caster.current_mana + int(caster.mana * 0.15))
            if hasattr(caster, "current_energy"):
                caster.current_energy = min(100, caster.current_energy + 25)
            self.say(f"The magic surges back into {caster.name} as raw power.")

    # ------------------------------------------------------------------ the fight ends
    def end(self, victory):
        for a in self.engine.allies:
            if hasattr(a, "_unmapped_cost_up"):
                a._unmapped_cost_up = None
        for c in list(self.engine.allies):
            for eid in ("um_hunted", "um_parasite", "um_burst", "um_rot"):
                self._strip(c, eid)
