"""
The Founders' Deep (21-25): the crypt under the Crownlands' Founders' Isles (tools/handbuilt_founders_deep.py).

Kyle, 17 Dec 2026: "Make the Dungeons fun, memorable, not boring tank and spanks... If the theme is disease, every boss
drops a disease." The theme here is the place: a crypt the Ascendancy is digging into for the Founders' Charter. Every
boss asks for something different: a taunt, a curse removed, area damage, a race, and a brace and the adds at the end.
From 20 to 25 a last boss gets two light phases at most (Kyle, 29 Nov 2026), and the others one mechanic each.

Heroic (Kyle, 17 Dec 2026): "an extra boss or two in Dungeons and old bosses have stronger + new mechanics". Every boss
keeps its mechanic, harder, and gains a new one; the Sexton stands in the Ossuary on a heroic run only.

THE RULE: RESTLESS DEAD. The founders' guard don't stay down. A Founders' Guard, Restless Shade or Marble Sentinel that
falls rises again once, at a share of its health, while any of its company still stands, unless fire or holy brought it
down. Fire and holy are the answer, and burying a pack all at once works too.

  Excavation-Master Dorran Teague  Set the Hounds: his crypt hounds go for the healer until someone taunts them off.
                                   Heroic: harder, and Blast the Seal across a row (brace).
  The Bound Herald                 The Charge Laid: a curse that jumps to someone new every turn until it's removed.
                                   Heroic: harder, and Hear Ye, a proclamation to interrupt.
  The Pallbearers                  Shared Weight: four bearers, one load; damage on one is shared by all, and every few
                                   turns the procession moves through the party. Area attacks carry it.
                                   Heroic: harder, and the Bearers' Dirge, a heal to interrupt.
  Lady Ermina Vael                 The Vigil Ends: a while into the fight she grieves harder every turn. A race.
                                   Heroic: harder and sooner, and Held in Grief on two of the party (magic dispel).
  Founder Casimir Ardenne (last)   Founder's Judgement on the tank (brace). From half health, Call the Founders: shades
                                   who shield him while they stand. Heroic: harder, and the Charter's Weight, a shared
                                   soak.
  The Sexton (heroic only)         Buried Alive: someone is out of the fight until the party hurts him enough; a
                                   spade across the tank; and Last Rites, a heal to interrupt.
"""
from combat.encounters import boss, rule
from combat.encounters.base import Encounter, braced, unwarn, warn
from combat.encounters.patterns import M, Patterned

#: the founders' guard and the things that woke with them (Restless Dead)
RESTLESS = ("Founders' Guard", "Restless Shade", "Marble Sentinel")


def _school(ability):
    s = getattr(ability, "damage_school", None)
    return str(getattr(s, "value", s) or "").lower()


@rule("The Founders' Deep")
class RestlessDead(Encounter):
    """Every fight in the Founders' Deep, trash included. A guardian or shade that falls rises once, at a share of its
    health, while any enemy is still standing, unless the blow that dropped it was fire or holy. It rises as a fresh
    summon (the engine's own reinforcement path), never by raising the dead monster itself."""
    NORMAL = {"rise": 0.3}
    HEROIC = {"rise": 0.4}
    ATLAS_NAME = 'Restless Dead'
    ATLAS = (
        ('Restless Dead', 'A Founders\' Guard, Restless Shade or Marble Sentinel that falls rises again once at '
                          '{pct:rise} of its health while any of its company still stands, unless fire or holy '
                          'brought it down.'),
    )

    def start(self):
        self.prev = set(self.engine.living_enemies())
        self.last = {}
        self._told = False

    def monster_turn(self, monster):
        return False

    def on_ability(self, actor, ability, target, ok):
        if ok and target is not None and not isinstance(target, (list, tuple)):
            self.last[id(target)] = _school(ability)

    def after_turn(self, actor):
        living = set(self.engine.living_enemies())
        dead = [e for e in self.prev if e not in living]
        self.prev = living
        for d in dead:
            if getattr(d, "name", None) not in RESTLESS or getattr(d, "_risen", False):
                continue
            if self.last.get(id(d), "") in ("fire", "holy"):
                self.say(f"{d.name} falls, burned or blessed, and stays down.")
                continue
            now = [e for e in self.engine.living_enemies() if e.is_alive()]
            if not now:
                continue
            self.boss = now[0]
            share = max(0.01, d.max_health * self.v("rise") / max(1, self.boss.max_health))
            made = self.summon(d.name, 1, role="risen", hp=share, level=getattr(d, "level", None))
            for m in made:
                m._risen = True
            if made:
                self.say(f"{d.name} drags itself back up. Fire or holy would have kept it down.")
                if not self._told:
                    self._told = True
                    warn(self.engine, "restless", "Restless Dead: guardians rise once unless fire or holy finishes "
                                                  "them", quiet=True)
        self.prev = set(self.engine.living_enemies())


@boss("Excavation-Master Dorran Teague")
class ExcavationMasterTeague(Patterned):
    """Runs the Lord-Warden's dig, with his crypt hounds. Set the Hounds: his kit calls the hounds, and they go for the
    healer until someone taunts them off."""
    DANGERS = ("adds",)
    KIT = (1.6, 1.25)
    MECHS = [M("fixate", "Set the Hounds", every=(5, 4), first=3, creatures=["Crypt Hound"]),
             M("row", "Blast the Seal", heroic=True, every=(0, 5), first=4, turns=2, power=(0.0, 0.85), school="fire")]
    SAVAGE = (0.1, 0.28)         # each fixed hound, on the healer, every boss turn

    def boss_turn(self):
        if self.st.get("set_the_hounds"):
            from combat.encounters.base import healer_of
            hounds = self.kit_adds("Crypt Hound")
            h = healer_of(self.engine, self.allies())
            if hounds and h is not None:
                dealt = self.hit(h, self.set_damage((self.SAVAGE[1] if self.heroic else self.SAVAGE[0]) * len(hounds)))
                self.say(f"The crypt hounds savage {h.name} ({dealt}). Taunt them off!")
        return super().boss_turn()


@boss("The Bound Herald")
class TheBoundHerald(Patterned):
    """Proclaimed the founders' charges in life, and still does. The Charge Laid: a curse that jumps to someone new each
    turn until it's removed."""
    DANGERS = ("killing DoT",)
    KIT = (1.4, 1.0)
    MECHS = [M("spread", "The Charge Laid", every=(4, 3), first=2, power=(0.1, 0.32), dispel="curse",
               school="shadow"),
             M("cast", "Hear Ye", heroic=True, every=(0, 5), first=3, window=2, power=(0.0, 0.7), school="holy")]


@boss("The Pallbearers")
class ThePallbearers(Encounter):
    """Four bearers carrying a founder's bier, and they won't set it down. Shared Weight: the load is shared, so damage
    on any one of them is spread across all four. Area damage carries it; one target at a time takes four times as
    long. Every few turns the procession moves, through whoever's in the way. Heroic: the Bearers' Dirge mends them all
    unless it's interrupted."""
    OWNS = ('The Procession Moves', "Bearers' Dirge")
    DANGERS = ("party blast",)
    NORMAL = {"kit_health": 0.3, "kit_damage": 1.4, "bearers": 3, "every": 4, "moves": 0.15, "dirge": 0}
    HEROIC = {"kit_health": 0.3, "kit_damage": 1.25, "bearers": 3, "every": 3, "moves": 0.6, "dirge": 0.12, "dirge_every": 4}
    ATLAS = (
        ('Shared Weight', 'Four bearers share the bier: damage on any of them is spread evenly across all that stand.'),
        ('The Procession Moves', 'Every {v:every} turns, {dmg:moves} Physical damage to every party member.'),
        ("Bearers' Dirge", 'Every {v:dirge_every} turns, a 2-turn cast: it mends every bearer for {hp:dirge}. '
                           'Interrupt it.', {'when': 'dirge'}),
    )

    def start(self):
        self.summon("Pallbearer", self.v("bearers"), role="bearer", hp=1.0)
        self.say("Four bearers lift the founder's bier together. Whatever you do to one, all four carry.")
        warn(self.engine, "weight", "Shared Weight: damage on one bearer is shared by all; area attacks carry it",
             quiet=True)

    def _bearers(self):
        return [b for b in [self.boss] + self.adds("bearer") if b.is_alive()]

    def tick(self, actor):
        bs = self._bearers()
        if len(bs) < 2:
            return
        frac = sum(b.current_health / max(1, b.max_health) for b in bs) / len(bs)
        for b in bs:
            b.current_health = max(1, int(b.max_health * frac))

    def boss_turn(self):
        held = self.gathered()
        if held:
            for b in self._bearers():
                b.heal(int(b.max_health * self.v("dirge")))
            self.say("The bearers' dirge rises and the bier's weight settles on them more lightly. They're mended.")
            unwarn(self.engine, "dirge")
            return True
        if self.v("dirge") and not self.casting() and self.every(self.v("dirge_every"), 3):
            self.gather("Bearers' Dirge", window=2)
            warn(self.engine, "dirge", "Bearers' Dirge: interrupt it", 2)
            return True
        if self.every(self.v("every"), 2):
            self.hit_all(self.v("moves"), "physical", braced_halves=True)
            self.say("The procession moves, and the bier comes through the party.")
            return True
        return False

    def end(self, victory):
        if victory:
            for b in self.adds("bearer"):
                b.current_health = 0

    def hint(self, out):
        if self.casting():
            out["interrupt"].append(self.boss)


@boss("Lady Ermina Vael")
class LadyErminaVael(Patterned):
    """The founder who keeps a vigil for the others. The Vigil Ends: a while into the fight her grief breaks, and she
    hits harder every turn after it. Heroic: sooner and harder, and Held in Grief on two of the party (magic dispel)."""
    DANGERS = ("ramp",)
    KIT = (1.4, 1.2)
    MECHS = [M("timer", "The Vigil Ends", after=(6, 10), per=(15, 19), cap=(8, 8)),
             M("hold", "Held in Grief", heroic=True, every=(0, 5), first=3, count=(0, 1), turns=(0, 2),
               power=(0.0, 0.3), school="shadow")]


@boss("Founder Casimir Ardenne")
class FounderCasimirArdenne(Patterned):
    """House Ardenne's founder, risen to keep the Charter where it lies. Founder's Judgement on the tank, warned (brace).
    From half health, Call the Founders: shades who shield him while any of them stands (kill them). Heroic: the
    Charter's Weight, shared by the whole party."""
    DANGERS = ("big hit", "adds")
    KIT = (1.1, 0.75)
    PHASES = (0.5,)
    PHASE_LINES = ("\"You'd take the Charter? Then answer to all of us.\" The founders' shades rise round the bier.",)
    MECHS = [M("blow", "Founder's Judgement", at="tank", every=(5, 4), first=2, turns=2, power=(0.34, 1.15),
               answer="brace or shield the tank"),
             M("summon", "Call the Founders", phase=2, every=(1, 1), first=1, creature="Shade of a Founder", count=(2, 3),
               hp=(0.05, 0.07), damage=(0.3, 0.45)),
             M("soak", "The Charter's Weight", heroic=True, phase=2, every=(0, 5), first=2, turns=2, power=(0.0, 2.2))]
    SHIELD = (0.35, 0.5)          # damage_taken_pct is a FRACTION (25 here once meant immune)

    def tick(self, actor):
        super().tick(actor)
        shades = self.adds("call_the_founders") if hasattr(self, "st") else []
        if shades and self.boss.is_alive():
            pct = self.SHIELD[1] if self.heroic else self.SHIELD[0]
            self.effect_on(self.boss, "enc_founders", "The Founders Stand With Him", 99, kind="buff",
                           stat_mods={"damage_taken_pct": -pct})
            warn(self.engine, "founders", "The founders shield him: kill the shades", quiet=True)
        elif self.effect(self.boss, "enc_founders"):
            self._strip(self.boss, "enc_founders")
            unwarn(self.engine, "founders")

    def hint(self, out):
        super().hint(out)
        out["focus"] += self.adds("call_the_founders")


@boss("The Sexton")
class TheSexton(Patterned):
    """Heroic only, in the Ossuary: he buries the living with the dead. Buried Alive: someone is out of the fight until
    the party hurts him enough to dig them out; his spade across the tank; and Last Rites, a heal to interrupt."""
    DANGERS = ("big hit",)
    KIT = (1.0, 1.9)
    MECHS = [M("remove", "Buried Alive", every=(6, 4), first=3, turns=(3, 3), free=(0.06, 0.08), dot=(0.03, 0.3),
               school="physical", at="other"),
             M("blow", "Sexton's Spade", at="tank", every=(5, 3), first=2, turns=2, power=(0.5, 2.3)),
             M("cast", "Last Rites", every=(7, 4), first=3, window=2, power=(0.08, 0.22), effect="heal")]
