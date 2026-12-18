"""
Turn meter system. Continuous meter-based turn order (Fear & Hunger style).
Characters accumulate turn meter at different rates based on AGI and Haste.
"""
from config import TURN_THRESHOLD, AGI_TO_TURN_SPEED


class TurnMeter:
    """Manages turn order for a group of combatants."""
    
    def __init__(self, combatants):
        """Initialize turn meter with list of characters."""
        self.combatants = combatants  # List of Character objects
        self.turn_queue = []  # Characters waiting for their turn
        self.current_turn_char = None
        
        # Initialize turn meters for all combatants
        for char in combatants:
            char.turn_meter = self._opening_meter(char)
            self._refresh_turn_speed(char)

    #: How much of a head start a combatant can start a fight with, as a fraction of
    #: TURN_THRESHOLD. See _opening_meter.
    OPENING_SPREAD = 0.45 * 0.75        # the same head start in turns since a medium action became 0.75 of the meter

    @staticmethod
    def _opening_meter(char):
        """A small random head start, so identical creatures do not act in lockstep.

        Kyle, 2026-10-31: "For group battles it looks like everyone just attacks at the same
        time. Theres no turn order."

        The meter system was working - it reads Agility and Haste every tick and a fast
        character really does act sooner. The problem was the starting line: EVERY combatant
        began on exactly 0.0, so four Mangrove Stiltstalkers with identical Agility crossed the
        threshold on the same tick and went on crossing it together for the whole fight. Four
        identical creatures acting identically is not a missing turn order, it is a turn order
        with nothing to order by, and it reads to a player as "they all went at once".

        A random opening offset breaks that tie once, at the start, and the meter does the rest.
        It is deliberately smaller than a full turn (0.45) so it shuffles who goes first within a
        round without ever handing anyone a free extra turn - the thing that decides how OFTEN
        you act stays Agility and Haste, which is what Kyle asked for.
        """
        from config import TURN_THRESHOLD
        import random as _random
        return _random.uniform(0.0, TURN_THRESHOLD * TurnMeter.OPENING_SPREAD)

    @staticmethod
    def _refresh_turn_speed(char):
        """Recompute char.turn_speed from current Agility/speed AND Haste.

        THE ACTUAL FIX: turn_speed used to be set ONCE here at combat
        start from Agility/speed alone and never touched again - so
        Haste (a real, displayed character stat computed from Intellect+
        Agility, see Character._recalculate_derived_stats) had genuinely
        no effect on anything. A Hunter stacking Haste talents (Icy
        Veins-style buffs, Improved Aspect of the Hawk, etc) gained a
        bigger number on their character sheet and nothing else.

        Haste is treated as a percentage bonus on top of the base
        Agility-derived speed, matching how it's already computed and
        displayed elsewhere (Character.haste is stored as a percentage-
        like value, e.g. "20" meaning +20%) - consistent with how
        stat_mods keys like "crit_chance_spell" already use a 0-100 scale
        rather than a 0.0-1.0 fraction.

        Called every tick (see update() below) rather than once, so a
        buff or debuff that changes Agility or Haste mid-fight (Icy
        Veins, a slow debuff, Frenzy) takes effect on the very next
        meter tick - not frozen at whatever it was when combat started.
        """
        if getattr(char, "is_pet", False):
            # A pet has Agility now (entities/pet.py), but its pace stays what it always was: 1.0, then haste (its
            # owner's). The templates' own "speed" was never read (a Pet had no speed attribute), so turning it on
            # would re-pace every pet; that's a separate call.
            base_speed = 1.0
        elif hasattr(char, "agility"):
            base_speed = 1.0 + (char.agility / 100.0)
        elif hasattr(char, "speed"):
            base_speed = char.speed
        else:
            base_speed = 1.0

        haste_pct = getattr(char, "haste", 0.0)
        # Status-effect haste mods (a debuff reducing Haste, e.g. this
        # session's Concussion Blow/Shockwave placeholders) stack on top
        # of the character's own computed Haste stat, same as any other
        # stat_mod.
        # Only for entities that do NOT already fold status stat_mods into
        # their own `haste`. A Character does: every effect's stat_mods go
        # through the bonus pool in _recalculate_derived_stats, which sets
        # self.haste - so adding them again here counted every haste buff
        # TWICE, making a `haste: 20` proc worth about 40% turn speed. Data in
        # this game uses values up to 40, so the error was large and
        # game-wide. A Monster has no derived-stat pass and no self.haste at
        # all, so for monsters this IS the only source and must stay.
        if (hasattr(char, "get_status_stat_mod")
                and not hasattr(char, "_recalculate_derived_stats")):
            haste_pct += char.get_status_stat_mod("haste")

        # enemy tempo (CombatEngine._enemy_tempo): an outnumbered enemy acts more often, each hit smaller
        # a floor: a heavy slow (boss_mechanics_playbook, 18 Dec 2026) makes someone slow, never frozen or backwards
        char.turn_speed = base_speed * max(0.25, 1.0 + haste_pct / 100.0) * getattr(char, "_tempo", 1.0)
    
    def update(self, dt):
        """Advance turn meters. Returns character who should act next (or None)."""
        # A STUNNED COMBATANT STILL FILLS THEIR METER. They lose the turn
        # when it arrives (CombatEngine.update consumes it), rather than
        # never being given one.
        #
        # Freezing the meter here instead was a DEADLOCK, and it made every
        # stun in the game permanent:
        #
        #     no meter  ->  never takes a turn
        #     never takes a turn  ->  tick_status_effects never runs on them
        #       (CombatEngine._end_turn ticks the actor who just acted, and
        #        only them, which is correct and must stay that way)
        #     never ticks  ->  the stun's duration never decrements
        #     duration never decrements  ->  no meter, forever
        #
        # Measured: a ONE-turn stun was still at duration 1 after the other
        # side had taken 285 turns. Reported from a live Sunken Grotto run -
        # a druid tank held by Riptide Hex, which is a 1-turn stun riding a
        # 4-cooldown hit, with no message to say why the turn kept being
        # skipped. In a party of two that is unwinnable.
        #
        # The duration is a number of TURNS, so the turn has to actually
        # happen for the stun to mean anything at all.
        # NOBODY FILLS WHILE A TURN IS WAITING. The meter used to keep filling everyone on every tick, then hand the
        # turn to the single fullest meter. Whoever filled fastest then pulled further ahead each tick than one turn
        # could spend, and the slower side was starved outright: found 26 Nov 2026 when enemy tempo made a boss 2.5x
        # and its adds 3.75x, and a party of five took zero turns in a whole fight with every meter past 1,000. Holding
        # the fill while anyone is ready settles the waiting turns in order first, so the turn order depends only on
        # speed, never on how big a tick the caller happened to take.
        ready = any(c.is_alive() and c.turn_meter >= TURN_THRESHOLD for c in self.combatants)
        for char in self.combatants:
            if char.is_alive():
                self._refresh_turn_speed(char)
                if not ready:
                    char.turn_meter += (char.turn_speed * AGI_TO_TURN_SPEED * 100.0 * dt)
        
        # Find next character to act
        next_char = None
        for char in self.combatants:
            if char.is_alive() and char.turn_meter >= TURN_THRESHOLD:
                if next_char is None or char.turn_meter > next_char.turn_meter:
                    next_char = char
        
        return next_char
    
    def add_combatant(self, char, head_start=0.0):
        """Bring a combatant into a fight already in progress.

        Needed by summons: until bosses could call for help, every
        combatant existed before the first tick and this list never
        changed. A summoned add that is not registered here never
        accumulates turn meter, so it stands in the fight and never acts -
        which is worse than not summoning it.

        `head_start` is a fraction of TURN_THRESHOLD. 0 means the add waits
        its full turn before acting, which is the right default: arriving
        AND swinging in the same instant reads as the boss getting two
        turns out of one.
        """
        if char in self.combatants:
            return
        self.combatants.append(char)
        char.turn_meter = TURN_THRESHOLD * max(0.0, min(1.0, head_start))
        self._refresh_turn_speed(char)

    def consume_turn(self, char, speed=0.75):
        """Character takes their turn. Reset their meter to whatever
        overflowed past the threshold, not a hard 0.

        A character with enough Haste can accumulate meter well past
        TURN_THRESHOLD in a single tick (e.g. two turns' worth at once) -
        resetting straight to 0 every time would throw away that
        overflow and silently cap effective haste at "one turn per
        threshold crossing," which defeats the point of building Haste
        in the first place. Carrying the remainder forward means a
        high-Haste character genuinely can end up acting again sooner,
        which is the real translation of "extra actions" into this
        meter-based (rather than fixed-round) turn system.
        """
        if char in self.combatants:
            # CAST SPEED (combat/abilities.CAST_SPEEDS, 15 Nov 2026): a quick spell spends 0.6 of a turn, a slow one
            # 1.5 - which can leave the meter below zero, so the slow caster waits longer for its next turn
            char.turn_meter = max(-TURN_THRESHOLD, char.turn_meter - TURN_THRESHOLD * speed)
    
    # ------------------------------------------------------------------ the turn timeline (docs/turn_timeline_design.md)
    # Kyle, 20 Nov 2026: a bar down the right of combat where "the order flows down like water. Whoever is at the top is
    # last, whoever is at the bottom is moving next", and hovering a spell shows where its caster would land. Everything
    # here reads the same numbers update() and consume_turn() use, so the bar shows what will happen, not a guess.

    def fill_rate(self, char, extra_haste=0.0):
        """How fast this combatant's meter fills, in meter per second, with any extra haste a spell would add."""
        self._refresh_turn_speed(char)
        rate = char.turn_speed * AGI_TO_TURN_SPEED * 100.0
        if extra_haste:
            own = getattr(char, "haste", 0.0) or 0.0
            rate *= (100.0 + own + extra_haste) / max(1.0, 100.0 + own)
        return max(1e-6, rate)

    def time_to_turn(self, char):
        """Seconds of meter time until this combatant's next turn (0 if it's due now)."""
        return max(0.0, (TURN_THRESHOLD - char.turn_meter) / self.fill_rate(char))

    def time_after_cast(self, char, speed=0.75, extra_haste=0.0):
        """Where the caster's next turn would fall after a spell of this speed: the same sum consume_turn() does,
        then the time to fill back up, at the haste the spell would leave them with."""
        meter = max(-TURN_THRESHOLD, char.turn_meter - TURN_THRESHOLD * speed)
        return max(0.0, (TURN_THRESHOLD - meter) / self.fill_rate(char, extra_haste))

    def timeline_scale(self):
        """The bar's height in meter time: one whole meter for the slowest living combatant, which is a long cast, so
        instant, short, medium and long land on the quarter marks (Kyle, 21 Nov 2026: "Instant should lift .25 of the
        bar max"). Anything later sits at the top."""
        living = [c for c in self.combatants if c.is_alive()]
        if not living:
            return 1.0
        return TURN_THRESHOLD / min(self.fill_rate(c) for c in living)

    def timeline(self):
        """[(combatant, place)] for everyone alive, place 0 (moves next) to 1 (a full slow turn away) and above."""
        scale = self.timeline_scale()
        return [(c, self.time_to_turn(c) / scale) for c in self.combatants if c.is_alive()]

    def get_turn_order_preview(self):
        """Return sorted list of characters by turn meter (for UI display)."""
        alive_chars = [c for c in self.combatants if c.is_alive()]
        return sorted(alive_chars, key=lambda c: c.turn_meter, reverse=True)
