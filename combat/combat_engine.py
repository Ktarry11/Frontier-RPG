"""
Combat engine. Full ability system with resources and turn-based cooldowns.
Handles Character (player) vs Monster (enemy) - two DIFFERENT class systems.
"""
import random
from enum import Enum
from combat.turn_meter import TurnMeter
from combat.status_effects import StatusEffect, EffectType
from entities.loot_generator import LootGenerator
from entities.boss_loot import get_fixed_boss_loot_all, shares_hoard


class CombatAction(Enum):
    ABILITY = "ability"
    DEFEND = "defend"
    ITEM = "item"
    FLEE = "flee"


#: what a party aura is called on the buff bar, by the stat it carries (CombatEngine._party_auras)
AURA_NAMES = {"crit_chance_spell": "Elemental Oath"}


class CombatEngine:
    """Combat system with abilities and resources."""
    
    #: Eating and drinking stop the moment a fight starts - see
    #: StatusEffectMixin.break_consumable_regen for why that rule is what keeps food from replacing
    #: potions outright.
    def _break_resting(self):
        for member in ([self.player] + list(getattr(self.party, "members", []))
                       if self.party else [self.player]):
            if hasattr(member, "break_consumable_regen"):
                member.break_consumable_regen()

    def __init__(self, player, enemy, party=None, enemies=None, zone=None):
        """
        Multi-combatant turn-based encounter.

        Backwards compatible with the old 1v1 signature: passing a single
        `player` and `enemy` still works and simply creates a one-member
        party against a one-member enemy group. `party` (an entities.Party)
        and `enemies` (a list of Monsters) are the multi-combatant path.

        The player controls EVERY ally, FF-style - there is no companion AI.
        Allies and enemies share one turn meter, so a fast Rogue really does
        act more often than a slow Thunder Lizard.

        zone: the real zone-key string combat is happening in (e.g.
        "valley_of_trials" or a cave name like "burning_blade_coven") -
        used only to feed QuestManager.record_kill's zone-restricted
        objectives (see _resolve_victory). None is fine for any test/
        script path that doesn't care about quest tracking - it just
        means zone-gated kill objectives won't advance from that fight,
        same as if the fight happened somewhere with no matching quest.
        """
        from entities.party import Party

        self.player = player
        self.party = party if party is not None else Party(player)
        self.zone = zone
        # a heroic run (world/heroic.py): heroic loot, rep past Revered, and a tabard takes the kill rep
        try:
            from world.heroic import active as _heroic_active
            self.heroic = bool(_heroic_active(zone))
        except Exception:
            self.heroic = False
        try:                                  # and a mythic one on top of it (world/mythic.py)
            from world.mythic import active as _mythic_active
            self.mythic = bool(_mythic_active(zone))          # it never says yes unless the run is a heroic one too
        except Exception:                     # noqa: BLE001
            self.mythic = False
        # a timewalking run (world/timewalking.py): everybody fights at the dungeon's level, even a recruit who joined
        # at the door or a game loaded mid-run, and every boss pays Waymarks
        try:
            from world import timewalking as _tw
            self.timewalk = (not self.heroic) and bool(_tw.active(zone))
            if self.timewalk:
                _tw.ensure_party(self.party)
        except Exception as exc:  # noqa: BLE001
            print(f"WARNING: timewalking setup failed: {exc}")
            self.timewalk = False
        self._break_resting()

        # Keep .enemy pointing at a live enemy for any legacy caller, but the
        # real list is self.enemies.
        self.enemies = list(enemies) if enemies else ([enemy] if enemy else [])
        self.enemy = self.enemies[0] if self.enemies else None
        # A pack made before the player changed their Difficulty setting takes the new health now
        # (world/player_difficulty.py, world/difficulty.refresh_health).
        try:
            from world.difficulty import refresh_health
            for _e in self.enemies:
                refresh_health(_e)
        except Exception:
            pass

        self.allies = self.party.members

        # Active pets ride alongside their owner as extra allies, but are
        # NOT party members (see entities/pet.py's module docstring for
        # why - party.members is capped at 5 recruited Characters, and a
        # pet is neither recruited nor a Character). Built fresh from
        # whichever party members currently have an active_pet, in the
        # same order as their owners, so a pet always sits right after
        # its owner in turn-order previews and UI lists.
        # all_pets, not active_pet: Tinker Mechanics and Necromancer
        # Animation field several at once (see Character.extra_pets), and
        # reading only the primary left every additional construct sitting
        # out of the fight it was summoned into.
        self.pets = [pet for m in self.allies for pet in getattr(m, "all_pets", None)
                     or ([m.active_pet] if getattr(m, "active_pet", None) else [])]

        self.combatants = self.allies + self.pets + self.enemies
        from combat import laws as _laws
        _laws.begin(self.allies, self)                       # the constellation's rules start again (combat/laws.py)
        # Every fight starts with no totems down (combat/totems.py).
        for _a in self.allies:
            if hasattr(_a, "active_totems"):
                _a.active_totems = {}

        # ENEMY TEMPO (Kyle, 26 Nov 2026: "enemies NEVER go before us? ... so its either omfg one shot or nothing?";
        # chose "more, smaller turns"). The meter is fair per combatant, but five heroes and two pets against one
        # boss is seven turns to its one, so a boss tuned to threaten a party had to put all of it into a rare,
        # enormous swing (a 1,000-damage Whirlwind on everyone). Enemies outnumbered more than two to one now act
        # proportionally more often, up to 3x, and every hit shrinks by the same factor (Monster.
        # damage_output_multiplier reads _tempo): the same damage over a fight, delivered as steady pressure. A solo
        # player, or a fair fight, is untouched (the balance sims fight solo, so their numbers don't move).
        self.enemy_tempo = self._enemy_tempo()
        for m in self.enemies:
            m._tempo = self.enemy_tempo

        # Combat state
        self.turn_meter = TurnMeter(self.combatants)
        self.current_actor = None
        self.combat_log = []
        self.is_active = True
        self.combat_phase = "action"
        self.loot_generator = LootGenerator()
        self.loot_dropped = None   # last Item dropped, for the victory screen
        self.exp_earned = 0        # total XP awarded this fight, for the victory screen
        self.loot_gained = []      # every Item dropped this fight
        #: Drops the player could NOT take because their bags were full. Kyle,
        #: 2026-10-31, after reporting that no Grom's Rest boss dropped loot:
        #: "Ooooooh fuck bro I'm dumb. My bags are full." He was not dumb - the
        #: game knew, and said so only in the COMBAT LOG, while the victory panel
        #: he was actually looking at showed nothing at all. "Nothing dropped"
        #: and "something dropped and you could not carry it" rendered
        #: identically, which is how a full bag reads as six broken bosses.
        #: Equipment, epics and recipe scrolls INSERT at the front; vendor
        #: trash and material drops append. The victory banner only has room to
        #: name three, and losing a boss weapon matters more than losing a
        #: Choice Demon Horn.
        self.loot_missed = []
        #: names among them that went to the mailbox instead (_no_room): a boss's better things and every collectable
        self.loot_posted = []
        #: THE VICTORY WINDOW (ui/victory_window.py) turns `loot_window` on, for a fight with somebody there to look at it. What there's no room for,
        #: and what the player's own rules leave (world/loot_rules.py), then waits in `loot_left` until it shuts. A co-op fight rolls for its loot, so it never does.
        self.loot_window = False
        self.loot_left = []
        # What each ally remembers about THIS fight only (how often they have used an ability,
        # who they hit last) - see Ability._cast_riders.
        for _ally in self.party.members:
            _ally._fight_uses = {}
            _ally._attack_streak = (None, 0)
            _ally._fight_turns = 0
            _ally._turns_below_half = 0
            _ally._health_history = []
            _ally._damage_tally = 0
            _ally._next_cast_sure = False
            _ally._fight_party = self.party.members     # the fallen included
        self._party_auras()
        self._sworn_openings()
        #: Abilities paid for and not yet landed: see queue_delayed.
        self._delayed = []
        self.copper_earned = 0     # coin dropped this fight (humanoids only), for the victory screen
        self.trash_gained = 0      # vendor trash items picked up this fight
        self.trash_value = 0       # their total sell value in copper
        self.trash_names = []      # [(name, price)] of each, for the card on that line of the victory window
        self.victory = False
        #: Set by execute_flee. Distinct from `victory` being False, which
        #: otherwise means a wipe - the result screen has to tell "you ran"
        #: apart from "you died", and only one of those should offer loot.
        self.fled = False

        # Threat table: {enemy: {ally: threat_value}}. Per-enemy rather than
        # one shared pool, since two different monsters in the same fight
        # can (and in real WoW do) end up focused on different party
        # members - a table shared across all enemies would force them to
        # always agree on one target. Populated lazily (see gain_threat/
        # get_threat) so fights with no tank-style abilities in play never
        # allocate anything and default_target_for's random-choice fallback
        # below is untouched for them - existing non-tank content keeps
        # working exactly as it did before this system existed.
        self.threat_tables = {}
        #: each enemy's current target, for sticky aggro (see threat_weighted_target)
        self._aggro = {}
        self._seed_pull_threat()
        # ENCOUNTER SCRIPTS (combat/encounters): a dungeon's rule and its bosses' signatures
        try:
            from combat import encounters as _enc
            _enc.attach(self)
        except Exception as _e:                                    # noqa: BLE001
            self._encounters = []
            self.combat_log.append(f"(encounter script failed to start: {type(_e).__name__}: {_e})")
        # THE DUNGEON ATLAS (world/atlas.py): a dungeon boss in this fight is now known to the account
        try:
            from world import atlas as _atlas
            _atlas.on_boss_fight(self)
        except Exception:                                          # noqa: BLE001
            pass

    # ------------------------------------------------------------------
    # Combatant queries
    # ------------------------------------------------------------------

    def living_allies(self):
        """Every living party member AND active pet - pets are allies for
        targeting purposes (buffs/heals can reach them, enemy_aoe never
        does), even though they're excluded from self.allies/party.members
        itself (see the pets-are-not-party-members note in __init__)."""
        # A party member taken out of the fight by an encounter (swallowed, filed away, pinned to the ceiling,
        # combat/encounters/base.remove) can't be targeted, healed or hit until they're back.
        from combat.encounters.base import is_removed
        out = [a for a in self.allies + self.pets if a.is_alive() and not is_removed(a)]
        # TWO PLACES AT ONCE (23 Dec 2026, the Fallen Bluff's cage and cloak): on an enemy's turn it only sees who's
        # where it is. Heals still reach everybody, so an ally's turn isn't narrowed.
        eye = getattr(self, "_eye", None)
        if eye is not None and not self.is_ally(eye):
            where = getattr(eye, "_enc_place", None)
            out = [a for a in out if getattr(a, "_enc_place", None) == where]
        return out

    def alive_allies(self):
        """Every living ally, removed or not: what decides a wipe."""
        return [a for a in self.allies + self.pets if a.is_alive()]

    def living_enemies(self):
        out = [e for e in self.enemies if e.is_alive()]
        eye = getattr(self, "_eye", None)
        if eye is not None and self.is_ally(eye):
            where = getattr(eye, "_enc_place", None)
            out = [e for e in out if getattr(e, "_enc_place", None) == where]
        return out

    def enemies_in_reach(self, actor):
        """The living enemies this one can get at: the ones in the same place (combat/encounters/base.put)."""
        where = getattr(actor, "_enc_place", None)
        return [e for e in self.enemies if e.is_alive() and getattr(e, "_enc_place", None) == where]

    def summon_enemies(self, summoner, monsters, head_start=0.0):
        """Bring reinforcements into a fight already in progress.

        Kyle, 7 Nov: "build the boss summon add mechanics." Before this,
        tools/audit_boss_threat reported 0 of 358 bosses presenting "adds to
        handle", and the reason was structural the same way the stun was -
        the enemy list was built once in __init__ and nothing could ever
        append to it.

        Three things have to happen or a summoned add is scenery:

          enemies        so it can be targeted and counts toward the fight
                         being over
          combatants     so take_damage, AoE and row resolution see it
          turn_meter     so it ever gets a turn - see
                         TurnMeter.add_combatant

        Adds are marked is_summoned, which _calculate_exp_reward and the
        loot roll both check. A boss that can call help every six turns
        would otherwise be an infinite XP and loot faucet for anyone
        willing to stand there, which turns a mechanic into a farm.
        """
        added = []
        for m in monsters:
            if m is None:
                continue
            m.is_summoned = True
            m.summoned_by = getattr(summoner, "name", None)
            # An add inherits its summoner's row so melee still has to come
            # through the front line to reach a back-row caster's help.
            if not getattr(m, "row", None):
                m.row = getattr(summoner, "row", None) or "front"
            self.enemies.append(m)
            self.combatants.append(m)
            m._tempo = getattr(self, "enemy_tempo", 1.0)
            self.turn_meter.add_combatant(m, head_start=head_start)
            added.append(m)
        return added

    def is_ally(self, combatant):
        return combatant in self.allies or combatant in self.pets

    def gain_threat(self, ally, enemy, amount):
        """Add `amount` threat from `ally` on `enemy`'s table. Negative
        amounts are allowed (e.g. a future threat-reduction effect) but
        floor at 0 - real WoW threat never goes negative, it just stops
        being subtracted once it hits the floor.
        """
        if enemy is None or ally is None or amount == 0:
            return
        table = self.threat_tables.setdefault(enemy, {})
        table[ally] = max(0, table.get(ally, 0) + amount)

    def get_threat(self, enemy, ally):
        """Current threat `ally` has on `enemy`'s table (0 if never generated any)."""
        return self.threat_tables.get(enemy, {}).get(ally, 0)

    #: what a non-tank pet's threat is multiplied by (see _apply_threat)
    PET_THREAT = 0.5
    #: the most extra turns enemy tempo can give, and the odds below which it gives none (allies per enemy)
    TEMPO_MAX = 3.0
    TEMPO_FREE_RATIO = 2.0

    def _aoe_victims(self, ability):
        """Who a monster's area attack lands on. A PHYSICAL one (Whirlwind, Cleave, Tail Sweep, a stomp) is a melee
        swing and reaches the front row only (Kyle, 26 Nov 2026, after a Whirlwind hit his whole party for about a
        thousand each: front row only). A spell (Thundercrack, a breath, a nova) still reaches everyone. With nobody
        left standing in front, the swing falls on the back row, as a single-target melee hit already does."""
        living = self.living_allies()
        ability._aoe_label = "everyone"
        if getattr(ability, "school", "physical") != "physical":
            return living
        from entities.party import FRONT_ROW
        front = [a for a in living if getattr(a, "row", FRONT_ROW) == FRONT_ROW]
        if front and len(front) < len(living):
            ability._aoe_label = "the front row"     # what the log says it hit
        return front or living

    def _enemy_tempo(self):
        """How much faster the enemy side acts, from how badly it's outnumbered at the start (pets count)."""
        allies = len([a for a in self.allies + self.pets if a.is_alive()])
        enemies = max(1, len([e for e in self.enemies if e.is_alive()]))
        return max(1.0, min(self.TEMPO_MAX, allies / (self.TEMPO_FREE_RATIO * enemies)))

    # ---- AGGRO (Kyle, 27 Nov 2026: tanks weren't holding anything) -------------------------------------------------
    # Measured on 30 level-20 fights, a Protection warrior and a rogue in front, three mobs: the tank took 57% of the
    # hits and the rogue 43%, and tripling the tank's threat changed neither number. 70% of every enemy's target
    # picks came from a mob nobody had hit yet, with an empty table, so they fell back to a coin flip between the
    # front row. Aggro on pull fills those tables; sticky aggro keeps a mob on its target unless somebody really
    # out-threats it.
    #: threat each front-row ally starts with on every enemy, per enemy level (x3 for a tank posture)
    PULL_THREAT_PER_LEVEL = 10
    #: threat Defend makes in a tank posture on every enemy, per enemy level (already x3 from the posture)
    DEFEND_THREAT_PER_LEVEL = 15
    #: how much threat it takes to pull a mob off its target: 110% from the front row, 130% from the back (Classic)
    STICKY_FRONT, STICKY_BACK = 1.10, 1.30
    #: Kyle: "moderately effective unless dps outgear tank or go wild". The odds a swing strays off the current
    #: target to anyone it can reach, so a tank is reliable but never a wall the DPS can ignore. 0.20 measured: a
    #: tank in stance takes about 90% of the hits beside a rogue in the front row (a threat-weighted stray, tried
    #: first at 0.12, left the tank at 96-100%, since the tank's own threat decided most strays too).
    STRAY_CHANCE = 0.20

    def _posture_mult(self, ally):
        """x3 for a tank posture (tank_stance, form, Defensive Stance or Earthen Guardian), else 1."""
        from combat.tank_stance import in_tank_posture
        return 3.0 if in_tank_posture(ally) else 1.0

    def _seed_pull_threat(self):
        """Aggro on pull: every enemy starts with the front row on its table, a tank posture on top."""
        from entities.party import FRONT_ROW
        front = [a for a in self.allies if a.is_alive() and getattr(a, "row", FRONT_ROW) == FRONT_ROW]
        for enemy in self.enemies:
            if not enemy.is_alive():
                continue
            base = self.PULL_THREAT_PER_LEVEL * max(1, getattr(enemy, "level", 1) or 1)
            for ally in front:
                self.gain_threat(ally, enemy, base * self._posture_mult(ally))

    def aggro_target(self, enemy):
        """Who this enemy is on right now, for the UI: its sticky target, else the top of its table. Rolls nothing."""
        cur = self._aggro.get(enemy)
        if cur is not None and cur.is_alive():
            return cur
        return self.highest_threat_target(enemy)

    #: how close to pulling counts as a warning on a party card (share of the threat that would pull)
    NEAR_PULL = 0.80

    def aggro_summary(self, ally):
        """(enemies on this ally, enemies alive, close to pulling one off somebody else) for a party card."""
        from combat import rows as _rows
        living = self.living_enemies()
        holding, near = 0, False
        for enemy in living:
            cur = self.aggro_target(enemy)
            if cur is ally:
                holding += 1
                continue
            if cur is None:
                continue
            table = self.threat_tables.get(enemy) or {}
            mine = table.get(ally, 0.0)
            bar = table.get(cur, 0.0) * (self.STICKY_FRONT if _rows.row_of(ally) == _rows.FRONT_ROW else self.STICKY_BACK)
            if mine > 0 and bar > 0 and mine >= bar * self.NEAR_PULL:
                near = True
        return holding, len(living), near

    # THREAT AS A PERCENTAGE (Kyle, 13 Dec 2026: "Can we turn aggro into %? So we can see? Like how does wow do
    # it?"): WoW's number. 100% is the point the enemy turns to you: your threat over its current target's, with the
    # 110% (front row) or 130% (back row) it takes to pull it off. Whoever it's on is at 100%.
    def threat_pct(self, enemy, ally):
        """This ally's threat on this enemy as a share of what would pull it, or None if it isn't on anyone yet."""
        from combat import rows as _rows
        holder = self.aggro_target(enemy)
        if holder is None:
            return None
        if holder is ally:
            return 100
        table = self.threat_tables.get(enemy) or {}
        mine = float(table.get(ally, 0.0))
        bar = float(table.get(holder, 0.0)) * (self.STICKY_FRONT if _rows.row_of(ally) == _rows.FRONT_ROW
                                               else self.STICKY_BACK)
        if bar <= 0:
            return 100 if mine > 0 else 0
        return int(min(999, mine / bar * 100))

    def threat_list(self, enemy):
        """[(ally, percent, holds it)] for every living ally and pet on this enemy, highest first."""
        holder = self.aggro_target(enemy)
        rows = []
        for a in [x for x in list(self.allies) + list(self.pets) if x.is_alive()]:
            pct = self.threat_pct(enemy, a)
            if pct is None:
                pct = 0
            rows.append((a, pct, a is holder))
        rows.sort(key=lambda r: (not r[2], -r[1]))
        return rows

    def highest_threat_pct(self, ally):
        """The highest threat % this ally has on any living enemy it isn't holding (0 if none)."""
        best = 0
        for enemy in self.living_enemies():
            if self.aggro_target(enemy) is ally:
                continue
            pct = self.threat_pct(enemy, ally)
            if pct:
                best = max(best, pct)
        return best

    def highest_threat_target(self, enemy):
        """Living ally with the most threat on `enemy`'s table, or None if
        that enemy has no threat table yet (nobody's generated any threat
        against it) or everyone on its table has since died - callers
        should fall back to the existing random/front-row pick in that
        case, exactly as if no threat system were present.
        """
        table = self.threat_tables.get(enemy)
        if not table:
            return None
        living_entries = [(a, t) for a, t in table.items() if a.is_alive()]
        if not living_entries:
            return None
        return max(living_entries, key=lambda pair: pair[1])[0]

    def default_target_for(self, actor, commit=True):
        """
        Sensible auto-target: enemies attack allies, allies attack enemies.

        Enemies prefer whoever holds highest threat on them, if any threat
        has been generated against them at all (see highest_threat_target) -
        this is what makes tank-style threat generation (Earthen Guardian,
        Defensive Stance, etc) actually redirect attacks rather than being a
        number nobody reads. Falls back to the original front-row-preferred
        random pick when there's no threat data for this enemy yet, so
        every fight that never touches threat behaves exactly as before.
        """
        if self.is_ally(actor):
            living = self.living_enemies()
            return living[0] if living else None

        from entities.party import FRONT_ROW
        living = self.living_allies()
        if not living:
            return None

        return self.threat_weighted_target(actor, living, commit=commit)

    #: How much of a share the lowest-threat ally still gets, relative to the highest. Threat
    #: should DECIDE who gets hit, not DICTATE it - see threat_weighted_target.
    #:
    #: 0.10 measured, not guessed: in a five-ally party it leaves the threat leader taking about
    #: three quarters of the swings and the other four about 7% each. 0.18 was tried first and
    #: gave the leader only 59%, which is too little for a tank holding five times the player's
    #: threat to feel like they are holding anything.
    THREAT_FLOOR = 0.10

    def threat_weighted_target(self, enemy, living, commit=True):
        """Who this enemy swings at: usually whoever holds the most threat, not always.

        Kyle, 2026-10-31: "All 4 enemies just hit the exact same player and kill him. Then next
        time it's their turn, they do the same shit."

        He was describing strict argmax threat. The player does the damage, so the player tops
        every enemy's table, so every enemy in a four-mob pull swings at the player, every round,
        until the player is dead - and no amount of threat a companion generates changes a thing
        until it passes the player's, at which point the whole pack switches at once. Both states
        are the same bug: the target was a certainty rather than a tendency.

        A threat-WEIGHTED pick keeps the system meaning what it says - a tank who holds aggro
        takes most of the hits, and taunting still works - while letting a four-mob pull spread
        across the party the way it looks like it should. THREAT_FLOOR is what stops anyone
        being mathematically unhittable at zero threat, which is its own kind of fake.
        """
        from entities.party import FRONT_ROW
        from combat import rows as rowrules

        # ROWS GATE REACH BEFORE THREAT DECIDES. Kyle, 6 Nov: "melee mobs
        # will be stuck hitting front line, tank can still taunt ranged, but
        # they can go and attack back row if theyre not taunted." A melee
        # enemy simply cannot see the party's back line while anyone stands
        # in front, however much threat the back line has generated - which
        # is what finally makes a front row mean something. Ranged and caster
        # enemies are unrestricted, so a tank needs a ranged tool to peel
        # them. A taunt overrides rows entirely and is applied upstream, by
        # handing this method a single candidate.
        reachable = rowrules.reachable(enemy, self._enemy_attack_profile(enemy), living)
        living = reachable or living

        table = self.threat_tables.get(enemy) or {}
        entries = [(a, max(0.0, float(table.get(a, 0.0)))) for a in living]
        top = max((t for _, t in entries), default=0.0)
        if top <= 0:
            # Nobody has generated threat on this enemy yet - the original front-row-preferred
            # random pick, unchanged.
            front = [a for a in living if getattr(a, "row", FRONT_ROW) == FRONT_ROW]
            return random.choice(front or living)
        # STICKY AGGRO (Kyle, 27 Nov 2026): the mob stays on its current target until somebody passes that target's
        # threat by 110% from the front row or 130% from the back, Classic's rule. Its first target is the top of the
        # table. A taunt's huge threat spike passes the bar, so a taunt still pulls it straight over.
        from combat import rows as _rows
        threat = dict(entries)
        current = self._aggro.get(enemy)
        if current not in threat:
            current = max(entries, key=lambda e: e[1])[0]
        else:
            bar = threat[current]
            passing = [(a, t) for a, t in entries if a is not current
                       and t > bar * (self.STICKY_FRONT if _rows.row_of(a) == _rows.FRONT_ROW else self.STICKY_BACK)]
            if passing:
                current = max(passing, key=lambda e: e[1])[0]
        pick = current
        if commit:
            self._aggro[enemy] = current
            # A stray swing, at anyone this mob can reach. THREAT_FLOOR is no longer what keeps a low-threat ally
            # hittable; this is.
            if len(entries) > 1 and random.random() < self.STRAY_CHANCE:
                # A STRAY NEVER LANDS ON A PET (Kyle, 21 Dec 2026: "enemies were still sometimes hitting pets or
                # summons before tank"). It used to be a flat pick among everyone in reach, and since a melee mob
                # can't reach the back row, the pets and summons standing in front caught nearly every stray. A
                # stray now picks evenly among the party members it can reach, the tank included, as it always did
                # for people. A pet or summon is still hit when it really takes aggro past the 110% bar, or by
                # anything that hits a whole row.
                people = [a for a, _t in entries if not getattr(a, "is_pet", False)]
                if len(people) > 1:
                    pick = random.choice(people)
        return pick

    def _enemy_attack_profile(self, enemy):
        """A stand-in ability describing how far this enemy can reach.

        A monster's auto-attack is not an Ability object, so there is
        nothing for combat/rows.reach_of to read. Its reach comes from where
        it stands: a back-row creature is a caster or a marksman and reaches
        either row; a front-row creature swings and does not. That holds for
        every one of the 18 templates and needs no per-creature authoring.
        """
        from combat import rows as rowrules

        class _Profile:
            reach = (rowrules.RANGED
                     if rowrules.row_of(enemy) == rowrules.BACK_ROW
                     else rowrules.MELEE)
            effect_type = None

        return _Profile

    def _owned_pets(self):
        """Every pet currently fielded by an ally, in owner order."""
        return [pet for m in self.allies
                for pet in (getattr(m, "all_pets", None)
                            or ([m.active_pet] if getattr(m, "active_pet", None) else []))]

    def sync_pets(self):
        """Bring pets summoned AFTER combat started into the fight.

        THE BUG THIS FIXES: self.pets and self.combatants were built once in
        __init__ and never updated, so a pet summoned mid-combat was inert for
        the rest of the fight. The cast succeeded, the owner gained the pet,
        and the engine never learned about it - it was absent from combatants,
        absent from the turn meter, and execute_pet_action's
        `if pet not in self.pets` guard rejected it outright. The turret just
        stood there.

        That is most of a class for Tinker, which has five summon_pet
        abilities (Sentry Turret at 1, Clockwork Assistant at 8, ZIGGI-6K at
        10, Mechano-Bear at 14, Rusthound at 30) and is built around fielding
        a board. It also silently broke every re-summon after a pet died
        mid-fight, for Hunter, Warlock, Necromancer, Witch Hunter and Felsworn
        alike - pets only ever worked if they were already out when combat
        began.

        Done here, engine-side, rather than in the summon_pet branch of
        Ability._apply_effect, so that ANY route that produces a pet is
        covered - a cast, a proc, a talent - without each one having to
        remember to announce itself.

        turn_meter.combatants is the same list object as self.combatants
        (TurnMeter stores the reference it is handed), so appending once
        registers the pet with both. A new pet starts on an empty meter and
        gets its turn speed computed the same way everyone else's is.

        Turn ORDER is meter-based, not list-based, so appending rather than
        inserting after the owner does not change when the pet acts - only
        where it shows up in a turn-order preview.
        """
        current = self._owned_pets()

        # A REPLACED PET LEAVES. Summoning a Voidwalker over an Imp swaps the owner's
        # active_pet, and this used to only ever ADD - so the dismissed Imp stayed in the
        # fight, still taking turns, with no owner. (And see update(): the swap was not even
        # noticed, because one pet for one pet does not change the count.) Kyle, 10 Nov: "if i
        # summon 1 demon - i CANT USE SUMMON TO REPLACE IT WITH ANOTHER."
        gone = [p for p in self.pets if not any(p is c for c in current)]
        for pet in gone:
            self.pets.remove(pet)
            if pet in self.combatants:
                self.combatants.remove(pet)
            if self.current_actor is pet:
                self.current_actor = None

        for pet in current:
            if pet in self.pets:
                continue
            self.pets.append(pet)
            self.combatants.append(pet)
            pet.turn_meter = 0.0
            self.turn_meter._refresh_turn_speed(pet)

    def update(self, dt):
        """Update combat state."""
        if not self.is_active:
            return

        # Cheap length check first - this runs every tick, and building the
        # pet list on each one would be wasteful for the overwhelming
        # majority of fights where nothing is summoned.
        # WHO, not how many: replacing one demon with another leaves the count at one, and a
        # count comparison never saw the swap.
        owned = self._owned_pets()
        if {id(p) for p in owned} != {id(p) for p in self.pets}:
            self.sync_pets()

        # Only look for a new actor if nobody is currently mid-turn. Without
        # this gate, current_actor stays stale after an action resolves and
        # resets its own meter to 0 - the very next frame would see
        # current_actor still equal to the actor who just went, and the
        # screen's "if current_actor is an enemy: act" check would fire
        # again, causing combatants to act multiple times per actual turn.
        if self.current_actor is None:
            actor = self.turn_meter.update(dt)
            if actor and actor.is_alive():
                self.current_actor = actor
                self.combat_phase = "action"

                # A STUNNED COMBATANT SPENDS THE TURN BEING STUNNED. This is
                # the only place a stun is paid for, and it has to be a real
                # turn: _end_turn is what ticks their status effects, which
                # is what counts the stun's duration down. See the deadlock
                # note in TurnMeter.update.
                #
                # It runs for the player and the monsters alike, so a stun
                # cannot behave differently depending on which side ate it.
                #
                # SAY SO IN THE LOG. The live report was "it kept forcing
                # turn skip on his druid" with nothing explaining why - the
                # stun was visible only as an icon in the stat panel, and a
                # turn that silently disappears reads as a broken game
                # rather than as a mechanic working.
                if self.is_ally(actor):
                    self.announce_intents()
                    # THE TIDE at the start of a Tideweaver's turn: holding the crest, currents rising it
                    try:
                        from combat import tide as _tide
                        if _tide.is_tideweaver(actor):
                            if getattr(actor, "is_stunned", False):
                                _tide.on_forced_skip(self, actor)
                            else:
                                _tide.on_turn_start(self, actor)
                        from combat import force as _force
                        if _force.is_legionnaire(actor):
                            (_force.on_forced_skip if getattr(actor, "is_stunned", False) else _force.on_turn_start)(self, actor)
                    except Exception as _e:                        # noqa: BLE001
                        self.combat_log.append(f"(tide error: {type(_e).__name__}: {_e})")
                if getattr(actor, "is_stunned", False):
                    from combat.encounters.base import is_removed
                    if getattr(actor, "_trial_guest", False):
                        pass                              # he's asleep (combat/encounters/trials.py), and he's asleep every turn
                    elif is_removed(actor):
                        self.combat_log.append(f"{actor.name} is out of the fight and can't act.")
                    else:
                        self.combat_log.append(
                            f"{actor.name} is stunned and loses the turn!")
                    actor.turn_meter = 0.0
                    self._end_turn(actor)
                    # Leave combat_phase alone: clearing current_actor is
                    # what hands the turn on, and the next update picks the
                    # following actor normally.
                    self.current_actor = None

        # A combatant who died to a DoT between turns must not keep the turn.
        if self.current_actor is not None and not self.current_actor.is_alive():
            self.current_actor = None

        # Check win/loss
        self._check_combat_end()

    def execute_ability(self, actor, ability_id, target):
        """Every ally ability goes through here: refuses a target an encounter has taken out of the fight, runs the
        cast, then tells the encounter scripts what was done (combat/encounters)."""
        from combat.encounters.base import is_removed
        if target is not None and not isinstance(target, (list, tuple)) and self.is_ally(target) \
                and is_removed(target) and target is not actor:
            return False, f"{target.name} is out of reach."
        if target is not None and not isinstance(target, (list, tuple)) and self.is_ally(actor) \
                and not self.is_ally(target) \
                and getattr(target, "_enc_place", None) != getattr(actor, "_enc_place", None):
            return False, f"{actor.name} can't get at {target.name} from here."
        if isinstance(target, (list, tuple)):
            target = [t for t in target if not (self.is_ally(t) and is_removed(t))] or target
        # CURSE OF THE BROKEN OATH (the Unmapped): recruits can't use their own personal abilities
        if getattr(actor, "_oath_broken", False) and str(ability_id).startswith("personal_"):
            return False, "Curse of the Broken Oath: personal abilities can't be used on this run."
        # PHASING (the Unmapped): a phased enemy can't be picked for a single-target attack; area attacks still land
        if target is not None and not isinstance(target, (list, tuple)) and not self.is_ally(target) \
                and any(getattr(e, "effect_id", None) == "um_phased" for e in getattr(target, "active_effects", []) or []):
            _book = getattr(actor, "ability_book", None)
            _ab = _book.get_ability(ability_id) if _book is not None else None
            if _ab is not None and getattr(_ab, "target_type", None) != "enemy_aoe":
                return False, f"{target.name} is phased out. Single-target attacks can't hit it until its next turn."
        from combat import tide as _tide
        from combat import force as _force
        _tide_before = _tide.snapshot_enemies(self) if _tide.is_tideweaver(actor) or _force.is_legionnaire(actor) else None
        self._eye = actor if self.__dict__.get("_places") else None
        try:
            result = self._execute_ability_core(actor, ability_id, target)
        finally:
            self._eye = None
        if result and result[0] and _tide.is_tideweaver(actor):
            try:
                book = getattr(actor, "ability_book", None)
                _tide.after_cast(self, actor, book.get_ability(ability_id) if book is not None else None, target,
                                 _tide_before)
            except Exception as _e:                                # noqa: BLE001
                self.combat_log.append(f"(tide error: {type(_e).__name__}: {_e})")
        if result and result[0] and _force.is_legionnaire(actor):
            try:
                book = getattr(actor, "ability_book", None)
                _force.after_cast(self, actor, book.get_ability(ability_id) if book is not None else None, target, _tide_before)
            except Exception as _e:                                # noqa: BLE001
                self.combat_log.append(f"(force error: {type(_e).__name__}: {_e})")
        if self.is_ally(actor):
            try:
                from combat import encounters as _enc
                book = getattr(actor, "ability_book", None)
                ab = book.get_ability(ability_id) if book is not None and hasattr(book, "get_ability") else None
                _enc.on_ability(self, actor, ab, target, bool(result and result[0]))
            except Exception as _e:                                # noqa: BLE001
                self.combat_log.append(f"(encounter script error: {type(_e).__name__}: {_e})")
        return result

    def _execute_ability_core(self, actor, ability_id, target):
        """Execute a PLAYER ability (Character only - uses ability_book)."""
        ability = actor.ability_book.get_ability(ability_id)
        if not ability:
            return False, "Ability not found"

        # Form-gated abilities (Mangle etc - see Ability.requires_form)
        # are hard-blocked here, not just visually flagged on the hotbar -
        # the button coloring in combat_screen.py is a courtesy, this is
        # the actual enforcement every cast path (hotbar, cast panel, any
        # future caller) funnels through.
        if hasattr(ability, "is_form_ready") and not ability.is_form_ready(actor):
            return False, f"{ability.name} requires a different form."

        # Ranged-weapon-gated abilities (universal Shoot/Wand - see
        # Ability.requires_ranged_weapon) get the same hard block. Before
        # this check existed, is_ranged_weapon_ready only affected the
        # hotbar button's grey-out color in combat_screen.py - nothing
        # actually stopped the ability from firing, so a Paladin with no
        # Ranged-slot item equipped could still use both Shoot AND Wand
        # (Kyle: "my paladin without a wand or a gun actually just used
        # both"). This is the real enforcement point every cast path
        # funnels through, same as the form check above it.
        if hasattr(ability, "is_ranged_weapon_ready") and not ability.is_ranged_weapon_ready(actor):
            return False, f"{ability.name} requires the right weapon equipped."

        # Wrong kind of creature for this crowd control. Ability.use refuses it too; asked here
        # as well so the refusal comes before a shapeshifter is dropped out of form to cast it.
        if target is not None and not isinstance(target, (list, tuple)) and target is not actor:
            from world.creature_types import blocked_reason
            if (getattr(ability, "max_targets", None) or 1) <= 1:
                reason = blocked_reason(ability.ability_id, ability.name, target)
                if reason:
                    return False, reason

        # CASTING BREAKS A NON-MANA FORM. Kyle, 3 Nov 2026: "in classic wow,
        # when a druid goes to cast it pulls them out of bear form (so we can
        # have it that if someone casts in bear form they will cast, but will
        # need to shift back into bear form and be at 0 rage when they're
        # back)."
        #
        # Only real spells break the form - the gate is "costs mana" and NOT
        # "is a mana ability", because every class's basic attack is itself
        # typed mana with a cost of 0 (druid_attack, warrior_attack, ...).
        # Gating on the type alone would have made swinging a paw in Bear Form
        # drop you out of it, which is both wrong and a different way to lose
        # a turn.
        #
        # Shapeshift abilities are exempt or shifting between forms would
        # revert you first and land you in Humanoid instead of Cat.
        if getattr(actor, "current_form", None) and hasattr(actor, "revert_form"):
            from combat.abilities import ResourceType
            from combat.forms import resource_for_form
            form_resource = resource_for_form(actor.current_form)
            cost = ability.talented_cost(actor) if hasattr(ability, "talented_cost") else 0
            if (form_resource is not None
                    and form_resource != ResourceType.MANA
                    and getattr(ability, "resource_type", None) == ResourceType.MANA
                    and cost > 0
                    and getattr(ability, "effect_type", None) != "shapeshift"):
                reverted, revert_msg = actor.revert_form()
                if reverted:
                    self.combat_log.append(revert_msg)
            # a Bloodmage's Shadow spell (requires_form ["mortal"]) drops the worgen first, the same rule
            elif "mortal" in (getattr(ability, "requires_form", None) or []) \
                    and getattr(ability, "effect_type", None) != "shapeshift":
                reverted, revert_msg = actor.revert_form()
                if reverted:
                    self.combat_log.append(revert_msg)

        # enemy_aoe abilities (Arcane Explosion, Chain Lightning,
        # Consecration, Multi-Shot, ...) hit every living enemy regardless
        # of which single target the player had selected - the selection
        # still matters for aiming single-target abilities, but an AoE
        # ability shouldn't be limited to whichever one enemy happened to
        # be highlighted.
        # TANK CLEAVE TALENTS (Kyle, 2 Dec 2026: "lets give shaman a talent that lets earth shock hit 3 targets when
        # they have earthen guardian up"). A talent effect "ability_<id>_tank_targets": N makes that single-target
        # ability an N-target hit in the clicked row while the caster is in a tank posture. Put back after the cast.
        _cleave_restore = None
        if getattr(ability, "target_type", None) in (None, "enemy") and hasattr(actor, "get_talent_effect") \
                and target is not None and not isinstance(target, (list, tuple)) and not self.is_ally(target):
            _n = int(actor.get_talent_effect(f"ability_{ability.ability_id}_tank_targets", 0) or 0)
            if _n > 1:
                from combat.tank_stance import in_tank_posture
                if in_tank_posture(actor):
                    _cleave_restore = (ability.target_type, ability.max_targets)
                    ability.target_type, ability.max_targets = "enemy_aoe", _n
        # "ability_<id>_extra_targets": N (T1 sets, Protection Paladin: "Avenger's Shield ... hits one more target"):
        # an area ability reaches N more enemies this cast. Put back after the cast, like the cleave above.
        if getattr(ability, "target_type", None) == "enemy_aoe" and _cleave_restore is None \
                and hasattr(actor, "get_talent_effect") and getattr(ability, "max_targets", None):
            _x = int(actor.get_talent_effect(f"ability_{ability.ability_id}_extra_targets", 0) or 0)
            if _x > 0:
                _cleave_restore = (ability.target_type, ability.max_targets)
                ability.max_targets = ability.max_targets + _x
        if getattr(ability, "target_type", None) == "enemy_aoe":
            # AN AOE HITS ONE ROW, AND THE PLAYER PICKS IT. Kyle's spec,
            # 6 Nov: "a warrior cleave only hits the front row when other
            # front liners are up, but a mage can pick an aoe on front or
            # back row. Then when front row is destroyed then the melee can
            # cleave the back row."
            #
            # combat/rows.targetable_rows has existed since the row system
            # landed and nothing ever called it, so every AoE in the game
            # hit the entire enemy side and rows did not apply to area
            # damage at all - which is most of what makes a back line mean
            # anything.
            #
            # The row is taken from whoever the player clicked rather than
            # from a new widget: a click already picks a combatant, and the
            # combatant it picks is standing in exactly one row. If the call
            # site passed a list (an AoE with no aimed target, or a monster
            # casting one), fall back to every living enemy, which is the
            # old behaviour.
            from combat import rows as rowrules
            living = self.living_enemies()
            aimed = target if not isinstance(target, (list, tuple)) else None
            if aimed is not None and aimed in living:
                row = rowrules.row_of(aimed)
                allowed = rowrules.targetable_rows(actor, ability, living)
                if row not in allowed and allowed:
                    row = allowed[0]
                target = rowrules.in_row(living, row) or living
            else:
                target = living

        # all_enemies means ALL of them, whichever one was clicked. The ability side already
        # treats a LIST as "everyone living" - but a click hands this method one combatant,
        # and nothing here widened it, so in real play War Stomp, Arcane Torrent and every
        # "all enemies" kit ability landed on the single enemy under the cursor. (The rigs
        # that test them pass a list, which is why it went unseen.)
        elif getattr(ability, "target_type", None) == "all_enemies":
            target = self.living_enemies()

        # Nature's Swiftness-style effects: a buff that makes the CASTER'S
        # NEXT cast instant, rather than the triggering ability itself
        # being instant. next_cast_instant is a one-shot flag on the
        # actor (see Character.next_cast_instant), set by whatever grants
        # it and consumed here on the very next ability use - regardless
        # of what that ability is, matching how Nature's Swiftness works
        # in real WoW (it doesn't care what spell benefits, just that the
        # next one does).
        consumed_free_cast = False
        if getattr(actor, "next_cast_instant", False) and ability.effect_type != "enable_instant_cast":
            consumed_free_cast = True
            actor.next_cast_instant = False

        # Use ability. `party` is only consulted by damage_and_heal abilities
        # (Cryotherapist) to find the caster's lowest-HP ally to smart-heal -
        # every other effect_type ignores it. Passed as the actor's own
        # living allies (mirrors living_allies() usage a few lines up for
        # AoE targeting), so it naturally includes the actor's whole party
        # regardless of who's currently selected as the enemy target.
        if _cleave_restore is not None and isinstance(target, list):
            # the enemy you clicked is always one of the N
            _aimed = locals().get("aimed")
            if _aimed in target:
                target = [_aimed] + [t for t in target if t is not _aimed]
        try:
            success, message = ability.use(actor, target, party=self.living_allies(),
                                           engine=self)
        finally:
            if _cleave_restore is not None:
                ability.target_type, ability.max_targets = _cleave_restore
        
        if success:
            self.combat_log.append(message)
            self._generate_threat_from_ability(actor, ability, target)

            # death_threat_retention_pct (Venomancer's Unyielding Will:
            # "reduces threat lost on death by 5%/rank") - a real talent
            # that previously had nothing to apply to, since this engine
            # had no resurrection mechanic at all. Ability._apply_effect's
            # new "revive" branch sets a one-shot _reviving_this_cast flag
            # on the target right after bringing them back to life (it has
            # no engine reference to touch threat_tables itself); this is
            # the one place that flag is read and cleared, since
            # threat_tables genuinely lives on the engine. The TARGET's own
            # talent applies (their own resilience against losing their
            # aggro), not the reviver's - a retention of 0 (no talent
            # spent) drops the revived character's threat entries
            # entirely, matching how a real death already behaves today
            # (highest_threat_target filters a dead ally out via
            # is_alive(), so their old threat was already functionally
            # zero the instant they died; this just makes that explicit in
            # the table itself rather than leaving a stale, since-dead
            # entry sitting there to be revived into).
            # wipes_threat (Kiet Somsak's "Nobody Looks Twice"): the caster stops existing as
            # far as every ordinary enemy is concerned. A boss does not forget.
            # taunts_all (Gianluca Ferri's "A Running Commentary"): every enemy is pulled onto
            # the caster, even though the ability itself is aimed at the party.
            if getattr(ability, "taunts_all", False) or (getattr(ability, "_empower_active", None) or {}).get("taunts_all"):
                for enemy in self.living_enemies():
                    top = max(self.threat_tables.get(enemy, {}).values(), default=0)
                    self.gain_threat(actor, enemy, max(500, getattr(enemy, "level", 1) * 500) + top)

            # A TAUNT TAKES THE TOP OF THE TABLE (29 Nov 2026), as Classic's does: the taunter's threat goes to 110% of
            # whoever leads, and the enemy turns. It only added a flat spike (500 a level), which a long boss fight's
            # damage dealers outgrow, so a tank taunting back a boss a Rogue had pulled got nothing
            # (tools/sim_endgame.py, tools/add_tank_taunts.py).
            if (getattr(ability, "stat_mods", None) or {}).get("taunt"):
                if isinstance(target, (list, tuple)):
                    taunted = [t for t in target if not self.is_ally(t)]
                elif target is not None and not self.is_ally(target):
                    taunted = [target]
                else:
                    taunted = []
                if getattr(ability, "target_type", "") in ("enemy_aoe", "all_enemies"):
                    taunted = self.living_enemies()
                for enemy in taunted:
                    if not enemy.is_alive():
                        continue
                    table = self.threat_tables.setdefault(enemy, {})
                    top = max((v for a, v in table.items() if a is not actor), default=0)
                    table[actor] = max(table.get(actor, 0), top * self.STICKY_FRONT + 1)
                    self._aggro[enemy] = actor

            # sheds_threat_pct (Rafa's "Read the Room"): on each enemy, the ally with the most threat who isn't tanking
            # loses that share of it, so the damage dealer about to pull gets a breath. A tank keeps every point: anyone set
            # to tank on the Party screen, or in a tank stance (combat/party_role.is_tanking).
            shed = getattr(ability, "sheds_threat_pct", 0) or 0
            if shed > 0:
                from combat.party_role import is_tanking
                for enemy, table in self.threat_tables.items():
                    pool = [a for a in table if not is_tanking(a) and getattr(a, "is_alive", lambda: True)()]
                    if pool:
                        top = max(pool, key=lambda a: table[a])
                        table[top] = int(table[top] * (1 - shed / 100.0))

            if getattr(ability, "wipes_threat", False):
                for enemy, table in self.threat_tables.items():
                    if not getattr(enemy, "is_boss", False):
                        table.pop(actor, None)

            if getattr(target, "_reviving_this_cast", False):
                target._reviving_this_cast = False
                retention = target.get_talent_effect("death_threat_retention_pct", 0.0) if hasattr(target, "get_talent_effect") else 0.0
                for table in self.threat_tables.values():
                    if target not in table:
                        continue
                    if retention > 0:
                        table[target] = max(0, int(table[target] * retention))
                    else:
                        table.pop(target, None)

            # Rage generation on basic attack: Warriors, and any Rage-form shapeshifter
            # (Druid Bear / Dire Bear, Venomancer Beetle) swinging their basic attack
            if (ability_id.endswith("_attack") and hasattr(actor, "generates_rage_from_combat")
                    and actor.generates_rage_from_combat()):
                actor.current_rage = min(100, actor.current_rage + 10)
                self.combat_log.append(f"{actor.name} gains 10 Rage!")

            if consumed_free_cast:
                self.combat_log.append(f"{ability.name} was instant!")

            # Turn-based translation of WoW's "instant cast": an ability
            # marked is_instant (Swiftmend, by its own nature) or one that
            # just consumed a pending next_cast_instant buff (Nature's
            # Swiftness -> anything) does NOT end the actor's turn -
            # current_actor stays set and combat_phase stays "action", so
            # the very next update() tick re-prompts the SAME actor for
            # another action instead of handing the turn meter to whoever
            # is next. Cooldowns/resource-restore/status-ticks for this
            # actor are deliberately skipped here too (see _end_turn) -
            # those only make sense once per real turn, not once per
            # instant cast within it.
            # A talent can shorten a cooldown, so check the cooldown this caster actually has: a
            # free action that comes back every turn is an attack you can chain (see
            # abilities.is_free_action, and Kyle's 15 Nov "only buffs like icy veins").
            free = ability.is_instant
            if free and hasattr(ability, "talented_cooldown"):
                try:
                    free = (ability.talented_cooldown(actor) or 0) >= 2
                except Exception:
                    free = (ability.cooldown or 0) >= 2
            if not (free or consumed_free_cast):
                # the spell's cast speed decides when this caster's next turn comes (abilities.CAST_SPEEDS)
                from combat.abilities import MEDIUM_SPEED
                actor._cast_speed = getattr(ability, "cast_speed", MEDIUM_SPEED) or MEDIUM_SPEED
                if hasattr(ability, "is_basic_attack") and ability.is_basic_attack(actor):
                    # WEAPON SPEED: the white swing comes back as fast as its weapon (combat/weapon_damage.py)
                    from combat import weapon_damage as _WDS
                    actor._cast_speed = _WDS.swing_cost(actor, _WDS.mode_for(ability, actor) == "ranged")
                else:
                    # a weapon special's bar cost moves with its weapon's speed, on the weapon's share of the strike
                    from combat import weapon_damage as _WDS
                    actor._cast_speed *= _WDS.special_cost_factor(ability, actor)
                self._end_turn(actor)
        
        return success, message

    def credit_tick_threat(self, actor, target, amount, is_damage):
        """A DoT or HoT tick makes threat like the cast that laid it (Kyle, 21 Dec 2026: "Dots should create
        threat! Dots and hots still deal damage or heal"). A damage tick threatens the enemy it hurt; a healing tick
        threatens every enemy in the fight at the heal rate. It goes through the same multipliers as a cast: the
        tank posture, threat talents, the healer's heal-threat talents and the half rate for pets."""
        if actor is None or amount <= 0 or not getattr(actor, "is_alive", lambda: False)():
            return
        if is_damage and (target is None or self.is_ally(target) or not target.is_alive()):
            return
        if not is_damage and self.is_ally(actor) is False:
            return
        from types import SimpleNamespace
        tick = SimpleNamespace(_last_threat_events=[(target, amount, bool(is_damage))], threat_mult=1.0,
                               bonus_threat=0)
        self._generate_threat_from_ability(actor, tick, target)

    def _generate_threat_from_ability(self, actor, ability, target=None):
        """Convert the damage/healing an ability's cast actually dealt
        (Ability._last_threat_events, populated by _apply_effect) into real
        threat table entries.

        Threat model (documented rather than hidden in a magic constant):
          - Damage generates threat 1:1 with the amount dealt, credited to
            the specific enemy that was hit (multiple enemies from an AoE
            each get their own entry, off their own damage taken).
          - Healing generates threat at HEAL_THREAT_RATIO (0.5x the amount
            healed - real WoW's actual ratio, roughly), split against
            EVERY living enemy in the fight rather than one specific
            target, since a heal has no single enemy to attribute it to
            and real threat-from-healing works the same way (it threatens
            whoever's currently fighting you, not a chosen target).
          - Earthen Guardian's "+200% threat generated" (Shaman Tank) is
            read here as a flat 3x multiplier on the actor's own outgoing
            threat from this cast (200% MORE = 3x total), via the
            "threat_multiplier" talent-effect key - see
            Character.get_talent_effect. Anyone without that talent gets
            the multiplier's default of 1.0, so this is a no-op for every
            class that isn't tank-specced.

        No-ops entirely if this combat has no living enemies or the
        ability generated no threat events (e.g. a self-buff) - existing
        fights that never touch threat stay exactly as fast as before.
        """
        events = list(getattr(ability, "_last_threat_events", None) or [])
        # A TANK'S HIGH-THREAT STRIKE (Kyle, 2 Dec 2026: "tanks should have higher threat abilities like sunder armor,
        # or earth shock etc. Each class in wow gets a high threat tank ability"). An ability may carry threat_mult
        # (its damage counts that many times over, Earth Shock's 2x) and bonus_threat (flat threat per enemy level
        # on the enemy it was aimed at, Sunder Armor's, which lands even when the strike does little damage). Both go
        # through every multiplier below, the tank posture's x3 included.
        ab_mult = float(getattr(ability, "threat_mult", 1.0) or 1.0)
        bonus = float(getattr(ability, "bonus_threat", 0) or 0)
        if ab_mult != 1.0 or bonus:
            # only while tanking: Earth Shock and Judgement are every shaman's and paladin's, and an Elemental or a
            # Retribution caster mustn't pull with them
            from combat.tank_stance import in_tank_posture
            if not in_tank_posture(actor):
                ab_mult, bonus = 1.0, 0.0
        if bonus > 0:
            aim = target if (target is not None and not isinstance(target, (list, tuple))
                             and not self.is_ally(target)) else next((e for e, _a, dmg in events if dmg), None)
            if aim is not None and aim.is_alive():
                events.append((aim, bonus * max(1, getattr(aim, "level", 1)), True))
        if ab_mult != 1.0:
            events = [(e, a * ab_mult if dmg else a, dmg) for e, a, dmg in events]
        if not events:
            return

        HEAL_THREAT_RATIO = 0.5
        threat_mult = 1.0
        if hasattr(actor, "get_talent_effect"):
            threat_mult = actor.get_talent_effect("threat_multiplier", default=1.0) or 1.0
        # Temporary tank-stance BUFFS (CoA's "threat_generation_pct" stat_mod
        # - Cultist's Twilight Domain, Primalist's Heart of the Mountain,
        # Starcaller's Lunar Authority, etc) stack on top of the talent-based
        # multiplier above the same way Earthen Guardian's permanent talent
        # bonus does, just sourced from an active buff instead of a spent
        # talent point. Same +N% MORE convention (200 -> 3x, not 2x) as the
        # talent version, so both read identically in tooltips/JSON.
        if hasattr(actor, "get_status_stat_mod"):
            buff_pct = actor.get_status_stat_mod("threat_generation_pct") or 0.0
            threat_mult *= (1.0 + buff_pct / 100.0)
        # THE TANK POSTURE (combat/tank_stance.py): Defensive Stance, a tank form, or a class's tank stance, x3.
        # Read here and only here; it used to come off the form's stat_mods, which the talent branch below also
        # read as a fraction, so Eternal Curse counted twice (about 97x threat).
        from combat.tank_stance import posture_threat_pct
        _posture = posture_threat_pct(actor)
        if _posture:
            threat_mult *= (1.0 + _posture / 100.0)

        # TALENT-sourced threat, same key but a DIFFERENT NUMERIC CONVENTION,
        # which is why it needs its own branch rather than folding into the
        # buff lookup above:
        #
        #   ability buff stat_mods  percent POINTS   (Twilight Domain: 180)
        #   talent node effects     FRACTIONS        (Defiance: 0.08/rank)
        #
        # Every threat talent in the game was authored on this key as a
        # fraction - 15 nodes across 11 specs, including Warrior
        # Protection's Defiance, the canonical tank threat talent, and the
        # threat-REDUCTION talents that are supposed to keep healers and
        # hybrid DPS off the top of the table (Subtlety, Healing Grace,
        # Spirit Weapons). None of them reached this method, because the
        # only talent key read here was threat_multiplier and NOT ONE node
        # uses it: threat_multiplier is reserved for Earthen Guardian, which
        # sets it as a true multiplier (3x) in get_talent_effects rather
        # than summing like every other key. So tanks held threat purely on
        # raw damage and healers generated full threat.
        #
        # Reading it here, additively, is what the 15 authored nodes already
        # mean, and it leaves threat_multiplier's multiplicative contract
        # untouched. Floored so a stack of reduction talents can only take
        # threat to zero, never invert it into healing the enemy's table.
        if hasattr(actor, "get_talent_effect"):
            talent_pct = actor.get_talent_effect("threat_generation_pct", 0.0) or 0.0
            threat_mult *= max(0.0, 1.0 + talent_pct)

        # low_health_threat_pct (Tinker's Battle Engineer: "+10%/rank
        # threat generated while below 50% health" - same "while below X%
        # health" shape as low_health_damage_reduction_pct in
        # Character.take_damage, just for threat instead of mitigation,
        # and read here rather than there since threat generation lives
        # entirely in this method). Shares that key's threshold-pairing
        # convention (low_health_threshold_pct on the same talent node) so
        # a future talent using a different threshold doesn't collide with
        # Battle Engineer's own 50%.
        if hasattr(actor, "get_talent_effect") and hasattr(actor, "health") and actor.health > 0:
            low_threat_pct = actor.get_talent_effect("low_health_threat_pct", 0.0)
            if low_threat_pct > 0:
                threshold = actor.get_talent_effect("low_health_threshold_pct", 0.5)
                if (actor.current_health / actor.health) < threshold:
                    threat_mult *= (1.0 + low_threat_pct)

        # PETS BUILD HALF THREAT (Kyle, 26 Nov 2026: "i dont think tanks are working....pets do too much damage and
        # enemies just go at them always"). A pet's damage counted 1:1 like a player's, so a hard-hitting pet topped
        # every table and drew the pack off the tank. The tank pets (template "tank": the Voidwalker and the
        # Mechano-Bear, built to hold a hit) keep full threat; every other pet builds half.
        if getattr(actor, "is_pet", False) and not (getattr(actor, "template", None) or {}).get("tank"):
            threat_mult *= self.PET_THREAT

        for enemy, amount, is_damage in events:
            if amount <= 0:
                continue
            if is_damage:
                if enemy is not None and enemy.is_alive():
                    self.gain_threat(actor, enemy, amount * threat_mult)
            else:
                # Heals have no single target enemy - threaten everyone
                # currently in the fight, same amount each.
                heal_threat = amount * HEAL_THREAT_RATIO * threat_mult
                # a healer's own talent (Kyle, 2 Dec 2026: "each healer class should get aggro reduction talents they
                # can spec into ... 3 point talents that reduce aggro by 10/20/30% for HEALS"); heals only
                if hasattr(actor, "get_talent_effect"):
                    heal_threat *= max(0.0, 1.0 - (actor.get_talent_effect("heal_threat_reduction_pct", 0.0) or 0.0))
                for e in self.living_enemies():
                    self.gain_threat(actor, e, heal_threat)

    def execute_monster_action(self):
        """Execute the current enemy's turn (_execute_monster_action_core). A Leviathan it lands a blow on rises its
        Tide once for the whole turn, however many times it was hit (combat/tide.py, design v6)."""
        enemy = self.current_actor
        from combat import tide as _tide
        from combat import force as _force
        snap = _tide.snapshot(self.party.members if self.party else [])
        struck = _force.snapshot(self.party.members if self.party else [])
        self._eye = enemy if self.__dict__.get("_places") else None
        try:
            self._execute_monster_action_core()
        finally:
            self._eye = None
            try:
                _tide.after_enemy_action(self, enemy, snap)
            except Exception as _e:                                # noqa: BLE001
                self.combat_log.append(f"(tide error: {type(_e).__name__}: {_e})")
            if struck:
                try:
                    _force.after_enemy_action(self, enemy, struck)
                except Exception as _e:                            # noqa: BLE001
                    self.combat_log.append(f"(force error: {type(_e).__name__}: {_e})")

    def _execute_monster_action_core(self):
        """Execute the current enemy's turn using Monster's own AI/abilities."""
        enemy = self.current_actor
        if not enemy or self.is_ally(enemy) or not enemy.is_alive():
            return

        # A TRAP laid on this enemy's row goes off on the first of them to act: it takes the
        # damage and loses the turn, and the trap is spent for the rest of the row.
        sprung = enemy.spring_trap() if hasattr(enemy, "spring_trap") else None
        if sprung:
            effect, dealt = sprung
            for other in self.enemies:
                for e in list(getattr(other, "active_effects", None) or []):
                    if e.effect_id == effect.effect_id and getattr(e, "trap_damage", 0):
                        other._discard_effect(e)
            self.combat_log.append(
                f"{enemy.name} walks into {effect.name}: {dealt} {effect.trap_school} damage, and it loses the turn!")
            if not enemy.is_alive():
                self.combat_log.append(f"{enemy.name} is defeated!")
            self._end_turn(enemy)
            return

        target = self.default_target_for(enemy)
        if target is None:
            self._end_turn(enemy)
            return

        # AN ENCOUNTER SCRIPT (combat/encounters) first: a boss's signature, or a dungeon's rule
        from combat import encounters as _enc
        if _enc.monster_turn(self, enemy):
            self._end_turn(enemy)
            return
        # A BOSS'S TRICK (combat/boss_tricks.py): a wind-up, a raised crush or an affliction
        from combat.boss_tricks import monster_turn
        if monster_turn(self, enemy):
            self._end_turn(enemy)
            return

        chosen_ability = enemy.choose_action(target)
        # AoE monster abilities (Cleave, Whirlwind, Tail Sweep, breath
        # attacks, ...) hit every living ally at once - pass the full list
        # rather than just whichever single target choose_action() picked,
        # matching the player-side enemy_aoe handling in execute_ability().
        if getattr(chosen_ability, "is_aoe", False):
            success, message = chosen_ability.use(enemy, self._aoe_victims(chosen_ability), engine=self)
        else:
            success, message = chosen_ability.use(enemy, target, engine=self)

        if success:
            enemy._last_ability = chosen_ability      # what it just did (the Unmapped's Unstable Magic reads it)
            # THE DUNGEON ATLAS: a boss's ability shows in the Atlas once it has been used (Kyle, 30 Nov 2026)
            if getattr(enemy, "is_boss", False):
                try:
                    from world import atlas as _atlas
                    _atlas.on_ability(self, enemy, getattr(chosen_ability, "name", ""))
                except Exception:                                  # noqa: BLE001
                    pass
            self.combat_log.append(message)
        else:
            # Shouldn't normally happen (basic attack always available), but
            # fall back safely rather than stalling the turn meter forever.
            self.combat_log.append(f"{enemy.name} hesitates.")

        if not target.is_alive():
            self.combat_log.append(f"{target.name} has fallen!")

        self._end_turn(enemy)

    def execute_pet_action(self):
        """The current pet's turn (_execute_pet_action_core). A pet is wherever its owner is."""
        pet = self.current_actor
        if self.__dict__.get("_places") and pet is not None:
            pet._enc_place = getattr(getattr(pet, "owner", None), "_enc_place", None)
            self._eye = pet
        try:
            self._execute_pet_action_core()
        finally:
            self._eye = None

    def _execute_pet_action_core(self):
        """Execute the current pet's turn using Pet.choose_action - real
        autonomous pet AI (Kyle, 2026-09-06: "SHOULD have pets"), same
        overall shape as execute_monster_action but a pet always attacks
        ENEMIES (it's an ally, per is_ally) rather than picking from
        living_allies() the way Monster AI does. A pet targets whatever
        its owner's own default target would be, not a target it picks
        independently - matches real WoW pet behavior (a Hunter's pet
        attacks what the Hunter is fighting, not its own separate pick).
        """
        pet = self.current_actor
        if not pet or pet not in self.pets or not pet.is_alive():
            return

        owner = getattr(pet, "owner", None)
        target = self.default_target_for(owner) if owner is not None else self.default_target_for(pet)
        if target is None:
            self._end_turn(pet)
            return

        chosen_ability = pet.choose_action(target, allies=self.living_allies())
        if chosen_ability is None:
            self.combat_log.append(f"{pet.name} has no action to take.")
            self._end_turn(pet)
            return

        # party=self.living_allies() mirrors execute_ability's own call
        # (see its "party is only consulted by damage_and_heal abilities"
        # comment) - without this, a damage_and_heal pet ability (Tinker's
        # ZIGGI-6K: "Wrench Toss... deals small damage and smart heals the
        # lowest-HP ally") would fall back to _apply_smart_heal's no-party
        # default of healing only the CASTER (the pet itself), never a
        # real party member, silently defeating the entire point of a
        # healing-bot pet. Found and fixed during the pet-system push
        # (Oct 2026) while building ZIGGI-6K - every ally-targeting pet
        # ability was missing its real target list until now, not just
        # this one spec's.
        # PET AoE WAS NOT EXPRESSIBLE AT ALL, and this line is why it looked
        # like it was. A pet uses a player-schema Ability, and Ability did not
        # accept is_aoe - only MonsterAbility has it - so this getattr always
        # returned False no matter what the template authored. Authoring
        # target_type "enemy_aoe" instead was strictly WORSE: this branch
        # still passed a single target, so _hostile_recipients saw one enemy
        # while AOE_DAMAGE_MULTIPLIER was applied anyway, i.e. a single-target
        # hit at 60% damage.
        #
        # Ability now accepts is_aoe, so a pet AoE needs BOTH: is_aoe to get
        # the full enemy list here, and target_type "enemy_aoe" so
        # _hostile_recipients spreads it. Player abilities are unaffected -
        # execute_ability never reads is_aoe and never did.
        # A FRIENDLY ability needs a FRIENDLY target, and this is where two
        # pet heals were being thrown at the enemy. `target` above is always
        # the owner's enemy, and Ability._recipients resolves target_type
        # "party" by reading that argument: given a list it heals the list,
        # given anything else it "degrades to the caster rather than
        # silently no-op" - so a pet's party heal healed the pet. Measured
        # before this: ZIGGI-6K's Regenerative Field cast with its owner at
        # 30% health logged "ZIGGI-6K casts Regenerative Field on ZIGGI-6K"
        # and healed nobody, because ZIGGI-6K was already full. A
        # healing-bot pet that cannot heal its owner is the whole spec.
        #
        # The player path never hit this: the combat screen passes the party
        # list as `target` for a party-wide ability. A pet has no screen, so
        # the engine has to resolve it, exactly as it already does for
        # enemy_aoe two lines down. Mindbender's Whispered Mending
        # (target_type "ally") was wrong the same way.
        if chosen_ability.target_type in ("party", "ally", "self"):
            success, message = chosen_ability.use(pet, self.living_allies(),
                                                  party=self.living_allies(), engine=self)
        elif getattr(chosen_ability, "is_aoe", False) and (
                chosen_ability.target_type == "enemy_aoe"):
            success, message = chosen_ability.use(pet, self.living_enemies(),
                                                  party=self.living_allies(), engine=self)
        else:
            success, message = chosen_ability.use(pet, target, party=self.living_allies(),
                                                  engine=self)

        if success:
            self.combat_log.append(message)
        else:
            self.combat_log.append(f"{pet.name} hesitates.")

        if not target.is_alive():
            self.combat_log.append(f"{target.name} has fallen!")

        self._end_turn(pet)

    def execute_defend(self, actor):
        """Execute defend action."""
        from combat import tide as _tide
        _tide.on_pass(self, actor)
        log_entry = f"{actor.name} takes a defensive stance!"
        # In a tank posture, Defend is a shout: threat on every enemy (Kyle, 27 Nov 2026).
        from combat.tank_stance import in_tank_posture
        if in_tank_posture(actor):
            for enemy in self.living_enemies():
                amount = self.DEFEND_THREAT_PER_LEVEL * max(1, getattr(enemy, "level", 1) or 1)
                self.gain_threat(actor, enemy, amount * self._posture_mult(actor))
            log_entry = f"{actor.name} braces and roars a challenge at every enemy!"
        self.combat_log.append(log_entry)
        actor._defended_at = getattr(self, "_turn_counter", 0)
        try:
            from combat import encounters as _enc
            _enc.on_ability(self, actor, "defend", None, True)
        except Exception:                                          # noqa: BLE001
            pass
        self._end_turn(actor)

    def execute_flee(self, actor):
        """Leave the fight. Returns (fled, message).

        100% success, per Kyle on 3 Nov 2026: "We can have fleeing from
        combat at 100% chance." CombatAction.FLEE had been an enum member
        since the engine was written and nothing ever implemented it, so
        there was no way out of a fight at all - which is why a druid who
        could not act had to kill the process.

        No XP, no loot, no quest credit: _resolve_victory is deliberately
        not called. The enemies stay alive and keep whatever damage they
        took, matching the overworld's expectation that a fight you walked
        away from is a fight that did not happen.

        A full party flees together - one member running while the rest
        stay in combat is not a state anything else in the engine models.
        """
        if not self.is_active:
            return False, "The fight is already over."

        name = getattr(actor, "name", "The party")
        self.combat_log.append(f"{name} flees from combat!")
        self.is_active = False
        self.fled = True
        # Running away ends the fight as surely as winning it: nothing an enemy put on the
        # party follows it out. (Victory already did this; fleeing and wiping did not.)
        self.party.restore_after_combat()
        self.combat_phase = "fled"
        self.current_actor = None
        return True, f"{name} flees from combat!"
    
    def _party_auras(self):
        """A TALENT THAT REACHES THE PARTY (3 Dec 2026, Elemental Oath). A talent effect can't touch an ally on its own,
        so any key "party_aura_<stat>" a member carries becomes a fight-long buff of that stat on every ally, the
        member's own included, named for its source. Two members with the same aura don't stack (one copy each)."""
        from combat.status_effects import StatusEffect, EffectType
        for src in self.allies:
            if not hasattr(src, "get_talent_effects"):
                continue
            try:
                effects = src.get_talent_effects()
            except Exception:                                   # noqa: BLE001
                continue
            mods = {k[len("party_aura_"):]: v for k, v in effects.items()
                    if k.startswith("party_aura_") and isinstance(v, (int, float)) and v}
            if not mods:
                continue
            label = " and ".join(AURA_NAMES.get(k, "Party Aura") for k in sorted(mods))
            for ally in self.allies:
                if hasattr(ally, "apply_status_effect") and ally.is_alive():
                    # 99 turns, not a "permanent" length: a fight's buffs come off at its end (clear_combat_effects)
                    ally.apply_status_effect(StatusEffect(
                        "party_aura_" + "_".join(sorted(mods)), label, EffectType.BUFF, 99,
                        stat_mods=dict(mods), source_name=getattr(src, "name", ""), real_time_seconds=None))

    def _sworn_openings(self):
        """A Sworn passive that steadies the whole party as a fight opens (Wave 4, Orlando):
        its "_opening" block, {"turns": n, "mods": {...}}, goes on every living ally."""
        try:
            from world import personal_kits as _PK
        except Exception:
            return
        members = [m for m in self.party.members if m is not None]
        for holder in members:
            rid = getattr(holder, "recruit_id", None)
            block = ((_PK.get_sworn(rid) or {}).get("passives") or {}) if rid else {}
            opening = block.get("_opening")
            if not isinstance(opening, dict) or not holder.is_alive():
                continue
            for m in members:
                if m.is_alive() and hasattr(m, "apply_status_effect"):
                    m.apply_status_effect(StatusEffect(
                        f"sworn_opening_{rid}", block.get("_name", "Sworn"), EffectType.BUFF,
                        int(opening.get("turns", 3)), stat_mods=dict(opening.get("mods") or {}),
                        source_name=holder.name, real_time_seconds=None))
            self.combat_log.append(f"{holder.name}: {block.get('_name', 'Sworn')}.")

    def _end_turn(self, actor):
        """Shared turn-end logic: consume turn, decrement cooldowns, restore resources."""
        # anything that isn't a tagged spell (a monster's swing, a pass, an item) is a medium action
        from combat.abilities import MEDIUM_SPEED
        if self.is_ally(actor):
            from combat.windup import ally_turn_ended
            ally_turn_ended(self)
        try:
            from combat import encounters as _enc
            _enc.after_turn(self, actor)
        except Exception as _e:                                    # noqa: BLE001
            self.combat_log.append(f"(encounter script error: {type(_e).__name__}: {_e})")
        for e in self.enemies:
            note = getattr(e, "_windup_note", None)
            if note:
                self.combat_log.append(note)
                e._windup_note = None
        speed = getattr(actor, "_cast_speed", MEDIUM_SPEED) or MEDIUM_SPEED
        actor._cast_speed = MEDIUM_SPEED
        self.turn_meter.consume_turn(actor, speed)
        self.current_actor = None
        self.combat_phase = "resolution"
        
        # Cooldowns and status effects both advance ONLY for the actor whose
        # turn just ended - "1 turn" means one of YOUR turns, not one of
        # anybody's. Previously both combatants were advanced on every single
        # turn, so a 4-turn Rejuvenation on the player lost 2 turns per round
        # (one on the player's turn, one on the enemy's) and a 4-turn DoT on
        # the enemy did the same. Every duration in the game was effectively
        # halved, and worse, it was halved unevenly once the turn meter let a
        # fast combatant act twice in a row.
        if hasattr(actor, "ability_book"):
            actor.ability_book.decrement_all_cooldowns()
        elif hasattr(actor, "decrement_all_cooldowns"):
            actor.decrement_all_cooldowns()
        # The shared potion cooldown is counted in the actor's own turns too (Kyle, 3 Dec 2026), not in seconds
        # that run while you sit and think.
        if (getattr(actor, "consumable_cooldown", 0) or 0) > 0:
            actor.consumable_cooldown = max(0.0, actor.consumable_cooldown - 1)
        # A Shaman's totems run down on the same clock (combat/totems.py).
        if getattr(actor, "active_totems", None):
            from combat import totems as _totems
            _totems.tick(actor)

        # Restore resources for next turn (Characters only - monsters don't
        # use mana/rage/energy pools).
        if hasattr(actor, "restore_resources_between_turns"):
            actor.restore_resources_between_turns()

        if self._delayed:
            self._land_delayed(actor)

        # Tick DoTs/HoTs/buffs riding on the actor who just acted.
        # A SPED-UP MONSTER'S EFFECTS KEEP REAL TIME (enemy tempo): a sunder, a stun or a DoT the party put on it
        # counts in its turns, so at 2.5x tempo it would wear off 2.5x sooner. Ticked once per `tempo` of its
        # turns instead, carried as a fraction, so a three-turn debuff lasts as long as it does on anyone.
        tempo = max(1.0, getattr(actor, "_tempo", 1.0))
        tick_now = True
        if tempo > 1.0:
            actor._tempo_tick = getattr(actor, "_tempo_tick", 0.0) + 1.0 / tempo
            tick_now = actor._tempo_tick >= 1.0 - 1e-9
            if tick_now:
                actor._tempo_tick -= 1.0
        if tick_now and hasattr(actor, "tick_status_effects"):
            for msg in actor.tick_status_effects():
                self.combat_log.append(msg)
        # A RAISED PET'S TIME RUNS OUT (Wave 4, Stelios): laid to rest after its last turn.
        life = getattr(actor, "_lifespan", None)
        if life is not None and actor.is_alive():
            actor._lifespan = life - 1
            if actor._lifespan <= 0:
                actor.current_health = 0
                self.combat_log.append(f"{actor.name} is laid to rest.")

    def _note_downs(self):
        """Wave 4 (world/group_dynamics.py): who in the party went down first, and how low anyone got."""
        order = self.__dict__.setdefault("_down_order", [])
        low = self.__dict__.setdefault("_lowest", {})
        for m in getattr(self.party, "members", []) or []:
            hp = getattr(m, "health", 0) or 0
            if not hp or getattr(m, "_coop_owner", None):
                continue        # a co-op friend's character: their game keeps its own story (never ours, never saved)
            frac = max(0.0, m.current_health / hp)
            rid = getattr(m, "recruit_id", None) or getattr(m, "name", "")
            low[rid] = min(low.get(rid, 1.0), frac)
            if m.current_health <= 0 and rid not in order:
                order.append(rid)
                from world import challenges
                challenges.note_fall(self.party, m)

    def _check_combat_end(self):
        """Check for victory (all enemies down) or defeat (party wiped)."""
        self._note_downs()
        if not any(e.is_alive() for e in self.enemies):
            # A BOSS THAT GETS UP AGAIN (Nahari, 23 Dec 2026): its script can say the fight isn't over
            from combat import encounters as _enc
            if _enc.not_over(self):
                return
            self._resolve_victory()
        elif not self.alive_allies():
            self.is_active = False
            self.victory = False
            try:
                from combat import encounters as _enc
                _enc.end(self, False)
            except Exception:                                      # noqa: BLE001
                pass
            self.combat_log.append("Defeat! The party has been wiped out!")
            from world import challenges
            challenges.after_fight(self.party, False)
            try:
                from world.bond_manager import get_bond_manager
                order = getattr(self, "_down_order", [])
                get_bond_manager().last_first_down = order[0] if order else None
            except Exception:
                pass
            self.party.restore_after_combat()

    _loot_item_drop_table = None  # class-level cache, loaded once across all CombatEngine instances

    @classmethod
    def _get_loot_item_drops(cls, creature_name):
        """LootItem drop entries for a creature, from
        data/creatures/quest_drops.json. Cached at the class level after
        first load - this file doesn't change during a play session, so
        re-parsing it on every single kill in every fight would be pure
        waste. Returns [] for a creature with no entries (the overwhelming
        majority), never raises on a missing/malformed file."""
        if cls._loot_item_drop_table is None:
            import json
            from pathlib import Path
            path = Path(__file__).parent.parent / "data" / "creatures" / "quest_drops.json"
            try:
                with open(path, "r", encoding="utf-8") as f:
                    cls._loot_item_drop_table = json.load(f).get("drops", {})
            except (OSError, json.JSONDecodeError):
                cls._loot_item_drop_table = {}
        return cls._loot_item_drop_table.get(creature_name, [])

    def _class_weapon_start(self, enemy):
        """What starts this character's class weapon, if this boss left it (world/class_weapons.py)."""
        if not getattr(enemy, "is_boss", False) or getattr(enemy, "is_summoned", False):
            return []
        try:
            from world.class_weapons import roll_start
            got = roll_start(self.player, enemy.name, bool(getattr(self, "heroic", False)), self.party)
        except Exception as exc:                                  # noqa: BLE001
            print(f"WARNING: class weapon: {exc}")
            return []
        return [got] if got else []

    def _no_room(self, enemy, item):
        """A drop that didn't fit in the bags. A boss's rare and epic things, and every collectable (a mount, a charm),
        go to the mailbox, because some bosses can only be fought once a week. Anything else is left behind."""
        name = item.name
        # CO-OP: gear is Need/Greed's, bags or no bags. In a friend's own payout it isn't theirs yet, and the fight host's
        # goes into the roll with the rest (coop/fight._held_gear reads coop_overflow)
        from coop.payout import _gear
        if _gear(item):
            if getattr(self, "_coop_guest", False):
                return
            if any(getattr(m, "_coop_owner", None) for m in getattr(self.party, "members", None) or []):
                self.coop_overflow = getattr(self, "coop_overflow", []) + [(enemy, item)]
                self.combat_log.append(f"{enemy.name} dropped: {name}!")
                return
        if self._windowed():
            from world.loot_rules import Left
            self.combat_log.append(f"{enemy.name} dropped {name}, but your bags are full!")
            self.loot_missed.insert(0, name)
            self.loot_left.append(Left(item, enemy.name, "full"))
            return
        self.post_drop(enemy, item)

    def _windowed(self):
        """Somebody's there to pick things up off the ground, and it's theirs to pick up."""
        return self.loot_window and not getattr(self, "_coop_guest", False) and not any(
            getattr(m, "_coop_owner", None) for m in getattr(self.party, "members", None) or [])

    def _sort_the_loot(self):
        """The player's own rules, last of all: gear that they don't pick up without being asked goes back on the ground (world/loot_rules.py)."""
        if not self._windowed():
            return
        from world import loot_rules as LR
        auto = LR.rules_of(self.player)["auto"]
        for item in list(self.loot_gained):
            if not any(i is item for i in self.player.inventory) or not LR.answers_to_the_floor(item):
                continue
            if auto and LR.passes(self.player, item):
                continue
            self.player.inventory[:] = [i for i in self.player.inventory if i is not item]
            self.loot_gained = [i for i in self.loot_gained if i is not item]
            self.loot_left.append(LR.Left(item, "Left on the ground", "wait" if LR.passes(self.player, item) else "rule"))

    def post_drop(self, enemy, item):
        """To the mailbox if it's worth the stamp, else left behind (see _no_room)."""
        name = item.name
        from world.mail import post_left_behind
        if post_left_behind(self.party, enemy.name, item, blue=getattr(enemy, "is_boss", False)):
            self.combat_log.append(f"{enemy.name} dropped {name}. Your bags are full, so it's in your mailbox.")
            self.loot_missed.insert(0, name)
            self.loot_posted.append(name)
            return
        self.combat_log.append(f"{enemy.name} dropped {name}, but your bags are full!")
        self.loot_missed.insert(0, name)

    def _resolve_victory(self):
        """Award XP, loot and currency once every enemy is down."""
        self.is_active = False
        self.victory = True
        from entities.loot_item import held_stacks
        self.held_before = held_stacks(self.player)                # so the loot window can say how many you got, and not only how many you've got
        # CO-OP LEVEL SYNC comes off first, so everyone's paid at their real level (coop/levelsync.py)
        try:
            from coop.levelsync import unsync as _unsync
            _unsync(list(getattr(self.party, "members", []) or []))
        except Exception as exc:                                  # noqa: BLE001
            print(f"WARNING: co-op level sync not undone: {exc}")
        try:
            from combat import encounters as _enc
            _enc.end(self, True)
        except Exception:                                          # noqa: BLE001
            pass

        # Clear lingering DoTs/HoTs/buffs on the whole party so nothing leaks
        # into the next fight (a Rejuvenation ticking through the overworld,
        # or an enemy debuff still stuck on someone two encounters later).
        self.party.restore_after_combat()

        # what a boss put up for a moment (a chain, a stolen hide) isn't somebody the party beat
        defeated = ", ".join(e.name for e in self.enemies if getattr(e, "_enc_role", None) != "short")
        self.combat_log.append(f"Victory! The party defeated {defeated}!")
        # LIVING RUNES (world/runes.record_kills): every rune on a soul counts the kills, trivial ones aside
        try:
            from world.runes import record_kills as _rune_kills
            for _m in (self.party.members if self.party else [self.player]):
                _n = sum(1 for _e in self.enemies if int(getattr(_e, "level", 1) or 1) >= int(getattr(_m, "level", 1) or 1) - 5)
                _rune_kills(_m, _n)
        except Exception as exc:                                  # noqa: BLE001
            print(f"WARNING: rune growth failed: {exc}")

        # Advance any active quest tracking these kills - real
        # QuestManager.record_kill call per enemy, not a batch, since
        # each enemy could independently be a boss (is_boss varies per
        # enemy in a mixed pull, e.g. a boss with trash adds).
        from world.quest_manager import get_quest_manager
        quest_mgr = get_quest_manager()
        from world.faction_manager import get_faction_manager
        faction_mgr = get_faction_manager()
        self.faction_gains = {}
        # the leader's tabard (world/tabards.py): in a heroic dungeon its faction takes the kill rep.
        # self.heroic is set by heroic mode, which isn't built yet (docs/tabards_design.md)
        from world.tabards import worn_by
        _tabard = worn_by(self.player)
        for e in self.enemies:
            quest_mgr.record_kill(e.name, self.zone, is_boss=getattr(e, "is_boss", False))
            # Only enemies a faction has a stake in pay anything - see faction_manager's docstring for why
            # this is not a flat "dungeon mobs give rep" rule. Almost every call here is a dict miss.
            # Returns a LIST - shared ground pays everyone with a stake in it, so one boss in the
            # Barrens can move both Orgrimmar and Thunder Bluff.
            for fid, gained, tier_up in faction_mgr.award_for_kill(
                    e.name, zone=self.zone, is_boss=getattr(e, "is_boss", False),
                    heroic=bool(getattr(self, "heroic", False)), tabard=_tabard):
                # a SECRET faction's standing moves in silence: no gain line, no tier-up line, nothing that
                # says where it came from (Kyle, 15 Nov 2026: "not advertised where rep comes from")
                if getattr(faction_mgr.get(fid), "secret", False):
                    continue
                self.faction_gains[fid] = self.faction_gains.get(fid, 0) + gained
                if tier_up:
                    self.combat_log.append(
                        f"You are now {tier_up['name']} with {faction_mgr.get(fid).name}.")
                    from world.collection import exalted_line
                    if tier_up.get("id") == "exalted" and exalted_line(fid):
                        self.combat_log.append(exalted_line(fid))
        for fid, amt in self.faction_gains.items():
            self.combat_log.append(f"+{amt} reputation with {faction_mgr.get(fid).name}.")

        # BANTER on the two combat moments worth a reaction: a boss going down, and somebody walking
        # out of a fight that nearly ended them. The beat is queued here and drawn by the overworld
        # once the player is back on their feet - a line over the victory screen would be noise.
        from world.banter_manager import get_banter_manager
        banter = get_banter_manager()
        from world.bond_manager import get_bond_manager
        get_bond_manager().on_kills(self.enemies, self.party, zone=self.zone)
        cleared = False                                             # was that the last boss of a dungeon?
        if any(getattr(e, "is_boss", False) for e in self.enemies):
            banter.fire("boss_down", self.party, zone=self.zone)
            # the LAST boss of a dungeon moves the auction house on six hours (world/market/market.py)
            from world.market.market import on_boss_down
            cleared = on_boss_down(self.party, self.enemies)
        hurt = [m for m in getattr(self.party, "members", [])
                if getattr(m, "health", 0) and m.current_health / m.health <= 0.15]
        if hurt and not any(getattr(e, "is_boss", False) for e in self.enemies):
            banter.fire("close_call", self.party, zone=self.zone)
        alive = [m for m in hurt if m.current_health > 0]
        if alive:
            # Wave 3: the healer who pulled them through, and a friend who saw it (relationship_manager)
            get_bond_manager().on_close_call(self.party, alive)
        # Wave 4: who went down first, who was still up at the end, and the near-deaths a healer turned round
        try:
            order = getattr(self, "_down_order", [])
            # only our own characters: a co-op friend's are theirs, so their bonds are their game's to record
            members = [m for m in (getattr(self.party, "members", []) or []) if not getattr(m, "_coop_owner", None)]
            standing = [getattr(m, "recruit_id", None) for m in members if m.current_health > 0]
            low = getattr(self, "_lowest", {})
            healers = [getattr(m, "recruit_id", None) for m in members if m.current_health > 0
                       and getattr(m, "char_class", "") in ("Priest", "Paladin", "Druid", "Shaman", "Sun Cleric",
                                                             "Bloodmage", "Chronomancer", "Primalist")]
            saves = [(h, rid) for rid, f in low.items() if f <= 0.10 and rid in standing
                     for h in healers[:1] if h and h != rid]
            get_bond_manager().on_fight_won(self.party, first_down=order[0] if order else None,
                                            standing=[s for s in standing if s], saves=saves,
                                            boss=any(getattr(e, "is_boss", False) for e in self.enemies), cleared=bool(cleared))
        except Exception:
            pass
        # a stranger from the dungeon finder has a word to say when the last boss goes down
        try:
            from world import dungeon_finder
            for e in self.enemies:
                if getattr(e, "is_boss", False):
                    dungeon_finder.on_fight(self.party, True, e.name)
                    from world import friend_post
                    friend_post.note_boss(self.party, e.name)       # your friends hear about the big ones
        except Exception as exc:                                   # noqa: BLE001
            print(f"WARNING: dungeon finder line failed: {exc}")

        # XP is summed across every enemy, then awarded to the whole roster.
        # Active members get full value, benched get a reduced share.
        exp_reward = sum(self._calculate_exp_reward(e) for e in self.enemies)
        self.combat_log.append(f"Gained {exp_reward} experience!")
        # Stored as an attribute (not just logged) so the victory screen can
        # show a clean "+X EXP" line without scraping combat_log text.
        self.exp_earned = exp_reward

        levelled = list(self.party.award_experience(exp_reward, kill=True))
        # A CO-OP GROUP FIGHT has room for only some of each player's companions (coop/fight.allot). The ones who sat
        # it out are still in the party, and earn the kill's full experience as they would solo (Kyle's answer #8,
        # "Full XP for everyone": grouping is never worse than playing alone). Our own only: a friend's characters
        # are paid by their own game.
        home = getattr(self.party, "_coop_home", None) or []
        if home:
            from world.town.house import spend_rested
            for member in home:
                if member is None or member in self.party.members or getattr(member, "_coop_owner", None) \
                        or not member.is_alive():
                    continue
                from world import challenges as _ch
                due = _ch.xp(self.party, exp_reward + spend_rested(member, exp_reward), "kill")
                gained = member.gain_experience(due) if due else 0
                if gained:
                    levelled.append((member, gained))
        for member, levels in levelled:
            if levels == 1:
                self.combat_log.append(
                    f"{member.name} leveled up! Now level {member.level}!")
            else:
                self.combat_log.append(
                    f"{member.name} gained {levels} levels! (now {member.level})")
            if member is self.player:
                for line in self._format_level_gains():
                    self.combat_log.append(line)

        # Loot rolls once per enemy, always into the PLAYER's own bag
        # specifically (per Kyle: kill loot always goes to the active
        # player character, even though every character - including
        # companions - now has their own independent inventory). Gear for
        # a companion is assigned by equipping it onto them afterward from
        # the party/inventory screen, moving it out of the player's bag.
        #
        # Bosses use generate_boss_loot() instead of the trash roll: a
        # guaranteed drop, floored at Rare ("blue") rarity, so killing a
        # boss is reliably worth it rather than rolling the identical table
        # a wolf rolls. Trash keeps the normal 35% chance / unfloored rarity.
        #
        # Fixed/curated boss loot (entities/boss_loot.py) is checked FIRST,
        # ahead of the procedural roll - a small, growing set of dungeon
        # bosses (Sunken Grotto's three, so far) have hand-authored drop
        # pools instead of a fully-random item, so their loot can be
        # designed around their theme (Kyle: "crab will have int/sp
        # shield, str/sp boots, and tank trinket", etc). Any boss not in
        # that table falls through to generate_boss_loot() exactly as
        # before - this never changes behavior for bosses without a
        # fixed table.
        # A BOSS CAN NOW DROP SEVERAL ITEMS, so this is a list of drops
        # rather than one. get_fixed_boss_loot_all returns one item for an
        # ordinary boss (identical behaviour), three for the Return Voyage's
        # double boss, and NONE for the second member of that pair, whose
        # hoard is the first member's - see entities/boss_loot.MULTI_DROP and
        # SHARED_HOARD. The empty list matters: a boss who shares a hoard
        # must not fall through to the procedural roll, or he adds a fourth
        # drop to a fight specified as three. `is None` would have let him.
        # every material roll below asks material_tiers where it is (the pure 60 rule)
        from entities.material_tiers import set_active_zone
        set_active_zone(self.zone)
        from world.raid_tiers import of_zone as _raid_tier_of
        _raid_tier = _raid_tier_of(getattr(self.zone, "name", self.zone))       # "normal" anywhere but in a harder raid
        if _raid_tier == "normal":                                             # or on a hunt, out in the open
            _raid_tier = next((e._raid_tier for e in self.enemies if getattr(e, "is_boss", False) and getattr(e, "_raid_tier", "normal") != "normal"), "normal")
        for enemy in self.enemies:
            # A SUMMONED ADD DROPS NOTHING. A boss that calls for help every
            # six turns would otherwise be an infinite loot faucet for anyone
            # willing to stand there and keep killing the help, which turns a
            # mechanic into a farm. Same reasoning in _calculate_exp_reward.
            if getattr(enemy, "is_summoned", False):
                continue
            # THE UNMAPPED (world/unmapped/run.loot): Fragments, gear on the ladder and town goods, all carried until a
            # checkpoint banks them; nothing from the normal tables
            if getattr(enemy, "_unmapped", None) is not None:
                try:
                    from world.unmapped.run import loot as _um_loot
                    self.combat_log.extend(_um_loot(enemy, self))
                except Exception as exc:  # never let it break victory
                    print(f"WARNING: unmapped loot failed: {exc}")
                continue
            # HIDDEN ZONES LIFT THE LOOT. Kyle, 14 Nov: in a hidden level "they drop at 4 to 5 ilvl",
            # and "I WANT to be rewarded for exploring". world/difficulty.apply_health sets the lift;
            # it raises both the creature's level and the player-level cap the item is held to, and
            # a hidden-zone monster drops more often than ordinary trash.
            lift = int(getattr(enemy, "loot_ilvl_bonus", 0) or 0)
            if getattr(enemy, "is_boss", False):
                # 66 in a dungeon, 68 in a skull zone or hidden level, 69 in a frontier zone (world/heroic.item_level_for)
                from world.heroic import item_level_for as _hilvl
                _HEROIC_ILVL = _hilvl(self.zone)
                if getattr(self, "mythic", False):
                    from world.mythic import item_level_for as _milvl
                    _HEROIC_ILVL = _milvl(self.zone)
                drops = get_fixed_boss_loot_all(enemy.name, heroic_ilvl=_HEROIC_ILVL if self.heroic else None, raid_tier=_raid_tier)
                if not drops and not shares_hoard(enemy.name):
                    drops = [self.loot_generator.generate_boss_loot(
                        creature_level=(_HEROIC_ILVL if self.heroic else enemy.level + lift),
                        char_class=self.player.char_class,
                        player_level=(_HEROIC_ILVL if self.heroic else self.player.level + lift),
                    )]
            elif self.heroic and getattr(enemy, "_heroic", False):
                # heroic trash drops above a normal level-60 dungeon's gear (world/heroic.TRASH_ITEM_LEVEL)
                from world.heroic import trash_item_level_for as _htlvl
                _HT = _htlvl(self.zone)
                if getattr(self, "mythic", False):
                    from world.mythic import trash_item_level_for as _mtlvl
                    _HT = _mtlvl(self.zone)
                drops = [self.loot_generator.generate_loot_for_creature(
                    creature_level=_HT, char_class=self.player.char_class, player_level=_HT)]
            else:
                drops = [self.loot_generator.generate_loot_for_creature(
                    creature_level=enemy.level + lift,
                    char_class=self.player.char_class,
                    player_level=self.player.level + lift,
                    **({"drop_chance": 0.6} if lift else {}),
                )]
                # FRONTIER TRASH CAN DROP AN EPIC. Kyle, 14 Nov: "frontier dungeon zones can have
                # epics at low chance." Rare, on top of the normal roll, at the lifted item level.
                ec = float(getattr(enemy, "loot_epic_chance", 0.0) or 0.0)
                if ec and random.random() < ec:
                    drops.append(self.loot_generator.generate_item_for_class(
                        self.loot_generator._roll_target_class(self.player.char_class),
                        min(enemy.level, self.player.level + 2) + lift, rarity="epic"))
            if not getattr(enemy, "is_boss", False):
                # A RAID'S TRASH has its own drops (world/raid.py): now and then a trash-only epic, and its material
                try:
                    from world.raid import trash_drops as _raid_trash
                    drops = list(drops) + _raid_trash(enemy, getattr(self.zone, "name", self.zone))
                except Exception as exc:    # noqa: BLE001
                    print(f"WARNING: raid trash loot failed: {exc}")
            if _raid_tier != "normal":
                # A HARDER RAID'S EMBERS: every boss drops that difficulty's, for raising crafted gear (world/raid_craft.py)
                try:
                    from world.gathering_manager import get_gathering_node_manager
                    from world.raid_craft import drops as _embers
                    for mid in _embers(_raid_tier, getattr(enemy, "is_boss", False), random):
                        mat = get_gathering_node_manager().make_material_instance(mid)
                        if mat is not None:
                            self.player.add_material(mat)
                            self.loot_gained.append(mat)
                            self.combat_log.append(f"{enemy.name} dropped: {mat.name}.")
                except Exception as exc:    # noqa: BLE001
                    print(f"WARNING: raid ember drop failed: {exc}")
            if self.heroic and (getattr(enemy, "is_boss", False) or getattr(enemy, "_heroic", False)):
                # heroic loot is worn at 60 whatever its level (world/heroic.WORN_AT)
                from world.heroic import WORN_AT as _HEROIC_WORN
                for d in drops:
                    if d is not None and (getattr(d, "required_level", 0) or 0) > _HEROIC_WORN:
                        d.required_level = _HEROIC_WORN
            if self.heroic and getattr(enemy, "is_boss", False):
                # and the first top-tier ore, wood or gem (world/heroic.roll_materials, Kyle 18 Nov 2026)
                try:
                    from world.heroic import roll_materials, roll_pattern
                    from world.gathering_manager import get_gathering_node_manager
                    # a Master epic pattern, now and then (tools/build_master_crafting.py)
                    pid = roll_pattern()
                    if pid:
                        from world.recipe_manager import make_recipe_scroll
                        scroll = make_recipe_scroll(pid)
                        if scroll is not None:
                            drops.append(scroll)
                    for mid, qty in roll_materials():
                        mat = get_gathering_node_manager().make_material_instance(mid)
                        if mat is not None:
                            mat.quantity = qty
                            self.player.add_material(mat)
                            self.loot_gained.append(mat)
                            self.combat_log.append(f"{enemy.name} dropped: {mat.name}{' x%d' % qty if qty > 1 else ''}.")
                except Exception as exc:  # a bonus; never let it break victory
                    print(f"WARNING: heroic material drop failed: {exc}")
                # HEROIC STAGE 2 (tools/build_heroic_rewards.py, Kyle 21 Nov 2026): Frontier Marks (five, one a head) from every heroic
                # boss, and the dungeon's heroic-only item from its last boss, now and then
                try:
                    from world.heroic import frontier_mark, roll_heroic_only, MARKS_PER_BOSS
                    mark = frontier_mark(MARKS_PER_BOSS)
                    if mark is not None:
                        self.player.add_material(mark)
                        self.loot_gained.append(mark)
                        self.combat_log.append(f"{enemy.name} dropped: {mark.name} x{mark.quantity}.")
                    if getattr(self, "mythic", False):              # Frontier Crowns, the mythic shelf's money (world/mythic.py)
                        from world.mythic import beaten, crowns
                        said = beaten(enemy.name, getattr(self.zone, "name", self.zone))
                        if said:
                            self.combat_log.append(said)
                        crown = crowns()
                        if crown is not None:
                            self.player.add_material(crown)
                            self.loot_gained.append(crown)
                            self.combat_log.append(f"{enemy.name} dropped: {crown.name} x{crown.quantity}.")
                    only = roll_heroic_only(enemy.name)
                    if only is not None:
                        drops.append(only)
                    # the Gordok's tribute: their king beaten with his guards still standing (world/gordok_tribute.py)
                    from world import gordok_tribute as _gordok
                    if enemy.name == _gordok.KING:
                        extra, gifts, line = _gordok.pay(_gordok.standing())
                        if line:
                            self.combat_log.append(line)
                            _gordok.note(_gordok.standing())
                            drops.extend(gifts)
                            more = frontier_mark(extra)
                            if more is not None:
                                self.player.add_material(more)
                                self.loot_gained.append(more)
                                self.combat_log.append(f"The Gordok gave you: {more.name} x{more.quantity}.")
                except Exception as exc:  # a bonus; never let it break victory
                    print(f"WARNING: heroic mark or heroic-only drop failed: {exc}")
            if self.heroic:
                for d in drops:                                  # the card's green "Heroic" (Kyle, 24 Dec 2026)
                    if d is not None and getattr(d, "is_gear", False) and not getattr(d, "bag_capacity", 0):
                        d.heroic = "mythic" if getattr(self, "mythic", False) else True
            if getattr(self, "timewalk", False) and getattr(enemy, "is_boss", False):
                try:
                    from world.timewalking import boss_marks
                    try:
                        from world.atlas import record as _rec
                        _rec().bump("timewalk_boss")
                    except Exception:      # noqa: BLE001
                        pass
                    wm = boss_marks()
                    if wm is not None:
                        self.player.add_material(wm)
                        self.loot_gained.append(wm)
                        self.combat_log.append(f"{enemy.name} dropped: {wm.name} x{wm.quantity}.")
                except Exception as exc:  # a bonus; never let it break victory
                    print(f"WARNING: timewalking marks failed: {exc}")
            for loot in [d for d in drops if d]:
                if self.player.add_to_inventory(loot):
                    self.loot_dropped = loot
                    self.loot_gained.append(loot)
                    self.combat_log.append(f"{enemy.name} dropped: {loot.name}!")
                else:
                    # Bag full - the kill still happened and XP/currency
                    # below is unaffected, but the item itself never enters
                    # inventory. Silently eating the drop would just look
                    # like a missing-loot bug, so it's called out in the log.
                    self._no_room(enemy, loot)

            # NAMED EPICS. Kyle, 2026-10-28: "occasional drops as epic after lvl 30 in Dungeons
            # and also for world drop after lvl 30." Rolled separately from the gear roll above
            # because that roll is bypassed on every level 30+ boss - get_fixed_boss_loot hands
            # back a fixed rare before rarity is ever considered, which is why there was not one
            # epic in the game. See entities/epic_drops.py for the rates and the reasoning.
            from entities.epic_drops import roll_epic
            # One roll, then one pick by the ZONE's level (Kyle, 16 Nov: "picked by zone level").
            epic = roll_epic(enemy, self.player.level, zone=self.zone)
            if epic is not None:
                if self.player.add_to_inventory(epic):
                    self.loot_gained.append(epic)
                    self.combat_log.append(f"{enemy.name} dropped: {epic.name}!")
                else:
                    self._no_room(enemy, epic)

            # RECIPE SCROLLS. entities/recipe_drops.py decides; world/recipe_manager builds the
            # item; the inventory screen already knows how to learn from one on click. This call
            # site is the thing that was missing - 135 recipes carried source "drop" and nothing in
            # the codebase ever asked for one, so they were labelled as world drops and could not
            # be found. Rolled per enemy, same as every other drop here.
            from entities.recipe_drops import roll_recipe
            scroll_id = roll_recipe(enemy)
            # and a rare's or a boss's own pattern (world/recipe_finds.py), which only it carries
            from world.recipe_finds import roll_creature
            own = roll_creature(enemy, heroic=bool(self.heroic))
            if own:
                scroll_id = own
            else:
                # or one of a raid's own patterns, off its bosses and its trash (world/raid.roll_pattern)
                try:
                    from world.raid import roll_pattern as _raid_pattern
                    scroll_id = _raid_pattern(enemy, getattr(self.zone, "name", self.zone)) or scroll_id
                except Exception as exc:    # noqa: BLE001
                    print(f"WARNING: raid pattern roll failed: {exc}")
            if scroll_id:
                from world.recipe_manager import make_recipe_scroll
                scroll = make_recipe_scroll(scroll_id)
                if scroll is not None:
                    if self.player.add_to_inventory(scroll):
                        self.loot_gained.append(scroll)
                        self.combat_log.append(f"{enemy.name} dropped: {scroll.name}!")
                    else:
                        self._no_room(enemy, scroll)

            # A WILD MOUNT, rarely, from the one open-world rare that fits it (sheets H9 and H10, 19 Nov 2026;
            # world/collection.rare_drop). It's a Collection item, so it can be learned, sold or mailed like any.
            from world.collection import rare_drop, make_item as _make_collectable
            _mount_id = rare_drop(enemy.name, heroic=bool(self.heroic)) if getattr(enemy, "is_boss", False) else None
            _mount = _make_collectable(_mount_id) if _mount_id else None
            if _mount is not None:
                if self.player.add_to_inventory(_mount):
                    self.loot_gained.append(_mount)
                    self.combat_log.append(f"{enemy.name} dropped: {_mount.name}!")
                else:
                    self._no_room(enemy, _mount)

            # ITS OWN LOOK, one kill in a thousand: the charm that lets you walk the map as this creature, a bag item
            # like any collectable, to learn or to sell (Kyle, 12 Dec 2026)
            from world.collection import look_drop as _look_drop
            _look_id = _look_drop(enemy.name)
            _look = _make_collectable(_look_id) if _look_id else None
            if _look is not None:
                if self.player.add_to_inventory(_look):
                    self.loot_gained.append(_look)
                    self.combat_log.append(f"{enemy.name} dropped: {_look.name}!")
                else:
                    self._no_room(enemy, _look)

            # Per-creature LootItem drops (quest items, materials, trash)
            # - a real drop table, separate from the gear roll above.
            # Added specifically to close the Sagewood Petal gap Kyle
            # found (a fetch quest referencing an item nothing dropped) -
            # data/creatures/quest_drops.json is the real source of
            # truth, keyed by the same creature-name string Monster.name
            # already carries.
            # ...plus a T0 set token, if this is one of the bosses that carries them
            # (world/set_tokens.py: 20% a kill, guaranteed on a dungeon's last boss).
            from world import set_tokens as _set_tokens
            from world import class_books as _books       # Dire Maul's books, pages and binding pieces
            for drop_def in list(self._get_loot_item_drops(enemy.name)) + _set_tokens.roll(enemy.name, raid_tier=_raid_tier) \
                    + _books.roll(enemy.name, self.player, self.party, heroic=bool(getattr(self, "heroic", False))) \
                    + self._class_weapon_start(enemy):
                import random as _random
                if _random.random() > drop_def.get("chance", 1.0):
                    continue
                # Quest-category items stop dropping once the player
                # already has enough for every active quest that wants
                # them (Kyle's bug report - quest items are never
                # sellable, so over-dropping them left dead weight
                # permanently stuck in the bag with no way to clear it).
                # Materials/trash aren't quest-gated at all and always
                # pass this check.
                item_id = drop_def["item_id"]
                if drop_def.get("category", "quest") == "quest":
                    from world.quest_manager import get_quest_manager
                    if not get_quest_manager().still_needs_item(self.player, item_id):
                        continue
                # A CRAFTING MATERIAL goes in the material bag, where the benches and barter stalls look. Dropped as loot
                # it could be carried and never used: Mulgore's Eclipse Scrap was (21 Dec 2026).
                if drop_def.get("category") == "material":
                    from world.gathering_manager import get_gathering_node_manager
                    _mat = get_gathering_node_manager().make_material_instance(item_id)
                    if _mat is not None:
                        _mat.quantity = drop_def.get("amount", 1)
                        self.player.add_material(_mat)
                        self.loot_gained.append(_mat)
                        self.combat_log.append(f"{enemy.name} dropped: {_mat.name}!")
                        continue
                from entities.loot_item import LootItem, add_loot_item

                def _held(_id=item_id):
                    return sum(i.quantity for i in self.player.inventory if isinstance(i, LootItem) and i.item_id == _id)
                _had = _held()
                fit = add_loot_item(
                    self.player, item_id, drop_def["name"],
                    category=drop_def.get("category", "quest"),
                    amount=drop_def.get("amount", 1),
                    description=drop_def.get("description", ""),
                    icon_id=drop_def.get("icon_id"),
                    sell_price=drop_def.get("sell_price", 0),
                    rarity=drop_def.get("rarity"),
                    starts_quest_id=drop_def.get("starts_quest") or drop_def.get("starts_quest_id"),
                )
                if fit:
                    self.combat_log.append(f"{enemy.name} dropped: {drop_def['name']}!")
                    # THE VICTORY SCREEN READS loot_gained, NOT THE LOG. Kyle, 2026-10-31:
                    # "When killing a monster that drops quest items, the victory screen doesnt
                    # show the quest item drops (it only shows equipment and vendor trash)."
                    # Every other drop path in this method appends to loot_gained; this one was
                    # written later and only ever wrote a log line, so the one drop a player is
                    # actively hunting was the one drop the results panel stayed silent about.
                    #
                    # add_loot_item returns True/False (it stacks, so there is no single new
                    # object to hand back), so the stack it landed in is fetched out of the bag.
                    # Reversed because a brand-new stack is appended at the end, and the panel
                    # only reads .name and .get_rarity_color(), both of which LootItem has.
                    stack = next((it for it in reversed(self.player.inventory)
                                  if isinstance(it, LootItem) and it.item_id == item_id), None)
                    if stack is not None:
                        self.loot_gained.append(stack)
                    if drop_def.get("starts_quest") or drop_def.get("starts_quest_id"):
                        self.combat_log.append("It looks important - open your bag and click it to read it.")
                else:
                    self.combat_log.append(
                        f"{enemy.name} dropped {drop_def['name']}, but your bags are full!")
                    self.loot_missed.append(drop_def['name'])
                    if self._windowed():
                        from world.loot_rules import left_loot_item, put_down
                        put_down(self.loot_left, left_loot_item(self.player, enemy.name, dict(
                            item_id=item_id, name=drop_def["name"], category=drop_def.get("category", "quest"), amount=drop_def.get("amount", 1) - (_held() - _had),
                            description=drop_def.get("description", ""), icon_id=drop_def.get("icon_id"), sell_price=drop_def.get("sell_price", 0),
                            rarity=drop_def.get("rarity"), starts_quest_id=drop_def.get("starts_quest") or drop_def.get("starts_quest_id"))))

        # THE DUNGEON ATLAS: a boss's drop counts once it has dropped, taken or not (Kyle: "Drops count when they drop
        # only"). Attributed by name: a boss's list in world/atlas.possible_drops holds only that boss's own items.
        try:
            from world import atlas as _atlas
            dropped = {getattr(x, "name", None) for x in self.loot_gained} | set(self.loot_missed)
            diff = "heroic" if _atlas._heroic(self) in (True, "mythic") else "normal"
            for enemy in self.enemies:
                if getattr(enemy, "is_boss", False) and not getattr(enemy, "is_summoned", False) \
                        and getattr(enemy, "_unmapped", None) is None:     # the Atlas is for where they live
                    if True:                       # every boss beaten, for the dungeon clears and hidden feats
                        side = [self.player] + list(getattr(self.party, "members", []) or [])
                        side = [m for m in side if m is not None]
                        flawless = all(m.is_alive() for m in side if hasattr(m, "is_alive"))
                        solo = len({id(m) for m in side}) == 1
                        whole = getattr(self, "_coop_side", None)
                        if whole:
                            # a co-op group fight paid in a friend's game: the whole fight's side counts, not only
                            # this game's characters (coop/fight.finish)
                            flawless = flawless and bool(whole.get("up"))
                            solo = solo and int(whole.get("n") or 2) <= 1
                        _atlas.record().note_killed(enemy.name, diff == "heroic", flawless, solo)
                        from world import challenges
                        challenges.note_boss(self.party, enemy.name)
                        if getattr(self, "mythic", False):          # a mythic kill counts as a heroic one, and as itself
                            _atlas.record().note_killed(enemy.name, "mythic", flawless, solo)
                        try:                       # and the clears that write the next chapter of a Storied thing
                            from world import storied as _storied
                            _storied.note_boss(self.player, enemy.name, diff == "heroic")
                        except Exception:                               # noqa: BLE001
                            pass
                        try:                       # the end of a speed run (world/speedruns.py)
                            from world import speedruns as _speed
                            line = _speed.on_boss_killed(enemy.name, "mythic" if getattr(self, "mythic", False) else diff == "heroic")
                            if line:
                                self.combat_log.append(line)
                        except Exception as exc:   # noqa: BLE001
                            print(f"speed runs: {exc}")
                    owner = _atlas.hoard_of(enemy.name) or enemy.name     # a shared hoard counts on its owner's page
                    for n in _atlas.possible_drops(owner, "mythic" if getattr(self, "mythic", False) else diff):
                        if n in dropped:
                            _atlas.on_drop(self, owner, n)
        except Exception:                                          # noqa: BLE001
            pass

        # Coin + vendor trash (entities/vendor_trash.py, data/items/vendor_trash.json). WoW logic: only humanoid-type
        # creatures carry coin (dungeon mobs pay 1.5x, bosses 4x); everything else drops vendor trash by style (hides,
        # claws, cores...) 30% of the time in the open world, 60% in caves/dungeons. Rolled once PER ENEMY, so group
        # pulls pay per mob. Coin goes to the party's shared purse (Party.copper, see entities/party.py CURRENCY).
        from entities.vendor_trash import roll_drops
        from entities.loot_item import add_loot_item
        # THE UNMAPPED pays in Fragments, gear and goods (world/unmapped/run.loot). Its enemies drop no vendor trash, and
        # their coin, cloth, meat, hides and parts roll at the hero's level, not theirs (Kyle, 18 Dec 2026: "so people
        # dont get to play as lvl 25 and kill "lvl 60" mobs dropping "lvl 60 cloth / vendor trash""). Their level is
        # held down for these rolls only and put back after them, below.
        _um_levels = {}
        for enemy in self.enemies:
            if getattr(enemy, "_unmapped", None) is not None:
                _um_levels[id(enemy)] = enemy.level
                enemy.level = min(int(enemy.level), int(getattr(self.player, "level", enemy.level) or enemy.level))
        #: a chain, a stolen hide, a drum: a fight put it up, and there's nothing on it to find
        real = [e for e in self.enemies if getattr(e, "_enc_role", None) != "short"]
        from world.loot_rules import left_loot_item, put_down, rules_of
        _rules = rules_of(self.player)
        leave_trash = ("rule" if not _rules["trash"] else "wait" if not _rules["auto"] else "") if self._windowed() else ""
        total_copper = 0
        trash_count = 0
        trash_value = 0
        for enemy in real:
            drop = roll_drops(enemy)
            if id(enemy) in _um_levels:
                drop = dict(drop, items=[])
            total_copper += drop["copper"]
            for it in drop["items"]:
                if leave_trash:                     # your own rule (world/loot_rules.py): it's on the ground if you change your mind
                    put_down(self.loot_left, left_loot_item(self.player, enemy.name, dict(
                        item_id=it["item_id"], name=it["name"], category="trash", amount=1, description=it["description"], icon_id=it["icon_id"], sell_price=it["price"]),
                        why=leave_trash))
                    continue
                fit = add_loot_item(self.player, it["item_id"], it["name"], category="trash", amount=1,
                                    description=it["description"], icon_id=it["icon_id"], sell_price=it["price"])
                if fit:
                    trash_count += 1
                    trash_value += it["price"]
                    self.trash_names.append((it["name"], it["price"]))
                    self.combat_log.append(f"{enemy.name} dropped: {it['name']}.")
                else:
                    self.combat_log.append(f"{enemy.name} dropped {it['name']}, but your bags are full!")
                    self.loot_missed.append(it['name'])
                    if self._windowed():
                        put_down(self.loot_left, left_loot_item(self.player, enemy.name, dict(
                            item_id=it["item_id"], name=it["name"], category="trash", amount=1, description=it["description"], icon_id=it["icon_id"], sell_price=it["price"])))
        # Cloth for Tailoring (entities/cloth_drops.py): humanoids only. Materials stack without a bag cap.
        try:
            from entities.cloth_drops import roll_cloth
            from world.gathering_manager import get_gathering_node_manager
            gm = get_gathering_node_manager()
            for enemy in real:
                for material_id, qty in roll_cloth(enemy):
                    mat = gm.make_material_instance(material_id)
                    if mat is None:
                        continue
                    mat.quantity = qty
                    self.player.add_material(mat)
                    # The victory panel reads loot_gained, not the log - see the note on
                    # the quest-drop path above. Materials were log-only, so every cloth,
                    # meat and leather drop was silent on the results screen.
                    self.loot_gained.append(mat)
                    self.combat_log.append(f"{enemy.name} dropped: {mat.name}{' x%d' % qty if qty > 1 else ''}.")
        except Exception as exc:  # cloth is a bonus; never let it break victory
            print(f"WARNING: cloth drop failed: {exc}")
        # Meat for Cooking (entities/meat_drops.py): beasts only, and deliberately NOT gated on a
        # profession - anyone can take the meat off a boar, and you need Cooking to do something with
        # it. A profession you cannot start because you were never allowed to pick up its inputs is a
        # profession nobody takes.
        try:
            from entities.meat_drops import roll_meat
            from world.gathering_manager import get_gathering_node_manager
            gm_meat = get_gathering_node_manager()
            for enemy in real:
                for material_id, qty in roll_meat(enemy):
                    mat = gm_meat.make_material_instance(material_id)
                    if mat is None:
                        continue
                    mat.quantity = qty
                    self.player.add_material(mat)
                    # The victory panel reads loot_gained, not the log - see the note on
                    # the quest-drop path above. Materials were log-only, so every cloth,
                    # meat and leather drop was silent on the results screen.
                    self.loot_gained.append(mat)
                    self.combat_log.append(
                        (f"You found a nest near {enemy.name}: " if material_id.startswith("egg_")
                         else f"You butchered {enemy.name}: ") + f"{mat.name}{' x%d' % qty if qty > 1 else ''}.")
        except Exception as exc:
            print(f"WARNING: meat drop failed: {exc}")

        # Crafting materials particular monsters drop (entities/mob_materials.py): a Harpy Plume off a harpy,
        # Sequoia Amber off a sap ooze. Like meat, not gated on a profession; bosses always drop theirs.
        try:
            from entities.mob_materials import roll_mob_materials
            from world.gathering_manager import get_gathering_node_manager
            gm_mob = get_gathering_node_manager()
            for enemy in real:
                for material_id, qty in roll_mob_materials(enemy):
                    mat = gm_mob.make_material_instance(material_id)
                    if mat is None:
                        continue
                    mat.quantity = qty
                    self.player.add_material(mat)
                    self.loot_gained.append(mat)
                    self.combat_log.append(f"{enemy.name} dropped: {mat.name}{' x%d' % qty if qty > 1 else ''}.")
        except Exception as exc:
            print(f"WARNING: creature material drop failed: {exc}")

        # Leather for Leatherworking (entities/skinning_drops.py): beasts only, Skinning gated.
        try:
            from entities.skinning_drops import roll_leather
            from world.gathering_manager import get_gathering_node_manager, TIER_SKILL_CAPS
            gm = get_gathering_node_manager()
            from entities.skinning_drops import skill_to_skin, SKINNABLE, classify as _skin_class
            from world.party_trades import gathering, name as _who
            for enemy in real:
                _need = skill_to_skin(getattr(enemy, "level", 1))
                _skinner = gathering(self.player, self.party, "skinning", _need, lambda m: m.profession_skills.get("skinning", 0) < m.profession_cap("skinning"))
                _by = _who(_skinner, self.player)
                if (_skinner.knows_profession("skinning") and _skin_class(getattr(enemy, "name", ""))[0] in SKINNABLE
                        and _skinner.profession_skills.get("skinning", 0) < _need):
                    self.combat_log.append(f"Requires Skinning ({_need}) to skin {enemy.name}.")
                    continue
                for material_id, qty in roll_leather(enemy, player=_skinner):
                    mat = gm.make_material_instance(material_id)
                    if mat is None:
                        continue
                    mat.quantity = qty
                    _skinner.add_material(mat)
                    # The victory panel reads loot_gained, not the log - see the note on
                    # the quest-drop path above. Materials were log-only, so every cloth,
                    # meat and leather drop was silent on the results screen.
                    self.loot_gained.append(mat)
                    self.combat_log.append(f"{_by or 'You'} skinned {enemy.name}: {mat.name}{' x%d' % qty if qty > 1 else ''}.")
                    # a strange hide now and then (world/harvest_finds.py), by the beast's level
                    try:
                        from world import harvest_finds as HF
                        for line in HF.on_gather(_skinner, "skinning", level=getattr(enemy, "level", None)):
                            self.combat_log.append(line)
                        self.loot_gained.extend(HF.LAST_ITEMS)
                    except Exception as exc:
                        print(f"WARNING: harvest finds failed: {exc}")

                    # Skinning skill-up. This was missing entirely: leather was
                    # handed over but the skill never moved, so Skinning would
                    # have sat at 0 forever and never tiered up - the one
                    # gathering profession that didn't progress. Same shape as
                    # the node-gathering path in overworld_screen._gather:
                    # roll against the material's own orange/yellow/green/grey
                    # skill_range, then award 1 point capped to the material's
                    # tier, and say so rather than leaving it silent.
                    current = _skinner.profession_skills.get("skinning", 0)
                    if not gm.roll_skill_up(material_id, current):
                        continue
                    if current >= _skinner.profession_cap("skinning"):
                        self.combat_log.append(
                            f"{_by + chr(39) + 's ' if _by else ''}Skinning is at its cap. See {'a' if _by else 'your'} trainer to go further.")
                    else:
                        _skinner.gain_profession_skill(
                            "skinning", 1, cap=TIER_SKILL_CAPS.get(mat.tier))
                        self.combat_log.append(f"{_by + chr(39) + 's ' if _by else ''}Skinning skill up!")
        except Exception as exc:  # skinning is a bonus; never let it break victory
            print(f"WARNING: skinning drop failed: {exc}")
        for enemy in self.enemies:                 # the Unmapped's enemies get their own level back
            if id(enemy) in _um_levels:
                enemy.level = _um_levels[id(enemy)]
        self._sort_the_loot()
        self.trash_gained = trash_count
        self.trash_value = trash_value
        total_copper = int(round(total_copper * self.coin_find_multiplier()))
        self.copper_earned = total_copper
        if total_copper > 0:
            self.party.add_currency(total_copper)
            self.combat_log.append(f"Looted: {self.party.get_currency_string()}")

    # ---------------------------------------------------------------------------------------
    # Seeing what the enemy will do. A monster's choice is a fixed priority list over its own
    # state (Monster.choose_action rolls nothing), so asking it early gives the true answer
    # unless the fight changes before its turn - which is exactly what foresight is for.
    # ---------------------------------------------------------------------------------------
    def intent_of(self, enemy):
        """Name of what this enemy will do on its next turn, or None."""
        try:
            from combat.windup import winding
            from combat.boss_tricks import bracing_on
            held = winding(enemy)
            if held:
                return f"{held} on the whole party (gathering it: interrupt it!)"
            braced = bracing_on(enemy)
            if braced is not None:
                return f"a crushing blow on {braced.name} (brace for it!)"
            if getattr(enemy, "is_stunned", False):
                return "nothing (stunned)"
            target = self.default_target_for(enemy, commit=False)
            if target is None:
                return None
            chosen = enemy.choose_action(target)
            name = getattr(chosen, "name", None)
            if not name:
                return None
            if getattr(chosen, "is_aoe", False):
                return f"{name} on the whole party"
            return f"{name} on {target.name}"
        except Exception:
            return None

    def revealed_intents(self):
        """{enemy: text} for every living enemy whose next action the party can see now."""
        def flags(who):
            return [getattr(e, "reveals_intent", "") for e in (getattr(who, "active_effects", None) or [])
                    if getattr(e, "reveals_intent", "")]
        enemies = self.living_enemies()
        seen = set()
        party = [f for a in self.living_allies() for f in flags(a)]
        if "all" in party:
            seen.update(enemies)
        elif "strongest" in party and enemies:
            seen.add(max(enemies, key=lambda e: (bool(getattr(e, "is_boss", False)),
                                                 getattr(e, "attack_power", 0), getattr(e, "level", 0))))
        marked = [e for e in enemies if flags(e)]
        if marked and all("strongest" in flags(e) for e in marked):
            marked = [max(marked, key=lambda e: (bool(getattr(e, "is_boss", False)),
                                                 getattr(e, "attack_power", 0), getattr(e, "level", 0)))]
        seen.update(marked)
        # a wind-up is announced out loud: everyone sees it coming
        from combat.windup import winding
        from combat.boss_tricks import bracing_on
        seen.update(e for e in enemies if winding(e) or bracing_on(e) is not None)
        out = {}
        for e in enemies:
            if e in seen:
                text = self.intent_of(e)
                if text:
                    out[e] = text
        return out

    def announce_intents(self):
        """Log what the party can foresee, once per change - called as an ally's turn starts."""
        told = getattr(self, "_intents_told", None)
        if told is None:
            told = self._intents_told = {}
        for enemy, text in self.revealed_intents().items():
            if told.get(id(enemy)) != text:
                told[id(enemy)] = text
                self.combat_log.append(f"Foreseen: {enemy.name} will use {text}.")

    def queue_delayed(self, caster, ability, target, party):
        """Hold an ability until `delayed.turns` of the caster's own turns have ended."""
        self._delayed.append({"caster": caster, "ability": ability, "target": target, "party": party,
                              "turns": int((ability.delayed or {}).get("turns", 1)) + 1,
                              "snapshot": getattr(caster, "_damage_tally", 0)})

    def _land_delayed(self, actor):
        """At the end of `actor`'s turn, count their held abilities down and land any that are due."""
        for held in list(self._delayed):
            if held["caster"] is not actor:
                continue
            held["turns"] -= 1
            if held["turns"] > 0:
                continue
            self._delayed.remove(held)
            if not actor.is_alive():
                continue
            try:
                msg = held["ability"].fire_delayed(actor, held["target"], held["party"], self, held["snapshot"])
            except Exception as exc:
                msg = f"{actor.name}'s {held['ability'].name} fails to land ({exc})."
            self.combat_log.append(msg)
            self._generate_threat_from_ability(actor, held["ability"])

    def coin_find_multiplier(self):
        """gold_find_pct (Silas reads a dock): the best one in the party counts, not the sum."""
        find = max([m.get_talent_effect("gold_find_pct", 0.0) or 0.0
                    for m in self.party.members if hasattr(m, "get_talent_effect")] or [0.0])
        purse = 0.0
        if any(type(s).__name__ == "UnmappedRule" for s in getattr(self, "_encounters", []) or []):
            from combat.encounters.unmapped import UnmappedRule
            rule = next(s for s in self._encounters if isinstance(s, UnmappedRule))
            purse = rule.L("fat_purse") / 100                       # Fat Purse (the Unmapped)
        return (1.0 + max(0.0, find)) * (1.0 + purse)

    def _format_level_gains(self):
        """Turn the player's aggregated level-up gains into combat log lines."""
        gains = getattr(self.player, "last_level_gains", None) or {}
        lines = []

        stat_labels = [
            ("strength", "STR"), ("stamina", "STA"), ("intellect", "INT"),
            ("spirit", "SPI"), ("agility", "AGI"),
        ]
        stat_parts = [f"+{gains[key]} {label}"
                      for key, label in stat_labels if gains.get(key, 0) > 0]
        if stat_parts:
            lines.append("  " + "  ".join(stat_parts))

        pool_parts = []
        if gains.get("health", 0) > 0:
            pool_parts.append(f"+{gains['health']} HP")
        if gains.get("mana", 0) > 0:
            pool_parts.append(f"+{gains['mana']} Mana")
        if pool_parts:
            lines.append("  " + "  ".join(pool_parts))

        if gains.get("talent_points", 0) > 0:
            points = gains["talent_points"]
            lines.append(f"  +{points} talent point{'s' if points != 1 else ''}!")

        # Class training: new abilities / ranks are bought from a trainer of your class (any town)
        try:
            from world import training_manager
            waiting = len(training_manager.offers(self.player))
        except Exception:
            waiting = 0
        if waiting:
            lines.append(f"  {waiting} new skill{'s' if waiting != 1 else ''} to learn - visit your class trainer!")

        return lines

    def _calculate_exp_reward(self, enemy=None):
        """
        Calculate XP from enemy, scaled by monster level, with bonuses for:
          - Difficulty band vs the PARTY AVERAGE level, WoW con-colour style
            (combat/difficulty.py) - grey enemies pay nothing at all
          - Boss/elite creatures (is_boss flag, set by CreatureManager)
          - Cave/subzone encounters (location_type tag, set by CreatureManager) -
            NOTE: currently only ever fires for "open_zone" in practice, since
            cave/subzone tilemap traversal isn't built yet. The multiplier is
            wired in now so it activates automatically once that traversal
            exists, without needing to touch this method again.
        """
        from combat.difficulty import kill_xp_multiplier, party_average_level

        enemy = enemy or self.enemy
        # A summoned add pays no XP - see summon_enemies. Killing the help a
        # boss keeps calling should cost the party time and resources, not
        # reward them for letting the fight run long.
        if getattr(enemy, "is_summoned", False):
            return 0
        base_exp = enemy.get_exp_reward()

        # WoW con colours, against the PARTY AVERAGE rather than the player's
        # own level (Kyle, 4 Nov: "this should be based on the average party
        # level to simplify stuff"). A grey enemy returns 0.0 here and the whole
        # reward collapses to nothing, which is the point of the system.
        #
        # This REPLACES the old hand-rolled +-5 breakpoints rather than sitting
        # beside them. That block and world/quest.py's copy of it were written
        # to mirror each other by hand and each said so in its docstring - two
        # statements of one rule, which is the shape most of this project's
        # bugs have taken. Both now call combat/difficulty.py.
        party_level = party_average_level(self.party, fallback=self.player.level)
        multiplier = kill_xp_multiplier(enemy.level, party_level)
        if multiplier <= 0.0:
            return 0  # grey: no XP, and no boss/cave bonus on top of nothing
        reward = base_exp * multiplier

        # Boss/elite bonus - a beefed-up cave/subzone boss should feel like a
        # real event, not just "a slightly tankier trash mob"
        if getattr(enemy, "is_boss", False):
            reward = int(reward * 1.75)

        # Dungeon/cave bonus - see docstring note above on current activation status
        location_type = getattr(enemy, "location_type", "open_zone")
        if location_type == "cave":
            reward = int(reward * 1.5)
        elif location_type == "subzone":
            reward = int(reward * 1.2)

        # Global kill-XP rate, applied LAST so it scales the finished reward -
        # level difference, boss bonus and location bonus all included. Putting
        # it on base_exp instead would have let the 1.75x boss and 1.5x cave
        # multipliers claw part of the reduction back.
        from config import KILL_EXP_MULTIPLIER
        from world.xp_rate import current as player_xp_rate     # the player's own 0.5x-3x (Kyle, 18 Nov 2026)
        from world import world_buff                            # this week's (Kyle, 27 Dec 2026)
        return max(1, int(reward * KILL_EXP_MULTIPLIER * player_xp_rate() * world_buff.times(world_buff.where(enemy))))
    
    def get_recent_log(self, count=5):
        """Get last N log entries."""
        return self.combat_log[-count:]
    
    def get_player_abilities(self):
        """Get all player abilities for hotbar display."""
        return self.player.ability_book.get_all_abilities()
