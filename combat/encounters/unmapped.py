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


#: a test's affixes, curses and blessings (tools/qa_unmapped*.py); None in the game
FORCE = None
FORCE_CURSES = None
FORCE_BLESSINGS = None
FORCE_LOADOUT = None            # {blessing id: rank} for a test
RED_THREAD_EXTRA = 0.20
SLOW_HANDS = 2
NO_QUARTER = -15


def _run():
    from world.unmapped.run import current
    return current()


def curses_for(engine):
    if FORCE_CURSES is not None:
        return list(FORCE_CURSES)
    run = _run()
    return list(run.curses) if run is not None else []


def blessings_for(engine):
    """The blessings found on this run that are on for this depth (Fraying switches one off)."""
    if FORCE_BLESSINGS is not None:
        return list(FORCE_BLESSINGS)
    run = _run()
    return [b for b in run.blessings if run.blessing_on(b)] if run is not None else []


def loadout_for(engine):
    if FORCE_LOADOUT is not None:
        return dict(FORCE_LOADOUT)
    run = _run()
    return dict(run.loadout) if run is not None else {}


def health_cut(curses):
    run = _run()
    if run is not None and FORCE_CURSES is None:
        return run.health_cut()
    from world.unmapped import curses as K
    return (K.THIN_AIR if "thin_air" in curses else 0.0) + (K.WITHERING_STEP if "withering" in curses else 0.0)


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
    if getattr(engine, "mythic", False):              # a mythic run's three (world/mythic.py)
        return list(next((e._mythic for e in getattr(engine, "enemies", []) or [] if getattr(e, "_mythic", None)), ()))
    from world.unmapped.run import current
    run = current()
    return list(run.affixes) if run is not None else []


#: CONVERGENCE (design D): at depths 50, 100, 150 and on, two of the run's affixes run together for that depth, both
#: harder by this much. Only affixes whose strength the rule scales (k()) can converge.
CONVERGE = 1.75
FORCE_CONVERGED = None          # a test sets the pair


def converged_for(engine):
    if FORCE_CONVERGED is not None:
        return list(FORCE_CONVERGED)
    from world.unmapped.run import current
    run = current()
    return list(getattr(run, "converged", None) or []) if run is not None else []


def in_unmapped(engine):
    return any(getattr(e, "_unmapped", None) is not None for e in getattr(engine, "enemies", []) or [])


class UnmappedRule(Encounter):
    ATLAS_NAME = "The Unmapped"

    def __init__(self, engine, monster, rng=None):
        super().__init__(engine, monster)
        self.rng = rng or getattr(engine, "unmapped_rng", None) or random
        self.on = set(affixes_for(engine))
        self.converged = [a for a in converged_for(engine) if a in self.on]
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
        self.curses = set(curses_for(engine))
        self.blessed = set(blessings_for(engine))
        self.dealt = {}              # ally -> damage dealt this fight (the Red Thread)
        self.thread = None
        self.throne = None           # the affix the Empty Throne added to this boss fight
        self.breathed = False
        self.lo = loadout_for(engine)            # world/unmapped/loadout.py: {id: rank}
        self.opened = set()                      # Opening Volley: who has had their first hit
        self.rallied = False
        self.reserves = set()
        self.guarded = False
        self.shouted = False
        self.steadied = set()
        self.scaled = set()                      # damage and heals over time already strengthened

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
    #: whose turn it is, for whose loadout counts (a co-op group mate's characters carry their own; see _lo_of)
    _who = None

    def _lo_of(self, c):
        """The loadout that covers this character: a co-op group mate's characters fight under their own player's
        loadout (Kyle, 19 Dec 2026: each player's own blessings, coop/unmapped.py); everyone else under this run's."""
        owner = getattr(c, "_coop_owner", None) if c is not None else None
        if owner:
            return (getattr(self.engine.party, "_coop_loadouts", None) or {}).get(owner, {})
        return self.lo

    def _any_lo(self):
        return bool(self.lo) or any((getattr(self.engine.party, "_coop_loadouts", None) or {}).values())

    def L(self, bid):
        """A loadout blessing's value (its number at its rank), or 0: the loadout of whoever's turn it is."""
        r = self._lo_of(self._who).get(bid)
        if not r:
            return 0.0
        from world.unmapped import loadout as LO
        return LO.value(bid, r)

    def k(self, *aids):
        """How strong an affix hits, after the blessings made against it (1.0 is full), and Convergence on top."""
        f = CONVERGE if any(a in self.converged for a in aids) else 1.0
        if any(a == "bursting" for a in aids):
            f *= 1 - self.L("burst_ward") / 100
        if any(a in ("reprisal", "mimicry") for a in aids):
            f *= 1 - self.L("thornless_grip") / 100
        if any(a in ("parasites", "sanguine_rot") for a in aids):
            f *= 1 - self.L("clean_blood") / 100
        return max(0.0, f)

    def cursed(self, cid):
        return cid in self.curses

    def blessed_with(self, bid):
        return bid in self.blessed

    def start(self):
        self._start_run_effects()
        self._start_twists()
        if len(self.converged) == 2:
            from world.unmapped import affixes as A
            a, b = (A.name(x) for x in self.converged)
            self.say(f"Convergence: {a} and {b} run together on this depth, and both hit 75% harder.")
        self._snap()
        live = self.enemies()
        allies = [a for a in self.engine.allies if a.is_alive()]
        if self.has("parasites") and allies:
            self._infect(self.rng.choice(allies), first=True)
        if self.has("soulbound") and len(live) >= 2:
            a, b = sorted(live, key=lambda e: -mx(e))[:2]
            self.badge(a, "um_soulbound", "Soulbound", 999, kind="buff", damage_share_to=b,
                       damage_share_pct=SOULBOUND_PCT * self.k("soulbound"))
            self.badge(b, "um_soulbound", "Soulbound", 999, kind="buff", damage_share_to=a,
                       damage_share_pct=SOULBOUND_PCT * self.k("soulbound"))
            self.say(f"Soulbound: {a.name} and {b.name} share 25% of the damage either takes.")
        if self.has("mimicry") and live:
            pool = [e for e in live if not getattr(e, "is_boss", False)] or live
            self.mark = self.rng.choice(pool)
            self.badge(self.mark, "um_mimic_mark", "Mimic's Mark", 999, kind="buff")
            self.say(f"Mimicry: {self.mark.name} is marked.")
        if self.has("sea_pressure"):
            for a in allies:
                pricey = self._priciest(a)
                if pricey is not None:
                    a._unmapped_cost_up = {pricey.ability_id: SEA_PRESSURE * self.k("sea_pressure")}
        if self.has("predators_instinct"):
            self._hunt()

    # ---------------------------------------------------------------- warped bosses and the Nemesis (world/unmapped/run.py)
    def _start_twists(self):
        from world.unmapped.run import WARPS
        self.grudge, self.grudge_turns = None, 0
        for e in list(self.engine.enemies):
            w = getattr(e, "_warp", None)
            if w:
                name, text = WARPS[w]
                self.badge(e, "um_warp", f"Warped: {name}", 999, kind="buff")
                self.say(f"{e.name} is warped. {name}: {text}")
                if w == "quickened":
                    self.badge(e, "um_warp_quick", "Quickened", 999, kind="buff", stat_mods={"haste": 30})
                elif w == "doubled":
                    self._double(e)
            st = getattr(e, "_um_standing", None)
            if st:
                n, _el, bonus = st
                groups = "group of enemies is" if n == 1 else "groups of enemies are"
                self.badge(e, "um_standing", f"+{round(bonus * 100)}% stronger", 999, kind="buff")
                self.say(f"{n} {groups} still standing in this depth, so {e.name} has {round(bonus * 100)}% more "
                         f"health and deals {round(bonus * 100)}% more damage.")
            if getattr(e, "_nemesis", False):
                self.badge(e, "um_nemesis", "Nemesis", 999, kind="buff")
                self.say(f"{e.name} is back, and it remembers you. Nemesis: it's tougher and it carries a grudge.")

    def _double(self, boss):
        """Doubled: a second one at half health, as strong as the first."""
        from entities.monster import Monster
        cm = getattr(Monster, "_creature_manager", None)
        if cm is None:
            from world.creature_manager import CreatureManager
            cm = Monster._creature_manager = CreatureManager()
        try:
            m = cm.spawn_creature(boss.name, level=boss.level)
        except Exception:                   # noqa: BLE001
            m = None
        if m is None:
            return
        m.is_boss = True
        m._warp_copy = True
        for k in ("_unmapped", "_unmapped_health", "_unmapped_damage", "spawn_zone", "location_type"):
            if hasattr(boss, k):
                setattr(m, k, getattr(boss, k))
        m.abilities = list(boss.abilities)
        m.max_health = m.current_health = max(1, boss.max_health // 2)
        m._difficulty_health = None
        self.engine.summon_enemies(boss, [m])

    def _twist_turn(self, e):
        """After a warped boss or a Nemesis takes its turn."""
        if not e.is_alive():
            return
        if getattr(e, "_warp", None) == "restless" and e.current_health < e.max_health:
            amt = max(1, int(e.max_health * 0.03))
            e.heal(amt)
            self.say(f"Restless: {e.name} mends (+{amt}).")
        if getattr(e, "_nemesis", False):
            from combat.encounters.base import braced, warn, unwarn
            self.grudge_turns += 1
            allies = [a for a in self.engine.allies if a.is_alive()]
            if self.grudge is not None and self.grudge_turns % 4 == 0:
                t = self.grudge
                self.grudge = None
                unwarn(self.engine, "um_grudge")
                if t.is_alive():
                    amt = int(mx(t) * 0.18) // (2 if braced(t) else 1)
                    t.take_damage(amt, "physical", attacker=e)
                    self.say(f"The grudge lands on {t.name} ({amt}).")
            elif self.grudge is None and self.grudge_turns % 4 == 3 and allies:
                self.grudge = self.rng.choice(allies)
                warn(self.engine, "um_grudge", f"The Nemesis has a grudge against {self.grudge.name}", 1,
                     self.grudge)
                self.say(f"{e.name} turns toward {self.grudge.name}. It has a grudge.")

    def _start_run_effects(self):
        """What the run's curses and blessings do to the party for this fight."""
        from world.unmapped import blessings as B
        allies = [a for a in self.engine.allies if a.is_alive()]
        cut = health_cut(self.curses)
        mods = {}
        if cut:
            mods["max_health_pct"] = -cut
        if self.cursed("no_quarter"):
            mods["healing_taken_pct"] = NO_QUARTER
        for bid in self.blessed:
            for k, v in (B.mods(bid) or {}).items():
                mods[k] = mods.get(k, 0) + v
        for a in allies:
            if mods:
                was_full = a.current_health >= mx(a)
                self.badge(a, "um_run", "The Unmapped", 999, kind="buff" if not cut else "debuff",
                           stat_mods=dict(mods))
                if hasattr(a, "_recalculate_derived_stats"):
                    a._recalculate_derived_stats()
                full = mx(a)
                a.current_health = full if (was_full and cut == 0) else min(a.current_health, full)
            if self.cursed("mute_steel"):
                a._procs_muted = True
            if self.cursed("broken_oath"):
                a._oath_broken = True
            if self.blessed_with("running_start"):
                a.turn_meter = getattr(a, "turn_meter", 0.0) + B.HEAD_START
        self._start_loadout(allies)
        if self.cursed("empty_pockets"):
            self.engine._unmapped_no_consumables = True
        if self.cursed("hollow_party") and allies:
            who = self.rng.choice(allies)
            for ab in (getattr(getattr(who, "ability_book", None), "abilities", {}) or {}).values():
                if (getattr(ab, "cooldown", 0) or 0) > 0:
                    ab.turns_remaining = ab.cooldown
            self.say(f"Curse of the Hollow Party: {who.name} starts with every ability on cooldown.")
        if self.cursed("empty_throne") and any(getattr(e, "is_boss", False) for e in self.engine.enemies):
            from world.unmapped import affixes as A
            run = _run()
            track = run.track if run is not None else "60"
            depth = run.depth if run is not None else 200
            tiers = set()
            for d, ts in A.SLOTS.get(track, A.SLOTS["60"]):
                if depth >= d:
                    tiers |= set(ts)
            pool = [a for a, v in A.AFFIXES.items() if v[1] in (tiers or {A.MILD}) and a not in self.on
                    and a != "hollow_chests" and not any(frozenset((a, h)) in A.CLASHES for h in self.on)]
            if pool:
                self.throne = self.rng.choice(pool)
                self.on.add(self.throne)
                self.say(f"Curse of the Empty Throne: this fight also has {A.name(self.throne)}. "
                         f"{A.text(self.throne)}")

    def _start_loadout(self, allies):
        """The loadout blessings that are stats go on every party member; the start-of-fight ones happen now."""
        from world.unmapped import loadout as LO
        if not self._any_lo():
            return
        recruits = [a for a in allies if getattr(a, "recruit_id", None)]
        for a in allies:
            self._who = a                   # each character under their own player's loadout
            lo = self._lo_of(a)
            own = {}
            for bid, rank in lo.items():
                for key, scale in LO.STATS.get(bid, []):
                    own[key] = own.get(key, 0) + LO.value(bid, rank) * scale
            sts = self.L("shoulder_to_shoulder") * len(recruits)
            if sts:
                own["damage_dealt_pct"] = own.get("damage_dealt_pct", 0) + sts
                own["healing_power_pct"] = own.get("healing_power_pct", 0) + sts
            if getattr(a, "recruit_id", None) and self.L("steady_company"):
                own["damage_taken_pct"] = own.get("damage_taken_pct", 0) - self.L("steady_company") / 100
            if own:
                was = a.current_health >= mx(a)
                self.badge(a, "um_loadout", "Outpost Blessings", 999, kind="buff", stat_mods=own)
                if hasattr(a, "_recalculate_derived_stats"):
                    a._recalculate_derived_stats()
                a.current_health = mx(a) if was else min(a.current_health, mx(a))
            if self.L("quickstep_tincture"):
                a.turn_meter = getattr(a, "turn_meter", 0.0) + self.L("quickstep_tincture")
            n = int(round(self.L("head_start")))
            if n:
                book = getattr(getattr(a, "ability_book", None), "abilities", {}) or {}
                running = sorted([ab for ab in book.values() if (ab.turns_remaining or 0) > 0],
                                 key=lambda ab: -ab.turns_remaining)
                for ab in running[:n]:
                    ab.turns_remaining -= 1
        self._who = None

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
                hit = self.lose(user, dealt * MIMIC_PCT * self.k("mimicry"))
                self.say(f"Mimicry: {monster.name} uses {name} on {user.name} for {hit}.")
                return True
        # THE WITNESS: an enemy throws back the first thing one of you did
        if self.has("witness") and self.round >= WITNESS_FROM_ROUND:
            for ally, rec in self.seen.items():
                if rec[2] or not ally.is_alive():
                    continue
                rec[2] = True
                if rec[1] > 0:
                    hit = self.lose(ally, rec[1] * WITNESS_PCT * self.k("witness"))
                    self.say(f"The Witness: {monster.name} uses {ally.name}'s {rec[0]} on them for {hit}.")
                else:
                    self.say(f"The Witness: {monster.name} copies {ally.name}'s {rec[0]}, and it does nothing.")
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
        # MIRRORED (a warped boss): a spell that hurts it hurts the caster too
        if self.engine.is_ally(actor) and is_spell(ability):
            for e, d in dealt_to.items():
                if d > 0 and getattr(e, "_warp", None) == "mirrored" and actor.is_alive():
                    back = max(1, int(d * 0.2))
                    actor.take_damage(back, "arcane", attacker=e)
                    self.say(f"Mirrored: {actor.name}'s spell comes back at them ({back}).")
                    break
        # REPRISAL: each enemy hits back once, for a share of the first thing used on it
        if self.has("reprisal"):
            for e in targets:
                if e in self.engine.enemies and e not in self.reprised and dealt_to.get(e, 0) > 0:
                    self.reprised.add(e)
                    back = self.lose(actor, dealt_to[e] * REPRISAL_PCT * self.k("reprisal"))
                    if back:
                        self.say(f"Reprisal: {e.name} deals {back} back to {actor.name}.")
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
                take = min(int(mx(actor) * BLOOD_PRICE_PCT * self.k("blood_price")), max(0, actor.current_health - 1))
                if take > 0:
                    actor.current_health -= take
        # UNSTABLE MAGIC: every 3rd spell from either side
        if self.has("unstable_magic") and is_spell(ability):
            self._spell_cast(actor)
        if self._any_lo():
            self._who = actor
            try:
                self._loadout_on_ability(actor, ability, targets, dealt_to)
            finally:
                self._who = None
        # CURSE OF SLOW HANDS: every cooldown lasts 2 turns longer
        if self.cursed("slow_hands") and (getattr(ability, "turns_remaining", 0) or 0) > 0:
            ability.turns_remaining += SLOW_HANDS
        # CURSE OF THE RED THREAD: keep the tally of who's dealt the most
        if self.cursed("red_thread") and dealt > 0:
            self.dealt[actor] = self.dealt.get(actor, 0) + dealt
            top = max(self.dealt, key=lambda a: self.dealt[a])
            if top is not self.thread:
                if self.thread is not None:
                    self._strip(self.thread, "um_red_thread")
                self.thread = top
                self.badge(top, "um_red_thread", "The Red Thread", 999)
        self._snap()

    def _loadout_on_ability(self, actor, ability, targets, dealt_to):
        """The loadout blessings that act on what an ability just did."""
        aoe = getattr(ability, "target_type", None) == "enemy_aoe" or len([t for t in targets if t in
                                                                           self.engine.enemies]) > 1
        first = actor not in self.opened and any(v > 0 for v in dealt_to.values())
        for e, dealt in dealt_to.items():
            if dealt <= 0 or not e.is_alive():
                continue
            bonus = 0.0
            if first:
                bonus += self.L("opening_volley")
            before = self._hp.get(e, e.current_health + dealt)
            if before < mx(e) * 0.25:
                bonus += self.L("executioners_mark")
            big = getattr(e, "is_boss", False) or getattr(e, "unmapped_elite", False)
            bonus += self.L("giants_bane") if big else self.L("chaff_cutter")
            if aoe:
                bonus += self.L("wildfire_oil")
            if bonus:
                self.lose(e, dealt * bonus / 100)
        if first:
            self.opened.add(actor)
        # Festering Ink and Slow Bloom: damage and heals over time put on just now are stronger
        for who, kind, bid in ((self.engine.enemies, "dot", "festering_ink"), (self.engine.allies, "hot", "slow_bloom")):
            pct = self.L(bid)
            if not pct:
                continue
            for c in who:
                for eff in getattr(c, "active_effects", []) or []:
                    et = getattr(getattr(eff, "effect_type", None), "value", str(getattr(eff, "effect_type", "")))
                    if id(eff) in self.scaled or kind not in str(et).lower() or \
                            getattr(eff, "source_name", None) != getattr(actor, "name", None):
                        continue
                    eff.potency = int(round((eff.potency or 0) * (1 + pct / 100)))
                    self.scaled.add(id(eff))
        # Last Light: a heal on someone below 30% is bigger
        if self.L("last_light"):
            for a in self.engine.allies:
                before = self._hp.get(a, a.current_health)
                gain = a.current_health - before
                if gain > 0 and before < mx(a) * 0.30 and a.is_alive():
                    self.mend(a, gain * self.L("last_light") / 100)
        # Short Fuse, Echo Strike, Old Friends' Rhythm
        if (getattr(ability, "turns_remaining", 0) or 0) > 0 and self.L("short_fuse") and \
                self.rng.random() < self.L("short_fuse") / 100:
            ability.turns_remaining -= 1
        if not (getattr(ability, "cooldown", 0) or 0) and self.L("echo_strike") and len(targets) == 1 and \
                targets[0] in dealt_to and dealt_to[targets[0]] > 0 and targets[0].is_alive() and \
                self.rng.random() < self.L("echo_strike") / 100:
            hit = self.lose(targets[0], dealt_to[targets[0]] * 0.5)
            self.say(f"Echo Strike: {ability.name} hits {targets[0].name} again for {hit}.")
        if str(getattr(ability, "ability_id", "")).startswith("personal_") and self.L("old_friends_rhythm"):
            ability.turns_remaining = max(0, (getattr(ability, "turns_remaining", 0) or 0)
                                          - int(round(self.L("old_friends_rhythm"))))

    # ------------------------------------------------------------------ after anyone's turn
    def after_turn(self, actor):
        super().after_turn(actor)
        if self.engine.is_ally(actor):
            self._ally_turn(actor)
        else:
            self._enemy_turn(actor)
            self._twist_turn(actor)
        self._deaths()
        if self.has("desperate_measures"):
            for e in self.enemies():
                if e.current_health < mx(e) * DESPERATE_AT and self.effect(e, "um_desperate") is None:
                    self.badge(e, "um_desperate", "Desperate", 999, kind="buff",
                               stat_mods={"damage_dealt_pct": DESPERATE_DMG * self.k("desperate_measures"),
                                          "haste": DESPERATE_HASTE * self.k("desperate_measures")})
                    self.say(f"Desperate Measures: {e.name} deals more damage and acts faster.")
        if self.has("predators_instinct"):
            self._hunt()
        if self._any_lo():
            self._who = actor if self.engine.is_ally(actor) else None
            try:
                self._loadout_after_turn(actor)
            finally:
                self._who = None
        if actor is self.lead() or (self.lead() is None):
            self._new_round()
        self._snap()

    def _loadout_after_turn(self, actor):
        allies = [a for a in self.engine.allies if a.is_alive()]
        # Last Stand: below 20% health, less damage taken
        if self.L("last_stand"):
            for a in allies:
                low = a.current_health < mx(a) * 0.20
                has = self.effect(a, "um_last_stand") is not None
                if low and not has:
                    self.badge(a, "um_last_stand", "Last Stand", 999, kind="buff",
                               stat_mods={"damage_taken_pct": -self.L("last_stand") / 100})
                elif has and not low:
                    self._strip(a, "um_last_stand")
        # Rallying Cry: once, when the party drops below half its health
        if self.L("rallying_cry") and not self.rallied and allies:
            if sum(a.current_health for a in allies) < 0.5 * sum(mx(a) for a in self.engine.allies):
                self.rallied = True
                for a in allies:
                    self.badge(a, "um_rally", "Rallying Cry", 2, kind="buff",
                               stat_mods={"damage_taken_pct": -self.L("rallying_cry") / 100})
                self.say("Rallying Cry: the party takes less damage for 2 turns.")
        # Shared Burden: whoever has the least health shares their damage
        if self.L("shared_burden") and len(allies) > 1:
            low = min(allies, key=lambda a: a.current_health / max(1, mx(a)))
            for a in allies:
                if a is not low:
                    self._strip(a, "um_burden")
            self.badge(low, "um_burden", "Shared Burden", 999, kind="buff", damage_spread_pct=self.L("shared_burden"),
                       damage_spread_party=[a for a in allies if a is not low])
        # Deep Reserves: once a fight each, a refill when low
        if self.L("deep_reserves"):
            for a in allies:
                if a in self.reserves:
                    continue
                mana = getattr(a, "mana", 0) or 0
                if mana and a.current_mana < mana * 0.20:
                    a.current_mana = min(mana, a.current_mana + int(mana * self.L("deep_reserves") / 100))
                    self.reserves.add(a)
                elif getattr(a, "current_energy", 100) < 20 and getattr(a, "_uses_energy", False):
                    a.current_energy = min(100, a.current_energy + int(100 * self.L("deep_reserves") / 100))
                    self.reserves.add(a)
        # Runner's Breath: more energy and rage on each of your turns
        if self.L("runners_breath") and self.engine.is_ally(actor):
            from combat.abilities import get_class_resource, ResourceType
            res = get_class_resource(actor.char_class, actor) if hasattr(actor, "char_class") else None
            if res == ResourceType.ENERGY:
                actor.current_energy = min(getattr(actor, "max_energy", 100),
                                           actor.current_energy + int(round(25 * self.L("runners_breath") / 100)))
            elif res == ResourceType.RAGE:
                actor.current_rage = min(100, actor.current_rage + int(round(10 * self.L("runners_breath") / 100)))
        # Interrupting Shout: the first wind-up in a fight
        if self.L("interrupting_shout") and not self.shouted:
            for e in self.enemies():
                held = getattr(e, "_windup", None)
                if held and held.get("kind", "windup") == "windup":
                    self.shouted = True
                    if self.rng.random() < self.L("interrupting_shout") / 100:
                        e._windup = None
                        self.say(f"Interrupting Shout: {e.name}'s {held.get('name', 'spell')} is interrupted.")
                    break
        # Steady Footing: each of you may shrug off your first stun
        if self.L("steady_footing"):
            for a in allies:
                if a in self.steadied:
                    continue
                stun = next((x for x in getattr(a, "active_effects", []) or [] if getattr(x, "is_stun", False)
                             and not str(getattr(x, "effect_id", "")).startswith("um_")), None)
                if stun is not None:
                    self.steadied.add(a)
                    if self.rng.random() < self.L("steady_footing") / 100:
                        self._strip(a, stun.effect_id)
                        self.say(f"Steady Footing: {a.name} shrugs off {stun.name}.")

    def _ally_turn(self, actor):
        p = self.parasite
        if p and p["ally"] is actor:
            if self.effect(actor, "um_parasite") is None:
                self.say(f"The parasite on {actor.name} is gone.")
                self.parasite = None
                return
            p["turns"] += 1
            if p["turns"] >= PARASITE_TURNS:
                hit = self.lose(actor, mx(actor) * PARASITE_PCT * self.k("parasites"))
                self._strip(actor, "um_parasite")
                others = [a for a in self.engine.allies if a.is_alive() and a is not actor]
                self.say(f"Parasites: the parasite deals {hit} to {actor.name}.")
                if others:
                    self._infect(self.rng.choice(others))
                else:
                    self.parasite = None

    def _infect(self, ally, first=False):
        self.badge(ally, "um_parasite", "Parasite", 999, dispel="disease")
        self.parasite = {"ally": ally, "turns": 0}
        self.say(f"Parasites: {ally.name} has the parasite." if first else f"Parasites: the parasite moves to {ally.name}.")

    def _enemy_turn(self, monster):
        # PREDATOR'S INSTINCT: whoever had the most health took more
        if self.has("predators_instinct") and self._pre:
            top = max(self._pre, key=lambda a: self._pre[a])
            lost = self._pre[top] - top.current_health
            if lost > 0 and top.is_alive():
                self.lose(top, lost * PREDATOR_EXTRA * self.k("predators_instinct"))
        if self.cursed("red_thread") and self._pre and self.thread in self._pre:
            lost = self._pre[self.thread] - self.thread.current_health
            if lost > 0 and self.thread.is_alive():
                self.lose(self.thread, lost * RED_THREAD_EXTRA)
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
        if dead_a and self.L("guardian_spirit") and not self.guarded:
            self.guarded = True
            if self.rng.random() < self.L("guardian_spirit") / 100:
                back = dead_a.pop(0)
                back.current_health = 1
                self.say(f"Guardian Spirit: {back.name} is left at 1 health instead.")
        if dead_a and self.L("second_wind") and self._wind_free():
            back = dead_a.pop(0)
            back.current_health = max(1, int(mx(back) * self.L("second_wind") / 100))
            self._use_wind()
            self.say(f"Second Wind: {back.name} comes back with {int(round(self.L('second_wind')))}% health.")
        if dead_a and self.blessed_with("second_breath") and not self._breath_used():
            from world.unmapped import blessings as B
            back = dead_a.pop(0)
            back.current_health = max(1, int(mx(back) * B.SECOND_BREATH))
            self._use_breath()
            self.say(f"Second Breath: {back.name} comes back with 30% health.")
        if dead_a and self.has("dread"):
            for e in self.enemies():
                self.mend(e, mx(e) * DREAD_PCT * len(dead_a) * self.k("dread"))
            self.say("Dread: every enemy heals 10% of its health.")
        if self.has("last_laugh") and self.trash_pull() and not self.laughed:
            live = self.enemies()
            if len(live) == 1 and len(self.engine.enemies) > 1:
                self.laughed = True
                self.badge(live[0], "um_last_laugh", "The Last Laugh", 999, kind="buff",
                           stat_mods={"damage_dealt_pct": LAST_LAUGH_DMG * self.k("last_laugh")})
                self.say(f"The Last Laugh: {live[0].name} deals 50% more damage.")

    def _wind_free(self):
        run = _run()
        if run is not None and FORCE_LOADOUT is None:
            return run.wind_window != run.depth // 5
        return not getattr(self, "_winded", False)

    def _use_wind(self):
        run = _run()
        if run is not None and FORCE_LOADOUT is None:
            run.wind_window = run.depth // 5
        self._winded = True

    def _breath_used(self):
        run = _run()
        if run is not None and FORCE_BLESSINGS is None:
            return getattr(run, "breath_depth", None) == run.depth
        return self.breathed

    def _use_breath(self):
        run = _run()
        if run is not None and FORCE_BLESSINGS is None:
            run.breath_depth = run.depth
        self.breathed = True

    def _rises(self, e):
        if not self.has("mulgore_dark") or e in self.risen:
            return False
        self.risen.add(e)
        if self.rng.random() >= RISE_CHANCE:
            return False
        e.current_health = max(1, int(mx(e) * RISE_AT * (1 - self.L("grave_keepers_seal") / 100)))
        self.say(f"Mulgore Dark: {e.name} comes back with 30% health.")
        return True

    def _enemy_died(self, e):
        trash = not getattr(e, "is_boss", False)
        if self.blessed_with("bloodwarm"):
            from world.unmapped import blessings as B
            for a in [a for a in self.engine.allies if a.is_alive()]:
                self.mend(a, mx(a) * B.BLOODWARM)
        if self.has("bursting") and trash:
            for a in [a for a in self.engine.allies if a.is_alive()]:
                old = self.effect(a, "um_burst")
                stacks = (getattr(old, "_stacks", 0) if old is not None else 0) + 1
                new = self.badge(a, "um_burst", f"Burst x{stacks}", BURST_TURNS, kind="dot",
                                 potency=max(1, int(mx(a) * BURST_PCT * stacks * self.k("bursting"))))
                if new is not None:
                    new._stacks = stacks
            self.say(f"Bursting: {e.name} dies and the party takes Burst.")
        if self.has("sanguine_rot") and trash:
            self.rot = ROT_ROUNDS
            for a in [a for a in self.engine.allies if a.is_alive()]:
                self.badge(a, "um_rot", "Sanguine Rot", ROT_ROUNDS, kind="dot", dispel="magic",
                           potency=max(1, int(mx(a) * ROT_PARTY_PCT * self.k("sanguine_rot"))))
            self.say(f"Sanguine Rot: {e.name} leaves a rot for 3 rounds.")
        if self.has("collector"):
            for s in self.enemies():
                n = self.stack_on(s, "um_collector", "Collected", COLLECTOR_CAP, 999, stat="damage_dealt_pct",
                                  per_stat=COLLECTOR_STEP * self.k("collector"), kind="buff")
                s._collected = n
        if self.has("gravebound") and self.first_death:
            live = self.enemies()
            if live:
                strong = max(live, key=lambda x: x.current_health)
                add = int(mx(e) * GRAVEBOUND_PCT * self.k("gravebound"))
                strong.max_health += add
                strong.current_health += add
                self.say(f"Gravebound: {strong.name} gains {add} maximum health.")
        self.first_death = False

    # ------------------------------------------------------------------ a new round
    def _new_round(self):
        self.round += 1
        r = self.round
        n = int(round(self.L("cleansing_bell"))) if self.lo else 0
        if n and r % n == 0:
            gone = 0
            for a in [a for a in self.engine.allies if a.is_alive()]:
                for kind in ("magic", "curse", "poison", "disease"):
                    if a.has_dispellable_effect(kind):
                        a.dispel_effect(kind)
                        gone += 1
                        break
            if gone:
                self.say("Cleansing Bell: a harmful effect comes off each of you.")
        live = self.enemies()
        if self.rot > 0:
            for e in live:
                self.mend(e, mx(e) * ROT_ENEMY_HEAL * self.k("sanguine_rot"))
            self.rot -= 1
        if self.has("overgrowth") and r % OVERGROWTH_EVERY == 0 and live:
            e = max(live, key=lambda x: x.current_health)
            got = self.mend(e, mx(e) * OVERGROWTH_PCT * self.k("overgrowth"))
            if got > 0:
                self.say(f"Overgrowth: {e.name} heals {got}.")
        if self.has("unending") and r % UNENDING_EVERY == 0 and live:
            e = min(live, key=lambda x: x.current_health / max(1, mx(x)))
            got = self.mend(e, mx(e) * UNENDING_PCT * self.k("unending"))
            if got > 0:
                self.say(f"The Unending: {e.name} heals {got}.")
        if self.has("time_skip") and r % TIME_SKIP_EVERY == 0:
            for c in [c for c in list(self.engine.allies) + list(self.engine.enemies) if c.is_alive()]:
                if hasattr(c, "ability_book"):
                    c.ability_book.decrement_all_cooldowns()
                elif hasattr(c, "decrement_all_cooldowns"):
                    c.decrement_all_cooldowns()
            self.say("Time Skip: every cooldown goes down by 1 turn.")
        if self.has("fractured_time") and r % FRACTURE_EVERY == 0:
            everyone = [c for c in list(self.engine.allies) + list(self.engine.enemies) if c.is_alive()]
            meters = [getattr(c, "turn_meter", 0.0) for c in everyone]
            self.rng.shuffle(meters)
            for c, m in zip(everyone, meters):
                c.turn_meter = m
            self.say("Fractured Time: the turn order is shuffled.")
        # PHASING never takes the last one standing, or the same one twice running. A phased enemy can't be picked
        # for a single-target attack (CombatEngine.execute_ability), but damage over time and area attacks still hit
        if self.has("phasing"):
            if self.phased is not None:
                self._strip(self.phased, "um_phased")
            pool = [e for e in live if e is not self.phased]
            if len(live) < 2 or not pool:
                self.phased = None
                return
            self.phased = self.rng.choice(pool)
            self.badge(self.phased, "um_phased", "Phased Out", 1, kind="buff")
            self.say(f"Phasing: {self.phased.name} is phased out until its next turn.")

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
            self.say(f"Unstable Magic: a surge from {caster.name} deals {hit} to {f.name}.")
        elif kind == "healing" and friends:
            f = min(friends, key=lambda x: x.current_health / max(1, mx(x)))
            got = self.mend(f, mx(f) * 0.08)
            self.say(f"Unstable Magic: a surge from {caster.name} heals {f.name} for {got}.")
        else:
            if hasattr(caster, "current_mana") and getattr(caster, "mana", 0):
                caster.current_mana = min(caster.mana, caster.current_mana + int(caster.mana * 0.15))
            if hasattr(caster, "current_energy"):
                caster.current_energy = min(100, caster.current_energy + 25)
            self.say(f"Unstable Magic: a surge gives {caster.name} mana or energy.")

    # ------------------------------------------------------------------ the fight ends
    def end(self, victory):
        if victory and self.lo:
            for a in self.engine.allies:
                if not a.is_alive() and getattr(a, "recruit_id", None) and self.L("called_back"):
                    a.current_health = max(1, int(mx(a) * self.L("called_back") / 100))
                    self.engine.combat_log.append(f"Called Back: {a.name} is back on their feet.")
                if a.is_alive():
                    pct = (self.L("bloodless_clearing") + self.L("field_dressing")) / 100
                    if pct:
                        a.current_health = min(mx(a), a.current_health + int(mx(a) * pct))
                    if self.L("bloodless_clearing") and getattr(a, "mana", 0):
                        a.current_mana = min(a.mana, a.current_mana + int(a.mana * self.L("bloodless_clearing") / 100))
        for a in self.engine.allies:
            if hasattr(a, "_unmapped_cost_up"):
                a._unmapped_cost_up = None
            a._procs_muted = False
            a._oath_broken = False
        self.engine._unmapped_no_consumables = False
        for c in list(self.engine.allies):
            for eid in ("um_hunted", "um_parasite", "um_burst", "um_rot", "um_red_thread", "um_run", "um_loadout",
                        "um_last_stand", "um_rally", "um_burden"):
                self._strip(c, eid)
            if hasattr(c, "_recalculate_derived_stats"):
                c._recalculate_derived_stats()
                c.current_health = min(c.current_health, mx(c))
