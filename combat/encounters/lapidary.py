"""
The Lapidary (13-16): the Aetherians' first cutting halls under the South Shardcut (tools/handbuilt_lapidary.py).

Kyle, 17 Dec 2026: "Make the Dungeons fun, memorable, not boring tank and spanks... Currently Dungeons are 'themes'
which feels like every boss is the same. If the theme is disease, every boss drops a disease." So the theme here is the
place and the story, and no two bosses ask for the same thing: a row to brace, an engine to jam, a resonance to dispel,
silt to kill before it rejoins, and a hostage to free with a taunt or a stun. Under 20 a normal boss gets one mechanic
and no phases (Kyle, 29 Nov 2026); the last boss gets a minor late twist.

Heroic (Kyle, 17 Dec 2026): "heroics continue mechanisms of regular dungeon but an extra boss or two in Dungeons and old
bosses have stronger + new mechanics." Every boss below keeps its mechanic, harder, and gains a new one; and two bosses
are heroic only (zone.heroic_boss_positions, world/zone_manager.heroic_boss_positions): the Lens-Warden, who kept the
halls shut for nine hundred years, and Tunnel-Mother Krick, a Gnawer who has chewed in from below.

THE RULE: RINGING STONE. The halls are cut crystal and every death rings through them: when an enemy dies, every other
enemy in the fight takes a share of the dead one's health. Kill order matters on every trash pull, and in two boss
fights of seven, Callow's and the Slurry's, every add that drops chips its boss (the audit, 17 Dec 2026).

  Shotfirer Ness Callow   Fire in the Hole: 2 turns' warning, then a blast on the fuller row (brace that row).
                          Heroic: harder and faster, and her Powder Monkeys lob charges at the back row while they live.
  The Old Faceter         Polishing Wheel: spins up and hits harder every turn (a stun or interrupt jams it to zero).
                          Heroic: spins faster, and from half health a Change of Blade on the tank (brace).
  The Slurry              Settling: sheds silt that crawls back and heals it unless it's killed first.
                          Heroic: faster, and every silt it takes back makes it grow for good.
  Glass-Singer Ilsa Moor  Glass Voice: a resonance on one person that shatters them and their row at three (magic
                          dispel). Heroic: faster, and her echo sings a second resonance while it lives.
  Crew-Boss Maud Varrow   Got Your Healer: holds someone as a shield, and hitting her hurts them (a taunt or a stun
                          makes her drop them). Late twist: under 30% she blows the seam, grit on everyone every turn.
                          Heroic: the hostage bleeds, the seam goes at half, and her crew comes running.
  The Lens-Warden (heroic only)       Mirror Facets: spells come back for two turns, then the facets are open.
  Tunnel-Mother Krick (heroic only)   Cave-In: the roof on the whole party, shared; everyone braced shrinks it.
"""
from combat.encounters import boss, rule
from combat.encounters.base import (Encounter, braced, healer_of, is_interrupt, is_offensive, is_taunt, tank_of,
                                    unwarn, warn)
from combat.encounters.patterns import M, Patterned


def _row(a):
    from combat import rows
    return rows.row_of(a)


@rule("The Lapidary")
class RingingStone(Encounter):
    """Every trash fight in the Lapidary, and of the boss fights only Callow's and the Slurry's, where enemies dying is
    part of the fight (her powder monkeys, its silt). Kyle, 17 Dec 2026: "for teaching maybe about 25-30% of the
    fights max? I do want variety". Watches the living enemies after every turn; each one that died since the last
    look rings the stone, and every other living enemy takes a share of its health."""
    BOSS_FIGHTS = ("Shotfirer Ness Callow", "The Slurry")
    NORMAL = {"ring": 0.25}
    HEROIC = {"ring": 0.15}
    ATLAS_NAME = 'Ringing Stone'
    ATLAS = (
        ('Ringing Stone', 'In the halls, and in Callow\'s and the Slurry\'s fights, when an enemy dies the cut crystal '
                          'rings: every other enemy in the fight takes {pct:ring} of the fallen one\'s health as damage.'),
    )

    def start(self):
        self.prev = set(self.engine.living_enemies())
        self._told = False
        bosses = [e for e in self.engine.enemies if getattr(e, "is_boss", False)]
        self.on = not bosses or any(b.name in self.BOSS_FIGHTS for b in bosses)

    def monster_turn(self, monster):
        return False

    def after_turn(self, actor):
        if not self.on:
            return
        living = set(self.engine.living_enemies())
        dead = [e for e in self.prev if e not in living]
        self.prev = living
        if not dead or not living:
            return
        for d in dead:
            share = int(getattr(d, "max_health", 0) * self.v("ring"))
            if share <= 0:
                continue
            for e in list(living):
                if e.is_alive():
                    e.take_damage(share, "arcane")
            self.say(f"{d.name} falls and the crystal rings: every enemy still standing takes {share}.")
        if not self._told:
            self._told = True
            warn(self.engine, "ringing", "Ringing Stone: every enemy that falls hurts the rest", quiet=True)
        # a ring can kill; the next look picks those up and rings again
        self.prev = set(self.engine.living_enemies())


@boss("Shotfirer Ness Callow")
class ShotfirerNessCallow(Encounter):
    """Fire in the Hole: she sets a charge at whichever row holds more of the party, two turns out. Brace that row."""
    OWNS = ('Fire in the Hole',)
    DANGERS = ("party blast",)
    NORMAL = {"every": 4, "first": 3, "turns": 2, "blast": 0.24, "monkeys": 0}
    HEROIC = {"every": 4, "first": 2, "turns": 2, "blast": 0.5, "monkeys": 2, "monkey_hp": 0.05, "lob": 0.07, "kit_damage": 0.5}
    ATLAS = (
        ('Fire in the Hole', 'Every {v:every} turns, after a {turns:turns} warning, a blast on whichever row holds more '
                             'of the party: {dmg:blast} Fire damage to each, halved for anyone braced or shielded.'),
        ('Powder Monkeys', 'At the start of the fight {v:monkeys} Powder Monkeys join her; while they live they lob '
                           'charges at the back row every turn for {dmg:lob} Fire damage each.', {'when': 'monkeys'}),
    )

    def start(self):
        if self.v("monkeys"):
            self.summon("Splitstone Powder Monkey", self.v("monkeys"), role="monkey", hp=self.v("monkey_hp"),
                        row="back")
            self.say(f"\"Lads, light 'em!\" {self.boss.name}'s powder monkeys scramble up onto the crates.")

    def boss_turn(self):
        for m in self.adds("monkey"):
            back = [a for a in self.allies() if _row(a) == "back"]
            for a in back:
                self.hit(a, self.set_damage(self.v("lob")), "fire")
            if back:
                self.say(f"A {m.name} lobs a lit charge into the back row.")
        due = self.tele_due("hole")
        if due:
            row = due.get("row", "front")
            pool = [a for a in self.allies() if _row(a) == row]
            for a in pool:
                amt = self.set_damage(self.v("blast"))
                self.hit(a, amt // 2 if braced(a) else amt, "fire")
            self.say(f"FIRE IN THE HOLE! The charge goes up under the {row} row.")
            return True
        if not self.telegraphed("hole") and self.every(self.v("every"), self.v("first")):
            pool = self.allies()
            front = sum(1 for a in pool if _row(a) == "front")
            row = "front" if front >= len(pool) - front else "back"
            self.telegraph("hole", None, self.v("turns"), f"Fire in the Hole on the {row} row: brace or shield")
            self.__dict__["_tele"]["hole"]["row"] = row
            self.say(f"{self.boss.name} jams a charge into the rock by the {row} row and lights the fuse.")
            return True
        return False

    def hint(self, out):
        t = self.telegraphed("hole")
        if t:
            out["defend"] += [a for a in self.allies() if _row(a) == t.get("row")]
        out["focus"] += self.adds("monkey")


@boss("The Old Faceter")
class TheOldFaceter(Encounter):
    """Polishing Wheel: the wheel spins up every turn and every turn of spin makes it hit harder. Any stun or interrupt
    jams the clutch and the spin falls to nothing."""
    OWNS = ('Polishing Wheel', 'Change of Blade')
    DANGERS = ("ramp", "party blast")
    NORMAL = {"per_spin": 15, "cap": 5, "spin": 1, "full": 0.045, "blade": 0}
    HEROIC = {"per_spin": 20, "cap": 5, "spin": 2, "full": 0.55, "blade": 1.1, "blade_every": 4}
    ATLAS = (
        ('Polishing Wheel', 'Every turn the wheel spins up: {boss} deals {pctp:per_spin} more damage for each turn of '
                            'spin, up to {v:cap}. At full speed it throws grit over the whole party every turn, '
                            '{dmg:full} Physical damage each. A stun or an interrupt jams it back to nothing.'),
        ('Change of Blade', 'Below half health, every {v:blade_every} turns, after a 2-turn warning: {dmg:blade} '
                            'Physical damage to the tank, halved if they\'re braced.', {'when': 'blade'}),
    )

    def start(self):
        self.spin = 0
        self.boss._interruptible = True

    def _apply(self):
        if self.spin:
            self.effect_on(self.boss, "enc_spin", f"Polishing Wheel x{self.spin}", 99, kind="buff",
                           stat_mods={"damage_dealt_pct": self.spin * self.v("per_spin")})
            warn(self.engine, "wheel", f"The wheel's at {self.spin}: stun or interrupt to jam it", self.spin)
        else:
            self._strip(self.boss, "enc_spin")
            unwarn(self.engine, "wheel")

    def boss_turn(self):
        self.spin = min(self.v("cap"), self.spin + self.v("spin"))
        self._apply()
        if self.spin >= self.v("cap"):
            self.hit_all(self.v("full"), "physical")
            self.say(f"{self.boss.name}'s polishing wheel screams at full speed and throws grit over everyone.")
        due = self.tele_due("blade")
        if due:
            t = due["target"]
            if t is not None and t.is_alive() and t in self.allies():
                amt = self.set_damage(self.v("blade"))
                dealt = self.hit(t, amt // 2 if braced(t) else amt)
                self.say(f"The new blade comes down on {t.name} ({dealt}).")
            return True
        if (self.v("blade") and self.hp() <= 0.5 and not self.telegraphed("blade")
                and self.every(self.v("blade_every"), 1)):
            t = tank_of(self.engine) or self.pick()
            if t:
                self.telegraph("blade", t, 2, f"Change of Blade on {t.name}: brace")
                self.say(f"{self.boss.name} racks a fresh cutting blade into its arm and swings it over {t.name}.")
        return False

    def on_ability(self, actor, ability, target, ok):
        if ok and target is self.boss and self.spin and is_interrupt(ability):
            self.spin = 0
            self._apply()
            self.say(f"{actor.name} jams the clutch. The polishing wheel grinds down to a stop.")

    def end(self, victory):
        self.boss._interruptible = False

    def hint(self, out):
        if self.spin >= 2:
            out["interrupt"].append(self.boss)
        if self.telegraphed("blade"):
            out["defend"].append(self.telegraphed("blade")["target"])


@boss("The Slurry")
class TheSlurry(Encounter):
    """Settling: sheds silt that crawls back to it and heals it. Kill the silt first (and the stone rings on the
    Slurry every time one breaks)."""
    OWNS = ('Settling',)
    DANGERS = ("adds",)
    NORMAL = {"every": 5, "first": 2, "count": 2, "silt_hp": 0.05, "crawl": 3, "mend": 0.05, "grow": 0,
              "kit_health": 0.85}
    HEROIC = {"every": 3, "first": 2, "count": 3, "silt_hp": 0.04, "crawl": 2, "mend": 0.11, "grow": 14}
    ATLAS = (
        ('Settling', 'Every {v:every} turns, sheds {v:count} Settling Silt. Each one that is still alive {turns:crawl} '
                     'later crawls back in and heals {boss} for {hp:mend}.'),
        ('Grown', 'Each silt it takes back makes {boss} deal {pctp:grow} more damage for the rest of the fight.',
         {'when': 'grow'}),
    )

    def start(self):
        self.grown = 0

    def boss_turn(self):
        for s in self.adds("silt"):
            s._crawl = getattr(s, "_crawl", self.v("crawl")) - 1
            if s._crawl <= 0:
                s.current_health = 0
                self.boss.heal(int(self.boss.max_health * self.v("mend")))
                self.say(f"A Settling Silt crawls back into {self.boss.name} and it swells, mended.")
                if self.v("grow"):
                    self.grown += 1
                    self.effect_on(self.boss, "enc_grown", f"Grown x{self.grown}", 99, kind="buff",
                                   stat_mods={"damage_dealt_pct": self.grown * self.v("grow")})
        live = self.adds("silt")
        if live:
            warn(self.engine, "silt", f"{len(live)} silt crawling back: kill them first",
                 min(getattr(s, "_crawl", 0) for s in live))
        else:
            unwarn(self.engine, "silt")
        if self.every(self.v("every"), self.v("first")):
            made = self.summon("Settling Silt", self.v("count"), role="silt", hp=self.v("silt_hp"))
            for s in made:
                s._crawl = self.v("crawl")
            self.say(f"{self.boss.name} slumps and sheds {len(made)} heaps of silt. They start crawling back at once.")
            return True
        return False

    def hint(self, out):
        out["focus"] += self.adds("silt")


@boss("Glass-Singer Ilsa Moor")
class GlassSingerIlsaMoor(Encounter):
    """Glass Voice: a resonance on one party member, a magic effect that builds; at three it shatters them and hurts
    their row. A magic dispel clears it, and she picks someone new."""
    OWNS = ('Glass Voice', 'Duet')
    DANGERS = ("big hit",)
    NORMAL = {"every": 2, "cap": 3, "shatter": 0.45, "splash": 0.14, "echo": 0, "kit_damage": 0.85}
    HEROIC = {"every": 2, "cap": 3, "shatter": 1.25, "splash": 0.35, "echo": 1, "echo_hp": 0.1}
    ATLAS = (
        ('Glass Voice', 'Sings a resonance onto a party member, a stack every {v:every} turns (magic). At {v:cap} it '
                        'shatters: {dmg:shatter} Arcane damage to them and {dmg:splash} to the rest of their row.'),
        ('Duet', 'Her Echo sings a second resonance on someone else while it lives.', {'when': 'echo'}),
    )

    def start(self):
        self.voices = {"ilsa": None, "echo": None}
        self.since = 0
        if self.v("echo"):
            self.summon("Echo of Ilsa Moor", 1, role="echo", hp=self.v("echo_hp"), row="back")
            self.say("Her voice comes back off the gallery's crystal a beat late, and the echo starts singing too.")

    def _target(self, exclude):
        tank = tank_of(self.engine)
        return self.pick(exclude=tuple(x for x in (tank,) + tuple(exclude) if x is not None)) or self.pick()

    def _sing(self, voice):
        t = self.voices[voice]
        eid = f"enc_glass_{voice}"
        if t is None or not t.is_alive() or t not in self.allies() or self.effect(t, eid) is None:
            if t is not None and t.is_alive() and self.effect(t, eid) is None and getattr(self, f"_had_{voice}", 0):
                self.say(f"The resonance on {t.name} is cleared, and the note goes looking for someone else.")
            other = [x for k, x in self.voices.items() if k != voice and x is not None]
            t = self.voices[voice] = self._target(other)
            if t is None:
                return
        n = self.stack_on(t, eid, "Glass Voice", self.v("cap"), 99, dispel="magic")
        setattr(self, f"_had_{voice}", n)
        warn(self.engine, f"glass_{voice}", f"Glass Voice x{n} on {t.name}: dispel it (magic)", self.v("cap") - n, t)
        if n >= self.v("cap"):
            self._strip(t, eid)
            dealt = self.hit(t, self.set_damage(self.v("shatter")), "arcane")
            for a in [a for a in self.allies() if a is not t and _row(a) == _row(t)]:
                self.hit(a, self.set_damage(self.v("splash")), "arcane")
            self.say(f"The note peaks and {t.name} rings like glass and shatters ({dealt}), and the shards cut their row.")
            unwarn(self.engine, f"glass_{voice}")
            self.voices[voice] = None
            setattr(self, f"_had_{voice}", 0)

    def boss_turn(self):
        self.since += 1
        if self.since < self.v("every"):
            return False
        self.since = 0
        self._sing("ilsa")
        if self.adds("echo"):
            self._sing("echo")
        elif self.voices.get("echo") is not None:
            t = self.voices["echo"]
            self._strip(t, "enc_glass_echo")
            unwarn(self.engine, "glass_echo")
            self.voices["echo"] = None
        return False

    def hint(self, out):
        for voice, t in self.voices.items():
            if t is not None and getattr(self, f"_had_{voice}", 0) >= 2 and self.effect(t, f"enc_glass_{voice}"):
                out["dispel"].append((t, "magic"))
        out["focus"] += self.adds("echo")


@boss("Crew-Boss Maud Varrow")
class CrewBossMaudVarrow(Encounter):
    """Got Your Healer: she grabs someone (the healer if she can) and holds them in front of her. While she does, they
    can't act and every blow the party lands on her hurts them too. A taunt or a stun makes her drop them. Under 30% she
    blows the seam and grit comes down on everyone every turn. Heroic: the hostage bleeds, the seam goes at half health,
    and her crew comes running."""
    OWNS = ('Got Your Healer', 'Blow the Seam', 'Crew, To Me')
    DANGERS = ("party blast",)
    NORMAL = {"every": 6, "first": 3, "hold": 3, "share": 0.35, "bleed": 0, "seam_at": 0.3, "grit": 0.03, "crew": 0}
    HEROIC = {"every": 5, "first": 2, "hold": 3, "share": 0.55, "bleed": 0.12, "seam_at": 0.5, "grit": 0.22,
              "crew": 2, "crew_hp": 0.07, "kit_damage": 0.75}
    ATLAS = (
        ('Got Your Healer', 'Every {v:every} turns, grabs a party member (the healer first) and holds them for up to '
                            '{turns:hold}: they can\'t act, and {pct:share} of the damage the party deals to {boss} '
                            'lands on them. A taunt or a stun makes her let go.'),
        ('Blow the Seam', 'At {pct:seam_at} health: grit falls on the whole party every turn, {dmg:grit} Physical '
                          'damage each.'),
        ('Crew, To Me', 'At the same moment {v:crew} Splitstone crew come running to her.', {'when': 'crew'}),
    )

    def start(self):
        self.hostage, self.left = None, 0
        self.seen_hp = self.boss.current_health

    def _release(self, note):
        if self.hostage is not None:
            self._strip(self.hostage, "enc_hostage")
            self._strip(self.hostage, "enc_hostage_bleed")
        self.hostage, self.left = None, 0
        self.boss._interruptible = False
        unwarn(self.engine, "hostage")
        self.say(note)

    def boss_turn(self):
        if self.crossed(self.v("seam_at"), "seam"):
            self.say(f"\"If I'm not carrying it out, nobody is!\" {self.boss.name} kicks the last fuses lit. The seam "
                     f"cracks overhead.")
            warn(self.engine, "seam", "The seam is coming down: grit on everyone every turn", quiet=True)
            if self.v("crew"):
                self.summon("Splitstone Breacher", self.v("crew"), role="crew", hp=self.v("crew_hp"))
                self.say("\"Crew, to me!\" Two breachers come running out of the gallery.")
        if self.hp() <= self.v("seam_at"):
            self.hit_all(self.v("grit"), "physical")
        if self.hostage is not None:
            t = self.hostage
            if not t.is_alive() or t not in getattr(self.engine, "allies", []):
                self._release(f"{self.boss.name} lets the body drop.")
            else:
                self.left -= 1
                if self.v("bleed"):
                    self.hit(t, self.set_damage(self.v("bleed")))
                if self.left <= 0:
                    self._release(f"{self.boss.name} shoves {t.name} away. \"Not worth it.\"")
                else:
                    warn(self.engine, "hostage", f"{t.name} is her shield: taunt or stun her", self.left, t)
        elif self.every(self.v("every"), self.v("first")):
            tank = tank_of(self.engine)
            pool = [a for a in self.allies() if a is not tank]
            t = healer_of(self.engine, pool) or self.pick(pool)
            if t:
                self.hostage, self.left = t, self.v("hold")
                self.boss._interruptible = True
                self.effect_on(t, "enc_hostage", "Held Hostage", self.left + 1, is_stun=True)
                if self.v("bleed"):
                    self.effect_on(t, "enc_hostage_bleed", "Knife at the Throat", self.left + 1)
                warn(self.engine, "hostage", f"{t.name} is her shield: taunt or stun her", self.left, t)
                self.say(f"{self.boss.name} hooks {t.name} in front of her with a knife at their throat. \"Go on, "
                         f"hit me.\" A taunt or a stun makes her drop them.")
                self.seen_hp = self.boss.current_health
                return True
        return False

    def on_ability(self, actor, ability, target, ok):
        if self.hostage is None:
            self.seen_hp = self.boss.current_health
            return
        if ok and target is self.boss and (is_taunt(ability) or is_interrupt(ability)):
            self._release(f"{actor.name} makes {self.boss.name} drop {self.hostage.name}!")
            self.seen_hp = self.boss.current_health
            return
        lost = self.seen_hp - self.boss.current_health
        self.seen_hp = self.boss.current_health
        if lost > 0 and ok and is_offensive(ability) and actor is not self.hostage:
            t = self.hostage
            self.hit(t, int(lost * self.v("share")))

    def tick(self, actor):
        if self.hostage is None:
            self.seen_hp = self.boss.current_health

    def end(self, victory):
        self.boss._interruptible = False

    def hint(self, out):
        if self.hostage is not None:
            out["taunt"] = self.boss
            out["interrupt"].append(self.boss)
            out["hold_for"] += [a for a in self.allies() if a is not tank_of(self.engine)]
        out["focus"] += self.adds("crew")
        if self.hp() <= self.v("seam_at"):
            out["defend"] += [a for a in self.allies() if a.current_health / max(1, getattr(a, "health", 1)) < 0.4]


# ------------------------------------------------------------------- heroic only (zone.heroic_boss_positions)
@boss("The Lens-Warden")
class TheLensWarden(Patterned):
    """Kept the halls shut for nine hundred years, and isn't about to let anyone carry the lens out. Mirror Facets:
    spells come back on their casters for two turns, then the facets are open. A heavy blow on the tank besides."""
    KIT = (1.0, 0.85)
    MECHS = [M("reflect", "Mirror Facets", every=(5, 4), turns=(2, 2), power=(0.1, 1.0)),
             M("blow", "Seal Strike", at="tank", turns=2, power=(0.4, 1.6), every=(6, 4), first=3,
               answer="brace or shield the tank")]


@boss("Tunnel-Mother Krick")
class TunnelMotherKrick(Patterned):
    """A Gnawer who has chewed in from below, and the first the Shardcut's crews have seen this far up. Cave-In: the
    roof comes down on the whole party, one big hit shared; everyone braced shrinks it. Her diggers come with her."""
    KIT = (1.0, 1.15)
    MECHS = [M("soak", "Cave-In", every=(5, 4), turns=(2, 2), power=(0.6, 6.2), school="physical"),
             M("stack", "Gnawing Bite", at="tank", every=(3, 2), first=2, power=(0.03, 0.22), cap=(4, 5), lasts=(8, 8),
               dispel="disease", answer="cure the disease, or swap the tank")]
