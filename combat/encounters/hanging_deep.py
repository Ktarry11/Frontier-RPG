"""
The Hanging Deep (10-12): a salvage dig in a cavern that hangs over open sky. docs/encounter_rollout.md, batch 1.

The rule: the sway. Every few boss turns the whole cavern swings on its anchors, and one row of the party (front, then
back, turn about) is swung out over the drop and takes more damage until it swings back. Announced a turn ahead.
Under level 20 a normal boss gets one mechanic and no phases (Kyle, 29 Nov 2026); the heroic (level 60) adds a twist.

  Foreman Corvin Ash  Lads, Over Here: his kit calls his lads, and while any is up he hits harder (kill the lads).
                      Heroic, from half health: Clear the Site, a swing at the whole front row two turns out (brace).
  Old Galewing        Lightning on the Bell: gathers lightning to strike the whole party (interrupt it). Heroic: Feed
                      the Brood, every fledgling her kit calls drives her harder while it lives.
  The Anchor-Warden   Warding Plates: armours itself with a damage shield and hits harder while it holds (burst it
                      off). Heroic: the Anchor Tenders its kit calls patch the plates every turn.
  Brood-Mother Skarn  Eaten Alive: latches onto someone and feeds, healing herself, until a stun or interrupt knocks her
                      loose. Heroic: Mother of the Brood, every drone her kit calls drives her harder.
  The Underjaw        Pull Them Under: drags someone over the edge and out of the fight until the party hurts it enough
                      to let go. Minor twist under 30%: it lets go of the anchor and hits harder. Heroic, from half
                      health: Frozen Fog on the whole party every few turns.
"""
from combat.encounters import boss, rule
from combat.encounters.base import BossRule, Encounter, braced, is_interrupt, tank_of, warn, unwarn


@rule("The Hanging Deep")
class TheSway(BossRule):
    NORMAL = {"every": 4, "turns": 2, "exposed": 0.15}  # damage_taken_pct is a fraction
    HEROIC = {"every": 3, "turns": 2, "exposed": 0.30}
    ATLAS_NAME = 'The Sway'
    ATLAS = (
        ('The Sway', 'Every {v:every} boss turns the cavern swings one row out over the drop for {turns:turns}, after a 1-turn warning: that row takes {pct:exposed} more damage.'),
    )

    def start(self):
        self.next_row = "front"
        self.swung = 0

    def _row(self, a):
        from combat import rows
        return rows.row_of(a)

    def boss_turn(self):
        if self.swung:
            self.swung -= 1
            if not self.swung:
                for a in getattr(self.engine, "allies", []):
                    self._strip(a, "enc_sway")
                unwarn(self.engine, "sway")
        if self.due_next(self.v("every")):
            warn(self.engine, "sway", f"The cavern sways: the {self.next_row} row swings out next turn", 1)
        if self.every(self.v("every")):
            row = self.next_row
            self.next_row = "back" if row == "front" else "front"
            self.swung = self.v("turns")
            hit = [a for a in self.allies() if self._row(a) == row]
            for a in hit:
                self.effect_on(a, "enc_sway", "Swung Out", self.swung + 1,
                               stat_mods={"damage_taken_pct": self.v("exposed")})
            warn(self.engine, "sway", f"The {row} row is swung out over the drop: it takes more damage", self.swung)
            self.say(f"The Hanging Deep groans and swings on its anchors. The {row} row is out over the drop!")
        return False


@boss("Foreman Corvin Ash")
class ForemanCorvinAsh(Encounter):
    """His own kit calls the lads (Lads, Over Here: Veyl Salvagers). While any of them is up he's bossing them around
    and hits harder: kill the lads first."""
    OWNS = ('Clear the Site',)
    NORMAL = {"bossing": 20, "clear": 0}
    HEROIC = {"bossing": 80, "clear": 1.3, "clear_every": 3, "clear_from": 1.0}
    ATLAS = (
        ('Bossing the Lads', 'While his lads stand, {boss} deals {pctp:bossing} more damage.', {'seen': ('Bossing the Lads',)}),
        ('Clear the Site', 'Every {v:clear_every} turns, after a 2-turn warning, sweeps the front row for {dmg:clear} Physical damage.', {'when': 'clear'}),
    )

    def boss_turn(self):
        due = self.tele_due("clear")
        if due:
            from combat import rows
            front = [a for a in self.allies() if rows.row_of(a) == "front"]
            for a in front:
                self.hit(a, self.set_damage(self.v("clear")) // (2 if braced(a) else 1))
            self.say(f"\"Clear the site!\" {self.boss.name}'s sledge sweeps the whole front row.")
            return True
        if self.v("clear") and self.hp() <= (self.v("clear_from") or 0.5) and not self.telegraphed("clear") and self.every(self.v("clear_every"), 1):
            self.telegraph("clear", None, 2, "Clear the Site: the front row gets swept, brace")
            self.say(f"{self.boss.name} hefts the sledge two-handed. Whoever's in front is about to get swept.")
        return False

    def tick(self, actor):
        lads = self.kit_adds("Veyl Salvager")
        if lads and self.boss.is_alive():
            if not self.effect(self.boss, "enc_bossing"):
                self.say(f"With his lads around him, {self.boss.name} swings harder. Take the lads down.")
            self.effect_on(self.boss, "enc_bossing", "Bossing the Lads", 99,
                           stat_mods={"damage_dealt_pct": self.v("bossing")}, kind="buff")
            warn(self.engine, "lads", "His lads are up: he hits harder until they fall")
        elif self.effect(self.boss, "enc_bossing"):
            self._strip(self.boss, "enc_bossing")
            unwarn(self.engine, "lads")

    def hint(self, out):
        out["focus"] += self.kit_adds("Veyl Salvager")
        if self.telegraphed("clear"):
            from combat import rows
            out["defend"] += [a for a in self.allies() if rows.row_of(a) == "front"]


@boss("Old Galewing")
class OldGalewing(Encounter):
    OWNS = ('Lightning on the Bell',)
    NORMAL = {"every": 6, "bolt": 0.06, "brood": 0}       # heroic: her own fledglings drive her
    HEROIC = {"every": 4, "bolt": 0.4, "brood": 2, "per_chick": 12}
    ATLAS = (
        ('Lightning on the Bell', 'Every {v:every} turns, a 2-turn cast. Deals {dmg:bolt} Nature damage to every party member.'),
        ('Feeding the Brood', 'Each Galewing Fledgling alive increases the damage {boss} deals by {pctp:per_chick}.', {'when': 'brood'}),
    )

    def boss_turn(self):
        held = self.gathered()
        if held:
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("bolt")), "nature")
            self.say(f"Lightning strikes the bell and arcs through the whole party!")
            unwarn(self.engine, "bell")
            return True
        if not self.casting() and self.every(self.v("every"), 3):
            self.gather("Lightning on the Bell", window=2)
            warn(self.engine, "bell", "Lightning on the Bell: interrupt it", 2)
            return True
        return False

    def tick(self, actor):
        if not self.casting():
            unwarn(self.engine, "bell")
        n = len(self.kit_adds("Galewing Fledgling")) if self.v("brood") else 0
        if n and self.boss.is_alive():
            self.effect_on(self.boss, "enc_brood", "Feeding the Brood", 99,
                           stat_mods={"damage_dealt_pct": n * self.v("per_chick")}, kind="buff")
        elif self.effect(self.boss, "enc_brood"):
            self._strip(self.boss, "enc_brood")

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)
        if self.v("brood"):
            out["focus"] += self.kit_adds("Galewing Fledgling")


@boss("The Anchor-Warden")
class AnchorWarden(Encounter):
    OWNS = ('Warding Plates',)
    NORMAL = {"every": 7, "plates": 0.08, "plated": 10, "tenders": 0}
    HEROIC = {"every": 5, "plates": 0.15, "plated": 50, "tenders": 2, "patch": 0.03}
    ATLAS = (
        ('Warding Plates', 'Every {v:every} turns, closes its Warding Plates: a shield of {hp:plates}, and while it holds {boss} deals {pctp:plated} more damage.'),
        ('Anchor Tenders', 'Each Anchor Tender alive patches the plates for {hp:patch} every turn.', {'when': 'tenders', 'seen': ('Warding Plates',)}),
    )

    def _plated(self):
        e = self.effect(self.boss, "enc_plates")
        return e is not None and getattr(e, "absorb", 0) > 0

    def boss_turn(self):
        if self.every(self.v("every"), 2) and not self._plated():
            self.effect_on(self.boss, "enc_plates", "Warding Plates", 99, kind="buff",
                           absorb=int(self.boss.max_health * self.v("plates")),
                           stat_mods={"damage_dealt_pct": self.v("plated")})
            warn(self.engine, "plates", "Warding Plates: it hits harder until you break them")
            self.say(f"{self.boss.name}'s Warding Plates slam shut. It hits harder until they're broken.")
            return True
        return False

    def tick(self, actor):
        if not self._plated():
            if self.effect(self.boss, "enc_plates"):
                self._strip(self.boss, "enc_plates")
                self.say(f"The Warding Plates crack and fall away from {self.boss.name}.")
            unwarn(self.engine, "plates")
        tenders = self.kit_adds("Anchor Tender") if self.v("tenders") else []
        if actor is self.boss and self.boss.is_alive() and tenders:
            patch = int(self.boss.max_health * self.v("patch") * len(tenders))
            e = self.effect(self.boss, "enc_plates")
            if e is not None:
                e.absorb = getattr(e, "absorb", 0) + patch
            else:
                self.effect_on(self.boss, "enc_plates", "Warding Plates", 99, kind="buff", absorb=patch,
                               stat_mods={"damage_dealt_pct": self.v("plated")})
                warn(self.engine, "plates", "Warding Plates: it hits harder until you break them")

    def hint(self, out):
        if self.v("tenders"):
            out["focus"] += self.kit_adds("Anchor Tender")


@boss("Brood-Mother Skarn")
class BroodMotherSkarn(Encounter):
    OWNS = ('Eaten Alive',)
    NORMAL = {"every": 5, "turns": 3, "bite": 0.06, "feed": 2.0, "per_drone": 0}
    HEROIC = {"every": 3, "turns": 3, "bite": 0.65, "feed": 3.0, "per_drone": 20}   # Mother of the Brood
    ATLAS = (
        ('Eaten Alive', 'Every {v:every} turns, latches onto a party member and feeds for up to {turns:turns}: {dmg:bite} Physical damage each turn, healing {boss} for {v:feed} times the damage dealt.'),
        ('Mother of the Brood', 'Each Gnawer Drone alive increases the damage {boss} deals by {pctp:per_drone}.', {'when': 'per_drone', 'seen': ('Mother of the Brood',)}),
    )

    def start(self):
        self.latched, self.left = None, 0

    def _release(self, note):
        if self.latched is not None:
            self._strip(self.latched, "enc_eaten")
        self.latched, self.left = None, 0
        self.boss._interruptible = False
        unwarn(self.engine, "eaten")
        self.say(note)

    def boss_turn(self):
        if self.latched is not None:
            t = self.latched
            if not t.is_alive() or t not in self.allies():
                self._release(f"{self.boss.name} drops her meal.")
            else:
                dealt = self.hit(t, self.set_damage(self.v("bite")))
                self.boss.heal(int(dealt * self.v("feed")))
                self.left -= 1
                self.say(f"{self.boss.name} feeds on {t.name} for {dealt} and heals for it.")
                if self.left <= 0:
                    self._release(f"{self.boss.name} lets go of {t.name}, sated for now.")
                else:
                    warn(self.engine, "eaten", f"Eaten Alive: {t.name}, stun or interrupt her", self.left, t)
                return True
        if self.every(self.v("every"), 3):
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                self.latched, self.left = t, self.v("turns")
                self.boss._interruptible = True
                self.effect_on(t, "enc_eaten", "Eaten Alive", self.left + 1)
                warn(self.engine, "eaten", f"Eaten Alive: {t.name}, stun or interrupt her", self.left, t)
                self.say(f"{self.boss.name} latches onto {t.name} and starts to feed! A stun or an interrupt knocks "
                         f"her loose.")
                return True
        return False

    def tick(self, actor):
        n = len(self.kit_adds("Gnawer Drone")) if self.v("per_drone") else 0
        if n and self.boss.is_alive():
            self.effect_on(self.boss, "enc_mother", "Mother of the Brood", 99,
                           stat_mods={"damage_dealt_pct": n * self.v("per_drone")}, kind="buff")
        elif self.effect(self.boss, "enc_mother"):
            self._strip(self.boss, "enc_mother")

    def on_ability(self, actor, ability, target, ok):
        if ok and self.latched is not None and target is self.boss and is_interrupt(ability):
            self._release(f"{actor.name} knocks {self.boss.name} loose!")

    def hint(self, out):
        if self.latched is not None:
            out["interrupt"].append(self.boss)
        if self.v("per_drone"):
            out["focus"] += self.kit_adds("Gnawer Drone")


@boss("The Underjaw")
class TheUnderjaw(Encounter):
    OWNS = ('Pull Them Under', 'Frozen Fog', 'It Lets Go of the Anchor')
    NORMAL = {"every": 7, "turns": 2, "chill": 0.02, "free": 0.05, "lets_go": 15, "fog": 0}
    HEROIC = {"every": 4, "turns": 2, "chill": 0.2, "free": 0.1, "lets_go": 40, "fog": 0.3, "fog_every": 3}
    ATLAS = (
        ('Pull Them Under', 'Every {v:every} turns, drags a party member over the edge: out of the fight for {turns:turns}, or until {boss} takes {hp:free} damage. Deals {dmg:chill} Frost damage to them every turn while held.', {'seen': ('Pulled Under',)}),
        ('It Lets Go of the Anchor', 'At 30% health: deals {pctp:lets_go} more damage for the rest of the fight.', {'seen': ('lets go of the anchor',)}),
        ('Frozen Fog', 'Below 50% health, every {v:fog_every} turns: deals {dmg:fog} Frost damage to every party member.', {'when': 'fog'}),
    )

    def boss_turn(self):
        if self.crossed(0.3, "lets_go"):
            self.effect_on(self.boss, "enc_lets_go", "Let Go of the Anchor", 99,
                           stat_mods={"damage_dealt_pct": self.v("lets_go")}, kind="buff")
            self.say(f"{self.boss.name} lets go of the anchor and throws everything it has at you.")
        if self.v("fog") and self.hp() <= 0.5 and self.every(self.v("fog_every"), 1):
            for a in self.allies():
                self.hit(a, self.set_damage(self.v("fog")), "frost")
            self.say("Frozen Fog rolls up from below and bites the whole party.")
        if self.every(self.v("every"), 3) and not self.removed:
            tank = tank_of(self.engine)
            t = self.pick(exclude=(tank,) if tank else ())
            if t:
                need = int(self.boss.max_health * self.v("free"))
                self.remove(t, self.v("turns"), "Pulled Under", "enc_pulled", dot=self.set_damage(self.v("chill")),
                            school="frost", free_damage=need,
                            freed=f"{self.boss.name} flinches and lets {t.name} go!",
                            on_return=lambda a: unwarn(self.engine, "pulled"))
                warn(self.engine, "pulled", f"{t.name} pulled under: deal {need} damage to free them",
                     self.v("turns"), t)
                self.say(f"{self.boss.name} grabs {t.name} and drags them over the edge! Hurt it ({need}) to make it "
                         f"let go.")
                return True
        return False
