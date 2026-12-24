"""
Encounter patterns (batch 4 on, docs/encounter_rollout.md). Batch 3 wrote 52 bosses by hand and most of them were
one of ten shapes: a warned heavy blow, a cast to interrupt, a stacking debuff to cleanse, a removal, a hold, a row
hit, adds that drive the boss, a damage window, a ramp, a phase summon. Each shape lives here once, with the batch 3
lessons built in (holds spare the healer on normal, every ramp has a cap, a cast belongs to the script that started
it), and a boss is a list of them:

    @boss("The Crusher")
    class TheCrusher(Patterned):
        MECHS = [M("blow", "Piston Fall", at="tank", turns=2, power=(0.45, 0.9), every=(4, 4))]

Every number is a (normal, heroic) pair; a mechanic with heroic=True only runs on heroic (the heroic twist).
PHASES = (0.6, 0.25) gives a three-phase finale: a mechanic with phase=2 starts at 60%, phase=3 at 25%.
"""
import random

from combat.encounters.base import Encounter, braced, healer_of, is_offensive, is_spell, is_taunt, tank_of, warn, unwarn


def _pair(x, heroic):
    if isinstance(x, (tuple, list)) and len(x) == 2:
        return x[1] if heroic else x[0]
    return x


class M:
    """One mechanic. kind: blow, cast, stack, remove, hold, row, adds, wall, ramp, summon, drain, and (batch 5)
    reflect (spells cast at the boss come back for a window), soak (one big hit shared across the party; everyone
    braced shrinks it), fixate (the kit's adds lock on the healer until taunted), spread (a debuff that jumps to
    someone new each boss turn until cleansed), timer (a soft enrage: after N boss turns, harder every turn).

    The playbook kinds (docs/boss_mechanics_playbook.md, 18 Dec 2026), each with an answer that isn't in anyone's
    rotation and a miss that costs the party:
      slow    Slow / Curse of Tongues: negative Haste on someone (the healer by default), so they slide back on the
              turn timeline. Answer: dispel it (dispel=, "curse" by default).
      doom    a countdown on one member. When it runs out it hits them and their row. Answer: dispel it (magic), or
              be braced on the last turn.
      vuln    each time it's due the tank takes a stack (damage taken up). At one short of the cap the warning goes
              up: a shield or guard from SOMEONE ELSE on the tank takes every stack off. At the cap the boss crushes
              the tank, the blow spills onto the front row, and the stacks start over.
      absorb  a captive held inside a healing absorb: they can't act until healing fills it. Unfilled when it runs
              out, the rest bursts across the party. Answer: the healer heals someone at full health.
    Built for Dire Maul's evening (21 Dec 2026), free for any boss after it:
      steal   marks someone, and `turns` boss turns later takes their next turn and uses it: they slide a whole turn
              back on the timeline and the boss moves up one. Answer: be braced when it lands and they keep it.
      company the boss doesn't fight alone. `creatures` stand with it from the start (hp and damage are shares of the
              boss's), and they're meant to fall together: once one of the company is dead the rest have `grace` rounds,
              and any still standing then takes what the dead one had (`per` more damage, `mend` of their health back).
              Answer: bring them down evenly.
      cast with effect="rewind"  if it isn't interrupted, the boss goes back to the health it had `turns` boss turns ago.
    Options:
      spill=  on blow: unbraced, that share of the damage carries to everyone else in the target's row.
      punish= on blow, row, cast, doom, vuln and absorb: every miss leaves the boss permanently stronger by that much damage
              (a mistake stack, so the cost of a skip is the whole fight, not one member)."""

    def __init__(self, kind, name, every=(5, 4), first=2, phase=1, heroic=False, **kw):
        self.kind, self.name, self.every, self.first, self.phase, self.heroic, self.kw = \
            kind, name, every, first, phase, heroic, kw
        self.key = name.lower().replace(" ", "_").replace("'", "")[:24]


def _casters(enc):
    return [a for a in enc.allies() if sum(1 for ab in (getattr(a, "abilities", None) or []) if is_spell(ab)) >= 3]


def _is_guard(ability):
    """A shield or a defensive cooldown cast on someone: what covers a tank under vuln stacks."""
    if ability is None or isinstance(ability, str):
        return False
    from combat.encounters.base import is_defensive
    return is_defensive(ability)


def _row(a):
    from combat import rows
    return rows.row_of(a)


class Patterned(Encounter):
    MECHS = []
    PHASES = ()                       # (0.6, 0.25) for three phases, (0.5,) for two
    PHASE_LINES = ()                  # what's said as each phase starts
    KIT = (1.0, 1.0)                  # kit_damage (normal, heroic)

    def __init__(self, engine, boss):
        # an "adds" mechanic is named after the kit ability that summons them: the kit keeps it, or nothing comes
        self.OWNS = tuple(m.name for m in self.MECHS if m.kind not in ("adds", "fixate"))
        super().__init__(engine, boss)

    def atlas_names(self):
        return tuple(m.name for m in self.MECHS)

    def v(self, key):
        if key == "kit_damage":
            return _pair(self.KIT, self.heroic)
        return super().v(key)

    def start(self):
        self.st = {m.key: 0 for m in self.MECHS}      # per-mechanic state (stacks, window turns left)
        self.ramp = 0
        self.turns = 0
        self.carrier = {}                             # spread: mechanic key -> who carries it now
        self.timer_turns = 0
        self.misses = 0                               # punish=: answers the party has missed so far
        self.was = []                                 # the boss's health at each of its turns (effect="rewind")
        self.company = {}                             # company: mechanic key -> who's in it, and the grace that's left
        for m in self.MECHS:
            if m.kind == "company" and self.live(m):
                self._gather_company(m)

    # ---------------------------------------------------------------- helpers
    def p(self, m, k, default=None):
        return _pair(m.kw.get(k, default), self.heroic)

    def live(self, m):
        return (not m.heroic or self.heroic) and self.phase >= m.phase

    def due(self, m):
        return self.every(_pair(m.every, self.heroic), m.first)

    def target(self, how):
        pool = self.allies()
        if not pool:
            return None
        tank = tank_of(self.engine)
        if how == "tank":
            return tank or self.pick()
        if how == "healer":
            return healer_of(self.engine, pool) or self.pick()
        if how == "lowest":
            return min(pool, key=lambda a: a.current_health / max(1, a.health))
        if how == "back":
            back = [a for a in pool if _row(a) == "back"]
            return random.choice(back) if back else self.pick()
        return self.pick(exclude=(tank,) if tank else ())

    def some(self, n):
        pool = self.allies()
        if not self.heroic:
            h = healer_of(self.engine, pool)
            pool = [a for a in pool if a is not h] or pool
        return random.sample(pool, min(n, len(pool)))

    def strike(self, t, power, school="physical"):
        return self.hit(t, self.set_damage(power) // (2 if braced(t) else 1), school)

    def _spill(self, t, dealt, share, school):
        """A share of a hit on `t` carries to the rest of their row (halved for anyone braced)."""
        for a in [a for a in self.allies() if a is not t and _row(a) == _row(t)]:
            self.hit(a, int(dealt * share) // (2 if braced(a) else 1), school)

    def _missed(self, m):
        """punish=: a missed answer leaves the boss permanently stronger."""
        per = self.p(m, "punish", 0)
        if not per:
            return
        self.misses += 1
        self.effect_on(self.boss, "enc_emboldened", f"Emboldened x{self.misses}", 999,
                       stat_mods={"damage_dealt_pct": per * self.misses}, kind="buff")
        self.say(f"{self.boss.name} grows bolder.")

    def _gather_company(self, m):
        made = []
        names = m.kw["creatures"]
        for c in names:
            made += self.summon(c, 1, role=m.key, hp=self.p(m, "hp", 0.3), damage=self.p(m, "damage", 0.6),
                                row=m.kw.get("row"))
        self.company[m.key] = {"all": [self.boss] + made, "dead": 0, "left": None}
        warn(self.engine, m.key, f"{m.name}: " + m.kw.get("answer", "bring them down together"), quiet=True)

    def _tick_company(self, m, actor):
        """Counted on the party's turns, not the boss's, so it runs on after the boss itself has fallen."""
        c = self.company.get(m.key)
        if not c:
            return
        up = [e for e in c["all"] if e.is_alive()]
        gone = len(c["all"]) - len(up)
        if not up or not gone:
            return
        if gone > c["dead"]:                          # another one's down: the rest get a fresh stretch of grace
            c["dead"] = gone
            c["left"] = self.p(m, "grace", 3) * max(1, len(self.allies()))
            self.say(m.kw.get("line", "One of them is down, and the others have noticed."))
        if c["left"] is None or actor not in self.allies():
            return
        c["left"] -= 1
        rounds = -(-c["left"] // max(1, len(self.allies())))
        if c["left"] > 0:
            warn(self.engine, m.key, f"{m.name}: finish the rest", rounds)
            return
        c["left"] = None
        unwarn(self.engine, m.key)
        for e in up:
            e.current_health = min(e.max_health, e.current_health + int(e.max_health * self.p(m, "mend", 0.3)))
            self.effect_on(e, f"enc_{m.key}", m.name, 999, kind="buff",
                           stat_mods={"damage_dealt_pct": self.p(m, "per", 30) * c["dead"]})
        self.say(m.kw.get("anger", "The ones still standing take everything the dead one had."))

    # ---------------------------------------------------------------- the fight
    def boss_turn(self):
        self.was.append(self.boss.current_health)
        for i, line in enumerate(self.PHASES):
            if self.crossed(line, f"p{i + 2}"):
                self.phase = i + 2
                if i < len(self.PHASE_LINES):
                    self.say(self.PHASE_LINES[i])
        # what's due this turn joins the queue before anything else can take the turn (18 Dec 2026): the boss starts
        # one thing a turn, and a mechanic due on a turn something else took used to be dropped, not delayed, so a
        # mechanic whose cycle always met an earlier one's never ran at all (166 of 1,571 mechanic slots, 94 bosses)
        owed = self.__dict__.setdefault("_owed", [])
        for m in self.MECHS:
            if self.live(m) and m.kind not in ("adds", "ramp", "timer", "company") and self.due(m) and m not in owed:
                owed.append(m)
        # a held cast lands first
        held = self.gathered()
        if held:
            m = next((m for m in self.MECHS if m.key == held.get("mech")), None)
            if m is not None:
                self._land_cast(m, held)
            return True
        # telegraphs land
        for m in self.MECHS:
            if m.kind in ("blow", "row", "soak", "steal") and self.telegraphed(m.key) and self.tele_due_once(m):
                return True
        # per-turn upkeep
        for m in self.MECHS:
            if self.live(m):
                self._upkeep(m)
        # start something new: the longest-waiting mechanic that can start (one that can't, say a doom already
        # carried, gives up its place rather than blocking the queue)
        for m in list(owed):
            owed.remove(m)
            if self.live(m) and self._begin(m):
                return True
        return False

    def tele_due_once(self, m):
        due = self.tele_due(m.key)
        if not due:
            return False
        if m.kind == "soak":
            pool = self.allies()
            if pool:
                ready = sum(1 for a in pool if braced(a))
                total = self.set_damage(self.p(m, "power")) * (1 - 0.5 * ready / len(pool))
                each = int(total / len(pool))
                for a in pool:
                    self.hit(a, each, m.kw.get("school", "physical"))
                self.say(f"{m.name} lands across the whole party, {each} each ({ready} of {len(pool)} ready).")
            return True
        if m.kind == "steal":
            t = due["target"]
            if t is not None and t.is_alive() and t in self.allies():
                if braced(t):
                    self.say(f"{self.boss.name} reaches for {t.name}'s next moment, and {t.name} holds on to it.")
                else:
                    from config import TURN_THRESHOLD
                    share = self.p(m, "power", 1.0)
                    t.turn_meter = max(-TURN_THRESHOLD, t.turn_meter - TURN_THRESHOLD * share)
                    self.boss.turn_meter = min(TURN_THRESHOLD * 1.5, self.boss.turn_meter + TURN_THRESHOLD * share)
                    self._missed(m)
                    self.say(f"{m.name}! {self.boss.name} takes {t.name}'s next turn.")
            return False                              # taking a turn doesn't spend the boss's own
        if m.kind == "blow":
            t = due["target"]
            if t.is_alive() and t in self.allies():
                b = braced(t)
                dealt = self.strike(t, self.p(m, "power"), m.kw.get("school", "physical"))
                if self.p(m, "splash", 0):
                    for a in [a for a in self.allies() if a is not t and _row(a) == _row(t)]:
                        self.strike(a, self.p(m, "splash"), m.kw.get("school", "physical"))
                if not b and self.p(m, "spill", 0):
                    self._spill(t, dealt, self.p(m, "spill"), m.kw.get("school", "physical"))
                if not b:
                    self._missed(m)
                if not b and self.p(m, "open", 0):
                    self.effect_on(t, f"enc_{m.key}_open", m.kw.get("open_label", "Opened Up"), 3,
                                   stat_mods={"damage_taken_pct": self.p(m, "open")})
                if not b and m.kw.get("stun"):
                    self.effect_on(t, f"enc_{m.key}_stun", m.name, 1, is_stun=True)
                self.say(f"{m.name} lands on {t.name} ({dealt})" + (", but they were ready." if b else "!"))
        else:
            pool = [a for a in self.allies() if _row(a) == due["row"]]
            if any(not braced(a) for a in pool):
                self._missed(m)                 # punish=: anyone in the row left unbraced
            loose = [a for a in pool if not braced(a)]
            self.hit_all(self.p(m, "power"), m.kw.get("school", "physical"), braced_halves=True, pool=pool)
            self.say(f"{m.name} hits the {due['row']} row!")
            if self.p(m, "stun", 0):                    # stun=: anyone it catches off guard loses a turn
                for a in loose:
                    self.effect_on(a, f"enc_{m.key}_stun", m.name, 1, is_stun=True)
            if self.p(m, "roots", 0) and loose:         # roots=: it keeps hold of one of them
                a = random.choice(loose)
                self.effect_on(a, f"enc_{m.key}_hold", m.name, self.p(m, "roots"), is_stun=True, dispel="magic")
        return True

    def _begin(self, m):
        k = m.kind
        if k == "blow":
            if self.telegraphed(m.key):
                return False
            t = self.target(m.kw.get("at", "tank"))
            if t is None:
                return False
            turns = self.p(m, "turns", 1)
            self.telegraph(m.key, t, turns, f"{m.name} at {t.name}: " + m.kw.get("answer", "brace or shield them"))
            return False
        if k == "row":
            if self.telegraphed(m.key):
                return False
            row = m.kw.get("row") or random.choice(["front", "back"])
            self.telegraph(m.key, None, self.p(m, "turns", 2), f"{m.name} on the {row} row: brace")
            self.__dict__["_tele"][m.key]["row"] = row
            return False
        if k == "steal":
            if self.telegraphed(m.key):
                return False
            t = self.target(m.kw.get("at", "other"))
            if t is None:
                return False
            self.telegraph(m.key, t, self.p(m, "turns", 2), f"{m.name} at {t.name}: be ready, or lose your next turn")
            return False
        if k == "cast":
            if self.casting():
                return False
            t = self.target(m.kw["at"]) if m.kw.get("at") else None
            self.gather(m.name, window=self.p(m, "window", 2), mech=m.key, who=t)
            if self.p(m, "shield", 0):
                self.effect_on(self.boss, f"enc_{m.key}_shield", m.kw.get("shield_label", "Warded"), 3, kind="buff",
                               absorb=int(self.boss.max_health * self.p(m, "shield")))
            warn(self.engine, m.key, f"{m.name}" + (f" at {t.name}" if t else "") + ": interrupt it",
                 self.p(m, "window", 2), t)
            return True
        if k == "stack":
            t = self.target(m.kw.get("at", "tank"))
            if t is None:
                return False
            n = self.stack_on(t, f"enc_{m.key}", m.name, self.p(m, "cap", 4), self.p(m, "lasts", 8),
                              power=self.p(m, "power", 0), school=m.kw.get("school", "physical"),
                              dispel=m.kw.get("dispel"), stat=m.kw.get("stat"), per_stat=self.p(m, "per", 0))
            warn(self.engine, m.key, f"{m.name} x{n} on {t.name}: " + m.kw.get("answer", "cleanse it"), None, t)
            return False
        if k == "remove":
            if self.removed:
                return False
            t = self.target(m.kw.get("at", "other"))
            if t is None:
                return False
            need = int(self.boss.max_health * self.p(m, "free", 0.06))
            turns = self.p(m, "turns", 2)
            self.remove(t, turns, m.name, f"enc_{m.key}", dot=self.set_damage(self.p(m, "dot", 0)),
                        school=m.kw.get("school", "physical"), free_damage=need,
                        freed=f"{t.name} breaks free!", on_return=lambda a, k=m.key: unwarn(self.engine, k))
            warn(self.engine, m.key, f"{m.name} on {t.name}: deal {need} damage to free them", turns, t)
            self.say(f"{m.name}: {t.name} is taken out of the fight.")
            return True
        if k == "hold":
            got = self.some(self.p(m, "count", 1))
            for t in got:
                self.effect_on(t, f"enc_{m.key}", m.name, self.p(m, "turns", 1), is_stun=True, dispel="magic")
            if self.p(m, "power", 0) and got:
                self.hit_all(self.p(m, "power"), m.kw.get("school", "physical"),
                             pool=[a for a in self.allies() if _row(a) == _row(got[0])])
            warn(self.engine, m.key, f"{m.name}: a magic dispel frees them", self.p(m, "turns", 1))
            self.say(f"{m.name}!")
            return True
        if k == "wall":
            if self.st[m.key]:
                return False
            self.st[m.key] = self.p(m, "turns", 2)
            mods = {m.kw.get("stat", "damage_taken_pct"): self.p(m, "power")}
            self.effect_on(self.boss, f"enc_{m.key}", m.name, 99, stat_mods=mods, kind="buff")
            default = "stop hitting it" if m.kw.get("thorns") else "hold your burst"
            warn(self.engine, m.key, f"{m.name}: " + m.kw.get("answer", default), self.st[m.key])
            self.say(f"{self.boss.name}: {m.name}.")
            return True
        if k == "summon":
            if self.st[m.key]:
                return False
            self.st[m.key] = 1
            self.summon(m.kw["creature"], self.p(m, "count", 2), role=m.key, hp=self.p(m, "hp", 0.05),
                        damage=self.p(m, "damage", 0.5), row="front")
            warn(self.engine, m.key, f"{m.name}: kill them")
            self.say(f"{m.name}!")
            return True
        if k == "soak":
            if self.telegraphed(m.key):
                return False
            self.telegraph(m.key, None, self.p(m, "turns", 2),
                           f"{m.name}: shared by everyone, every defensive you use makes it smaller")
            return False
        if k == "reflect":
            if self.st[m.key]:
                return False
            self.st[m.key] = self.p(m, "turns", 2)
            self.effect_on(self.boss, f"enc_{m.key}", m.name, 99, kind="buff")
            warn(self.engine, m.key, f"{m.name}: spells cast at {self.boss.name} come back, casters hold",
                 self.st[m.key])
            self.say(f"{self.boss.name}: {m.name}. Spells will come straight back.")
            return True
        if k == "fixate":
            adds = self.kit_adds(*m.kw["creatures"])
            h = healer_of(self.engine, self.allies())
            if not adds or h is None:
                return False
            for a in adds:
                self.fixate(a, h)
            self.st[m.key] = 1
            warn(self.engine, m.key, f"{m.name}: they're on {h.name}, taunt them off", None, h)
            self.say(f"{m.name}! They go for {h.name}.")
            return False
        if k == "spread":
            if self.carrier.get(m.key) is not None:
                return False
            t = self.target(m.kw.get("at", "other"))
            if t is None:
                return False
            self.carrier[m.key] = t
            self._infect(m, t)
            return False
        if k == "slow":
            pool = [self.target(m.kw.get("at", "healer"))] if self.p(m, "count", 1) <= 1 else \
                self.some(self.p(m, "count", 1))
            pool = [t for t in pool if t is not None and not self.effect(t, f"enc_{m.key}")]
            if not pool:
                return False
            d = m.kw.get("dispel", "curse")
            for t in pool:
                self.effect_on(t, f"enc_{m.key}", m.name, self.p(m, "turns", 4),
                               stat_mods={"haste": -self.p(m, "power", 40)}, dispel=d,
                               **({"kind": "dot", "potency": self.set_damage(self.p(m, "dot")),
                                   "school": m.kw.get("school", "physical")} if self.p(m, "dot", 0) else {}))
            names = " and ".join(t.name for t in pool)
            warn(self.engine, m.key, f"{m.name} on {names}: they fall behind until it's removed ({d})", None,
                 pool[0])
            self.say(f"{m.name}! {names} slows.")
            return True
        if k == "doom":
            if self.carrier.get(m.key) is not None:
                return False
            t = self.target(m.kw.get("at", "other"))
            if t is None:
                return False
            self.carrier[m.key] = t
            self.st[m.key] = self.p(m, "turns", 3)
            self.effect_on(t, f"enc_{m.key}", m.name, 99, dispel=m.kw.get("dispel", "magic"))
            warn(self.engine, m.key, f"{m.name} on {t.name} ({self.st[m.key]}): dispel it, or brace when it falls",
                 self.st[m.key], t)
            self.say(f"{m.name} settles on {t.name}.")
            return True
        if k == "vuln":
            t = self.target("tank")
            if t is None:
                return False
            n = self.st[m.key] + 1
            cap = self.p(m, "cap", 4)
            school = m.kw.get("school", "physical")
            if n >= cap:
                self.st[m.key] = 0
                self._strip(t, f"enc_{m.key}")
                unwarn(self.engine, m.key)
                b = braced(t)
                dealt = self.strike(t, self.p(m, "power", 1.0), school)
                self._spill(t, dealt, self.p(m, "spill", 0.5), school)
                if not b:
                    self._missed(m)
                self.say(f"{m.name} crushes {t.name} ({dealt}) and the blow carries into the front row!")
                return True
            self.st[m.key] = n
            self.effect_on(t, f"enc_{m.key}", f"{m.name} x{n}", 99,
                           stat_mods={"damage_taken_pct": n * self.p(m, "per", 0.1)})
            if n == cap - 1:
                warn(self.engine, m.key, f"{m.name} x{n} on {t.name}: someone else shields or guards them now", None,
                     t)
            else:
                warn(self.engine, m.key, f"{m.name} x{n} on {t.name}", None, t, quiet=True)
            return False
        if k == "absorb":
            if self.carrier.get(m.key) is not None:
                return False
            # never the healer: they're the one who heals the captive free
            h, tank = healer_of(self.engine, self.allies()), tank_of(self.engine)
            pool = [a for a in self.allies() if a is not h and a is not tank] or \
                [a for a in self.allies() if a is not h]
            if not pool:
                return False
            t = random.choice(pool)
            amt = int(t.health * self.p(m, "fill", 0.25))
            e = self.effect_on(t, f"enc_{m.key}", m.name, 99, is_stun=True)
            if e is None:                       # stun-immune: still sealed in the absorb, just not held
                e = self.effect_on(t, f"enc_{m.key}", m.name, 99)
            if e is None:
                return False
            e.heal_absorb = amt
            self.carrier[m.key] = t
            self.st[m.key] = self.p(m, "turns", 4)
            warn(self.engine, m.key, f"{m.name} holds {t.name}: heal them free ({amt})", self.st[m.key], t)
            self.say(f"{m.name}: {t.name} is sealed away.")
            return True
        if k == "drain":
            t = self.target(m.kw.get("at", "lowest"))
            if t is None:
                return False
            dealt = self.strike(t, self.p(m, "power"), m.kw.get("school", "shadow"))
            self.boss.heal(dealt)
            self.say(f"{m.name}: {self.boss.name} drinks from {t.name} ({dealt}).")
            return True
        return False

    def _upkeep(self, m):
        k = m.kind
        if k == "wall" and self.st[m.key]:
            self.st[m.key] -= 1
            if not self.st[m.key]:
                self._strip(self.boss, f"enc_{m.key}")
                unwarn(self.engine, m.key)
        elif k == "ramp":
            self.ramp = min(self.p(m, "cap", 6), self.ramp + 1)
            self.effect_on(self.boss, f"enc_{m.key}", f"{m.name} x{self.ramp}", 99,
                           stat_mods={"damage_dealt_pct": self.ramp * self.p(m, "per", 6)}, kind="buff")
            warn(self.engine, m.key, f"{m.name}: harder every turn ({self.ramp})")
        elif k == "adds":
            pass                                            # handled in tick, so it tracks adds dying mid-round
        elif k == "reflect" and self.st[m.key]:
            self.st[m.key] -= 1
            if not self.st[m.key]:
                self._strip(self.boss, f"enc_{m.key}")
                unwarn(self.engine, m.key)
        elif k == "timer":
            # its own count: this used to add to self.turns, which monster_turn already counts, so every timer
            # boss enraged at half its `after` and its other mechanics only ever saw even turns (found 18 Dec 2026)
            self.timer_turns += 1
            if self.timer_turns > self.p(m, "after", 14):
                n = self.st[m.key] = min(self.p(m, "cap", 8), self.st[m.key] + 1)
                self.effect_on(self.boss, f"enc_{m.key}", f"{m.name} x{n}", 99,
                               stat_mods={"damage_dealt_pct": n * self.p(m, "per", 10)}, kind="buff")
                warn(self.engine, m.key, f"{m.name}: finish it, harder every turn ({n})")
        elif k == "spread":
            t = self.carrier.get(m.key)
            if t is not None:
                if not t.is_alive() or not self.effect(t, f"enc_{m.key}"):
                    self.carrier[m.key] = None
                    unwarn(self.engine, m.key)
                else:
                    others = [a for a in self.allies() if a is not t and not self.effect(a, f"enc_{m.key}")]
                    if others:
                        nxt = random.choice(others)
                        self._strip(t, f"enc_{m.key}")
                        self.carrier[m.key] = nxt
                        self._infect(m, nxt)
                        self.say(f"{m.name} jumps from {t.name} to {nxt.name}.")

        elif k == "doom":
            t = self.carrier.get(m.key)
            if t is not None:
                if not t.is_alive() or not self.effect(t, f"enc_{m.key}"):
                    self.carrier[m.key] = None
                    self._strip(t, f"enc_{m.key}")
                    unwarn(self.engine, m.key)
                    return
                self.st[m.key] -= 1
                if self.st[m.key] > 0:
                    warn(self.engine, m.key, f"{m.name} on {t.name} ({self.st[m.key]}): dispel it, or brace when it "
                                             f"falls", self.st[m.key], t)
                    return
                self.carrier[m.key] = None
                self._strip(t, f"enc_{m.key}")
                unwarn(self.engine, m.key)
                b = braced(t)
                school = m.kw.get("school", "shadow")
                dealt = self.strike(t, self.p(m, "power", 0.8), school)
                self._spill(t, dealt, self.p(m, "spill", 0.4), school)
                if not b:
                    self._missed(m)
                self.say(f"{m.name} falls on {t.name} ({dealt})!")
        elif k == "absorb":
            t = self.carrier.get(m.key)
            if t is not None:
                e = self.effect(t, f"enc_{m.key}")
                left = getattr(e, "heal_absorb", 0) if e is not None else 0
                if e is None or not t.is_alive() or left <= 0:
                    self.carrier[m.key] = None
                    self._strip(t, f"enc_{m.key}")
                    unwarn(self.engine, m.key)
                    if t.is_alive() and e is not None:
                        self.say(f"{t.name} is healed free of {m.name}.")
                    return
                self.st[m.key] -= 1
                if self.st[m.key] > 0:
                    warn(self.engine, m.key, f"{m.name} holds {t.name}: heal them free ({left})", self.st[m.key], t)
                    return
                self.carrier[m.key] = None
                self._strip(t, f"enc_{m.key}")
                unwarn(self.engine, m.key)
                pool = self.allies()
                for a in pool:
                    self.hit(a, int(left * self.p(m, "burst", 0.6)) // (2 if braced(a) else 1),
                             m.kw.get("school", "shadow"))
                self._missed(m)
                self.say(f"{m.name} breaks open around {t.name} and floods the party!")

    def _infect(self, m, t):
        d = m.kw.get("dispel", "magic")
        self.effect_on(t, f"enc_{m.key}", m.name, 99, kind="dot", potency=self.set_damage(self.p(m, "power", 0.04)),
                       school=m.kw.get("school", "shadow"), dispel=d)
        warn(self.engine, m.key, f"{m.name} on {t.name}: cleanse it ({d}) before it jumps", None, t)

    def on_ability(self, actor, ability, target, ok):
        if not ok:
            return
        for m in self.MECHS:
            if m.kind == "wall" and self.st.get(m.key) and m.kw.get("thorns") and is_offensive(ability):
                # thorns= (18 Dec 2026, Kyle: "teach the sim walls"): a wall that hits back, so swinging into it
                # costs health rather than only time. The answer is to stop hitting the boss while it's up.
                targets = target if isinstance(target, (list, tuple)) else [target]
                if self.boss in targets and actor in self.allies() and actor.is_alive():
                    # arcane by default: physical spikes vanished into a plate-wearer's armour (0 a hit)
                    dealt = self.hit(actor, self.set_damage(self.p(m, "thorns")), m.kw.get("thorns_school", "arcane"))
                    self.say(f"{m.name} bites back at {actor.name} ({dealt}).")
            elif m.kind == "reflect" and self.st.get(m.key) and is_spell(ability) and is_offensive(ability):
                targets = target if isinstance(target, (list, tuple)) else [target]
                if self.boss in targets and actor in self.allies():
                    dealt = self.hit(actor, self.set_damage(self.p(m, "power", 0.15)), "arcane")
                    self.say(f"{m.name} throws {actor.name}'s spell back at them ({dealt}).")
            elif m.kind == "vuln" and self.st.get(m.key, 0) >= self.p(m, "cap", 4) - 1:
                tank = tank_of(self.engine)
                targets = target if isinstance(target, (list, tuple)) else [target]
                if tank is not None and actor is not tank and tank in targets and actor in self.allies() \
                        and _is_guard(ability):
                    self.st[m.key] = 0
                    self._strip(tank, f"enc_{m.key}")
                    unwarn(self.engine, m.key)
                    self.say(f"{actor.name} covers {tank.name}, and {m.name} falls away.")
            elif m.kind == "fixate" and self.st.get(m.key) and is_taunt(ability):
                if not self.kit_adds(*m.kw["creatures"]) or target in self.kit_adds(*m.kw["creatures"]):
                    self.st[m.key] = 0
                    unwarn(self.engine, m.key)

    def _land_cast(self, m, held):
        unwarn(self.engine, m.key)
        self._missed(m)                       # punish=: a cast that lands is an interrupt the party missed
        effect = m.kw.get("effect", "aoe")
        if effect == "aoe":
            self.hit_all(self.p(m, "power"), m.kw.get("school", "shadow"))
            self.say(f"{m.name} washes over the party!")
        elif effect == "heal":
            amt = int(self.boss.max_health * self.p(m, "power"))
            self.boss.heal(amt)
            self.say(f"{m.name}: {self.boss.name} recovers (+{amt}).")
        elif effect == "silence":
            for a in _casters(self):
                self.effect_on(a, f"enc_{m.key}", m.name, self.p(m, "turns", 2), stat_mods={"silenced": 1})
            self.say(f"{m.name}: every caster loses their voice.")
        elif effect == "hit":
            t = held.get("who")
            if t is not None and t.is_alive() and t in self.allies():
                dealt = self.strike(t, self.p(m, "power"), m.kw.get("school", "shadow"))
                self.say(f"{m.name} lands on {t.name} ({dealt})!")
        elif effect == "rewind":
            back = self.p(m, "turns", 3)
            then = self.was[-1 - back] if len(self.was) > back else self.boss.max_health
            gained = max(0, int(then) - int(self.boss.current_health))
            self.boss.current_health = min(self.boss.max_health, self.boss.current_health + gained)
            self.say(f"{m.name}: {self.boss.name} is back where they were {back} turns ago (+{gained}).")
        elif effect == "sleep":
            for a in self.some(self.p(m, "count", 2)):
                self.effect_on(a, f"enc_{m.key}", m.name, self.p(m, "turns", 1), is_stun=True, dispel="magic")
            self.say(f"{m.name} takes hold.")
        elif effect == "mana":
            for a in _casters(self):
                a.current_mana = max(0, a.current_mana - int(getattr(a, "mana", 0) * self.p(m, "power")))
            self.say(f"{m.name}: every caster's mana drains away.")

    def tick(self, actor):
        if not self.casting():
            for m in self.MECHS:
                if m.kind == "cast":
                    unwarn(self.engine, m.key)
        for m in self.MECHS:
            if m.kind == "company" and self.live(m):
                self._tick_company(m, actor)
            elif m.kind == "adds" and self.live(m):
                adds = self.kit_adds(*m.kw["creatures"])
                eid = f"enc_{m.key}"
                if adds and self.boss.is_alive():
                    if m.kw.get("guard"):
                        mods = {"damage_taken_pct": max(-0.6, len(adds) * self.p(m, "guard"))}
                    else:
                        mods = {"damage_dealt_pct": len(adds) * self.p(m, "per", 10)}
                    self.effect_on(self.boss, eid, m.name, 99, stat_mods=mods, kind="buff")
                    warn(self.engine, m.key, f"{m.name}: kill the adds")
                elif self.effect(self.boss, eid):
                    self._strip(self.boss, eid)
                    unwarn(self.engine, m.key)
            elif m.kind == "slow" and not any(self.effect(a, f"enc_{m.key}")
                                              for a in getattr(self.engine, "allies", [])):
                unwarn(self.engine, m.key)
            elif m.kind in ("stack", "hold") and not any(self.effect(a, f"enc_{m.key}")
                                                         for a in getattr(self.engine, "allies", [])):
                unwarn(self.engine, m.key)
            elif m.kind == "summon" and self.st.get(m.key) and not self.adds(m.key):
                unwarn(self.engine, m.key)

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        for m in self.MECHS:
            if m.kind == "company":
                c = self.company.get(m.key)
                up = [e for e in c["all"] if e.is_alive()] if c else []
                if len(up) > 1:                       # evenly: whoever has the most of their health left
                    out["focus"] += [max(up, key=lambda e: e.current_health / max(1, e.max_health))]
                elif up:
                    out["focus"] += up
            elif m.kind in ("blow", "steal"):
                s = self.telegraphed(m.key)
                if s:
                    out["defend"].append(s["target"])
            elif m.kind == "row":
                s = self.telegraphed(m.key)
                if s and s.get("row"):
                    out["defend"] += [a for a in self.allies() if _row(a) == s["row"]]
            if m.kind == "row" and m.kw.get("roots"):
                out["dispel"] += [(a, "magic") for a in self.allies() if self.effect(a, f"enc_{m.key}_hold")]
            elif m.kind in ("stack", "hold") and (m.kind == "hold" or m.kw.get("dispel") or m.kw.get("cure")):
                d = "magic" if m.kind == "hold" else (m.kw.get("dispel") or m.kw.get("cure"))
                for a in self.allies():
                    if self.effect(a, f"enc_{m.key}"):
                        out["dispel"].append((a, d))
            elif m.kind == "adds" and self.live(m) and m.kw.get("focus", True):
                # focus=False: the kit keeps calling more, and the sim's smart party chased them all fight
                # (the Brood Nurse and Kaz'reth: smart lost where careless won). A player can still choose to.
                out["focus"] += self.kit_adds(*m.kw["creatures"])
            elif m.kind == "summon":
                out["focus"] += self.adds(m.key)
            elif m.kind == "wall" and self.st.get(m.key):
                out["hold"] = "boss" if m.kw.get("thorns") else (out.get("hold") or "burst")
            elif m.kind == "reflect" and self.st.get(m.key):
                out["hold"] = "spells"
            elif m.kind == "soak" and self.telegraphed(m.key):
                out["defend"] += self.allies()
            elif m.kind == "fixate" and self.st.get(m.key):
                adds = self.kit_adds(*m.kw["creatures"])
                if adds:
                    out["taunt"] = adds[0]
            elif m.kind == "spread":
                t = self.carrier.get(m.key)
                if t is not None:
                    out["dispel"].append((t, m.kw.get("dispel", "magic")))
            elif m.kind == "slow":
                for a in self.allies():
                    if self.effect(a, f"enc_{m.key}"):
                        out["dispel"].append((a, m.kw.get("dispel", "curse")))
            elif m.kind == "doom":
                t = self.carrier.get(m.key)
                if t is not None:
                    out["dispel"].append((t, m.kw.get("dispel", "magic")))
                    if self.st.get(m.key, 0) <= 1:
                        out["defend"].append(t)
            elif m.kind == "vuln" and self.st.get(m.key, 0) >= self.p(m, "cap", 4) - 1:
                tank = tank_of(self.engine)
                if tank is not None:
                    out.setdefault("save", []).append(tank)
            elif m.kind == "absorb":
                t = self.carrier.get(m.key)
                if t is not None:
                    out.setdefault("mend", []).append(t)
