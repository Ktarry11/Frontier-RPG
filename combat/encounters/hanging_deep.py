"""
The Hanging Deep (10-12): a salvage dig in a cavern that hangs over open sky. docs/encounter_rollout.md, batch 1.

The rule: the sway. In the Underjaw's fight, out on the island's underside, every few boss turns the whole cavern swings
on its anchors, and one row of the party (front, then back, turn about) is swung out over the drop and takes more
damage until it swings back. Announced a turn ahead. It used to run in all five fights; audited 17 Dec 2026 (Kyle:
"for teaching maybe about 25-30% of the fights max? I do want variety"). Five bosses, five answers.
Under level 20 a normal boss gets one mechanic and no phases (Kyle, 29 Nov 2026); the heroic (level 60) adds a twist.

  Foreman Corvin Ash  Lads, Over Here: his kit calls his lads, and while any is up he hits harder (kill the lads).
                      Heroic, from half health: Clear the Site, a swing at the whole front row two turns out (brace).
  Old Galewing        Lightning on the Bell: gathers lightning to strike the whole party (interrupt it). Heroic: Feed
                      the Brood, every fledgling her kit calls drives her harder while it lives.
  The Anchor-Warden   Warding Plates: most blows glance off while they hold (hold your burst). Heroic: the Anchor
                      Tenders its kit calls guard it while they live (kill them).
  Brood-Mother Skarn  Eaten Alive: her bite's poison builds in the tank until it's cured. Heroic: Mother of the Brood,
                      every drone her kit calls drives her harder.
  The Underjaw        Pull Them Under: drags someone over the edge and out of the fight until the party hurts it enough
                      to let go. Minor twist under 30%: it lets go of the anchor and hits harder. Heroic, from half
                      health: Frozen Fog on the whole party every few turns.
"""
from combat.encounters import boss, rule
from combat.encounters.patterns import M, Patterned
from combat.encounters.base import BossRule, Encounter, braced, is_interrupt, tank_of, warn, unwarn


@rule("The Hanging Deep")
class TheSway(BossRule):
    ONLY = ("The Underjaw",)
    NORMAL = {"every": 4, "turns": 2, "exposed": 0.15}  # damage_taken_pct is a fraction
    HEROIC = {"every": 3, "turns": 2, "exposed": 0.30}
    ATLAS_NAME = 'The Sway'
    ATLAS = (
        ('The Sway', 'In the Underjaw\'s fight, every {v:every} boss turns the cavern swings one row out over the drop for {turns:turns}, after a 1-turn warning: that row takes {pct:exposed} more damage.'),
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
    HEROIC = {"bossing": 60, "clear": 1.6, "clear_every": 3, "clear_from": 1.0, "call_every": 5}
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
        # heroic: he calls the lads in himself. His kit's summon hardly ever came, because a boss throws its biggest
        # ready attack first, so the lads that make the fight were mostly never there (17 Dec 2026 audit)
        if self.v("call_every") and not self._lads() and self.every(self.v("call_every"), 2):
            got = self.summon("Veyl Salvager", 2, role="lad", hp=0.05, damage=0.6)
            if got:
                self.say(f"\"Lads, over here!\" {len(got)} of {self.boss.name}'s salvagers come running.")
                return True
        return False

    def _lads(self):
        return self.kit_adds("Veyl Salvager") + self.adds("lad")

    def tick(self, actor):
        lads = self._lads()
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
        out["focus"] += self._lads()
        if self.telegraphed("clear"):
            from combat import rows
            out["defend"] += [a for a in self.allies() if rows.row_of(a) == "front"]


@boss("Old Galewing")
class OldGalewing(Encounter):
    OWNS = ('Lightning on the Bell',)
    NORMAL = {"every": 6, "bolt": 0.06, "brood": 0}       # heroic: her own fledglings drive her
    HEROIC = {"every": 4, "bolt": 1.0, "brood": 2, "per_chick": 12}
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
class AnchorWarden(Patterned):
    """Warding Plates: most blows glance off while they hold (hold your burst). Heroic: its tenders guard it while they
    live (kill them)."""
    KIT = (1.0, 0.8)
    MECHS = [M("wall", "Warding Plates", every=(6, 5), power=(-0.6, -0.7), turns=2),
             M("adds", "Tenders, Repair", heroic=True, creatures=("Anchor Tender",), guard=(0.0, -0.2))]


@boss("Brood-Mother Skarn")
class BroodMotherSkarn(Patterned):
    """Eaten Alive: her bite's poison builds in the tank until it's cured. Heroic: Mother of the Brood, every drone she
    calls drives her harder while it lives."""
    KIT = (1.0, 0.8)
    MECHS = [M("stack", "Eaten Alive", at="tank", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8), power=(0.05, 0.2),
               dispel="poison", school="nature", answer="cure the poison"),
             M("adds", "The Brood Wakes", heroic=True, creatures=("Gnawer Drone",), per=(0, 20))]


@boss("The Underjaw")
class TheUnderjaw(Encounter):
    OWNS = ('Pull Them Under', 'Frozen Fog', 'It Lets Go of the Anchor')
    NORMAL = {"every": 7, "turns": 2, "chill": 0.02, "free": 0.05, "lets_go": 15, "fog": 0}
    HEROIC = {"every": 4, "turns": 2, "chill": 0.2, "free": 0.1, "lets_go": 25, "fog": 0.18, "fog_every": 3}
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
