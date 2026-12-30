"""
Party system. The player plus up to four recruited companions.

Design (per Kyle's direction):
  - **Max 5 in the active party**, player included, matching WoW's 5-man.
  - Companions are full `Character` objects - they gear up, level up, and use
    the exact same ability/resource/talent systems the player does. There is
    deliberately no parallel "companion" class to maintain.
  - The player controls every party member in combat, FF-style. There is NO
    companion AI: each member takes their own turn on the shared turn meter
    and the player chooses the action.
  - Companions are **spec-locked** - class and spec are fixed at recruitment
    and are their identity ("loved healing on Earth, now a Resto Druid").
    They still earn talent points, but spend them in their one tree. This
    also expresses the Players-vs-Natives lore: the player is malleable,
    everyone else has settled into who they are.
  - Recruits beyond the active five sit on the **bench**, which holds TWO
    (MAX_BENCH). Benched members gain reduced XP (BENCH_XP_RATIO) so they fall
    behind but never become unusable dead weight.

ROWS
Rows are **soft**: every ability stays usable from either row, and position
only applies damage modifiers. Back row takes less melee/physical damage and
more ranged/spell damage; front row is the reverse. This gives positioning
real weight without the fiddly "you can't reach from there" rules that make
strict-row systems annoying in a game where you control everyone.
"""

FRONT_ROW = "front"
BACK_ROW = "back"

#: Hard cap on the active party, player included.
MAX_PARTY_SIZE = 5

#: Hard cap on the bench (Kyle, 16 Nov 2026: "I want a hard cap of TWO benched characters", after a save with nine
#: on it). A full party and a full bench take nobody else: dismiss someone first. A save from before the cap keeps
#: everyone it had, and takes no one new until the bench is back under two.
MAX_BENCH = 4

#: Share of XP a benched (recruited but not active) member earns.
BENCH_XP_RATIO = 0.5

#: A ROW IS A POSITION, NOT A MULTIPLIER. Kyle, 6 Nov: "We can remove the
#: things from front/back from our guys. The armor and resistances are baked
#: into the classes."
#:
#: This used to hold front 1.15 physical / 0.95 magic and back 0.70 / 1.05,
#: written when rows were soft and a back-row character could still be
#: reached by anything. combat/rows.py made rows a hard reach gate - melee
#: cannot touch the back row at all while the front row stands - so the 0.70
#: was protecting a character who was already unreachable, on top of the
#: lighter armour their class already gives them. It paid twice for one
#: decision.
#:
#: Kept as an empty mapping rather than deleted so row_damage_multiplier
#: keeps its shape for any caller that still asks.
ROW_DAMAGE_MODIFIERS = {}

#: Which row a class defaults to when recruited or created. Melee and tanks
#: hold the line; casters and ranged sit behind it. The player can move
#: anyone afterwards - this is only the sensible starting arrangement.
DEFAULT_ROW_BY_CLASS = {
    "Warrior": FRONT_ROW,
    "Paladin": FRONT_ROW,
    "Rogue": FRONT_ROW,
    "Druid": FRONT_ROW,
    "Shaman": FRONT_ROW,
    "Hunter": BACK_ROW,
    "Priest": BACK_ROW,
    "Mage": BACK_ROW,
    "Warlock": BACK_ROW,
    "Stormbringer": BACK_ROW,
    "Tinker": BACK_ROW,
    # Venomancer's default row is a compromise across 4 very different specs
    # (Fortitude=tank/front, Stalking=melee/front, Venom+Vizier=caster/back) -
    # front row picked since melee/tank specs benefit more from a wrong
    # DEFAULT than casters do (a caster in front just takes more damage; a
    # tank/melee character stuck in back can't do its job at all). Player
    # can always move a Venomancer to back row for Venom/Vizier specs.
    "Venomancer": FRONT_ROW,
    "Primalist": FRONT_ROW,
    # Runemaster's default row is a compromise across 3 specs: Engravement
    # and Riftblade are melee (2 of 3), Glyphic is ranged caster (1 of 3) -
    # front row picked since it's the majority case and matches Venomancer's
    # same logic (a caster in front just takes more damage; a melee
    # character stuck in back can't function at all).
    "Runemaster": FRONT_ROW,
    # Cultist's default row is a compromise across 4 specs: Godblade and
    # Dreadnought are melee/tank (2 of 4), Corruption is ranged caster,
    # Heretic is healer - front row picked since the melee/tank majority
    # benefits more from a wrong default than the ranged/healer specs do.
    "Cultist": FRONT_ROW,
    # Starcaller's default row is a compromise across 4 specs: Moon Guard
    # (tank) and Warden (melee) are front-line (2 of 4), Sentinel (ranged)
    # and Moon Priest (healer) are back-line - front row picked as the
    # majority-melee default, matching the same logic used for every other
    # mixed-role CoA class this session.
    "Starcaller": FRONT_ROW,
    # Sun Cleric's default row is a compromise across 4 specs: Valkyrie
    # (melee) and Seraphim (tank) are front-line (2 of 4), Piety (ranged)
    # and Blessings (healer) are back-line - front row picked as the
    # majority default, matching every other mixed-role CoA class tonight.
    "Sun Cleric": FRONT_ROW,
    # Guardian needs no compromise, unlike every mixed-role CoA class above:
    # all three specs fight in melee with a shield. Vanguard tanks,
    # Gladiator is melee DPS, and Inspiration is a support that CoA
    # describes as "literally standing in melee with a shield and a
    # block-rating stat".
    "Guardian": FRONT_ROW,
    # two of the Legionnaire's three specs fight in front. A Cataclysm's a throw away from anybody, in either row
    "Legionnaire": FRONT_ROW,
}


def default_row_for(char_class):
    """Starting row for a class (front for melee, back for casters/ranged)."""
    # Keyed by display name ("Sun Cleric") while char_class is the id ("sun_cleric"), so a
    # plain .get() missed for EVERY class and silently put the whole roster in the front row -
    # the back-row casters included. Same family as the spellbook-tab and class-icon bugs; see
    # core/class_names.py.
    from core.class_names import lookup
    return lookup(DEFAULT_ROW_BY_CLASS, char_class, FRONT_ROW)


def row_damage_multiplier(row, damage_type="physical"):
    """Incoming-damage multiplier for a combatant standing in `row`."""
    if damage_type not in ("physical", "magic"):
        damage_type = "physical"
    return ROW_DAMAGE_MODIFIERS.get((row, damage_type), 1.0)


class Party:
    """
    The player's active party and bench.

    `members` is the active party in turn-display order, ALWAYS containing the
    player at index 0. `bench` holds recruited-but-inactive companions.
    """

    def __init__(self, player):
        self.player = player
        self.members = [player]
        self.bench = []
        if not getattr(player, "row", None):
            player.row = default_row_for(player.char_class)

        # Shared party purse (per Kyle's "shared money in party when
        # selling" direction). Currency used to live on Character.copper,
        # which worked by accident since only the player ever spent/earned
        # it - now that gear/consumables are per-character (each companion
        # is their "own real person" with their own stuff), money is the
        # one thing that stays pooled: the party splits a shared wallet,
        # not everyone's individual belongings. See add_currency/
        # remove_currency/get_currency_string below - these replace the
        # identically-named Character methods, which are now removed.
        self.copper = 0
        # Shared overflow storage, for the same reason the purse is shared - see entities/bank.py.
        # the player's own experience rate, 0.5x to 3x (world/xp_rate.py)
        self.xp_rate = 1.0
        self.prestige_xp = True          # the experience prestiges give, which can be switched off (world/prestige.quicker)
        self.buff_week = None            # the last week they were told about (world/world_buff.py)
        # the player's own monster health and damage per kind of place (world/player_difficulty.py)
        from world.player_difficulty import fresh as _fresh_difficulty
        self.difficulty = _fresh_difficulty()
        try:
            from world.xp_rate import bind
            bind(self)
            from world.player_difficulty import bind as _bind_difficulty
            _bind_difficulty(self)
        except Exception:
            pass
        # the Collection's heirlooms: the leader's count for the whole party (world/collection.py)
        try:
            from world.collection import set_leader
            set_leader(player)
        except Exception:
            pass
        from entities.bank import Bank
        self.bank = Bank()
        try:
            from world.collection import apply_bank_bonus     # the Collection's Tome of the Deep Vault
            apply_bank_bonus(self.bank)
        except Exception:
            pass
        # The auction house and the mail (world/market/market.py, world/mail.py). Made on first use by
        # world.market.market.market_of, so a party that never visits a mailbox carries nothing.
        self.mail = None
        self.market = None
        #: today's sold-out marks at each shop (world/shops.py)
        self.shops = {}

    # ------------------------------------------------------------------
    # Roster management
    # ------------------------------------------------------------------

    def is_full(self):
        return len(self.members) >= MAX_PARTY_SIZE

    def bench_full(self):
        return len(self.bench) >= MAX_BENCH

    def has_room(self):
        """Can anyone else join, active or benched?"""
        return not self.is_full() or not self.bench_full()

    def all_recruits(self):
        """Every companion the player owns, active or benched (not the player)."""
        return [m for m in self.members if m is not self.player] + list(self.bench)

    def add_member(self, character):
        """
        Add a recruit. Goes into the active party if there's room, otherwise
        onto the bench. Returns the string "active" or "bench", or None when the
        party and the bench are both full (nobody joins).
        """
        if not getattr(character, "row", None):
            character.row = default_row_for(character.char_class)

        from world.pockets import share
        if self.is_full():
            if self.bench_full():
                return None
            self.bench.append(character)
            share(character, self.player)
            return "bench"
        self.members.append(character)
        share(character, self.player)                       # what they've brought to eat and drink is everybody's
        return "active"

    def move_member(self, character, step):
        """Move an active companion up (step -1) or down (+1) the party list; the player stays first. Group fights in
        co-op bring your companions from the top of this list (coop/fight.allot; Kyle, 19 Dec 2026: "We should be
        able to PICK who we bring, like reorder it"). Returns True if it moved."""
        if character is self.player or character not in self.members:
            return False
        i = self.members.index(character)
        j = i + int(step)
        if j < 1 or j >= len(self.members):
            return False
        self.members[i], self.members[j] = self.members[j], self.members[i]
        return True

    def remove_member(self, character):
        """Remove a companion entirely. The player can never be removed."""
        if character is self.player:
            return False
        if character in self.members:
            self.members.remove(character)
            return True
        if character in self.bench:
            self.bench.remove(character)
            return True
        return False

    def bench_member(self, character):
        """Move an active companion to the bench."""
        if character is self.player or character not in self.members or self.bench_full():
            return False
        self.members.remove(character)
        self.bench.append(character)
        return True

    def activate_member(self, character):
        """Move a benched companion into the active party if there's room."""
        if character not in self.bench or self.is_full():
            return False
        self.bench.remove(character)
        self.members.append(character)
        return True

    def join_guest(self, guest):
        """Somebody who's in one fight with you and isn't one of yours: the man in the bed (combat/encounters/trials.py). guest_leaves puts the party back as it was."""
        self._trial_home = list(self.members)
        self.members.append(guest)

    def guest_leaves(self):
        home, self._trial_home = getattr(self, "_trial_home", None), None
        if home is not None:
            self.members[:] = home

    def set_row(self, character, row):
        """Move a member between front and back row."""
        if row not in (FRONT_ROW, BACK_ROW):
            return False
        character.row = row
        return True

    # ------------------------------------------------------------------
    # Combat helpers
    # ------------------------------------------------------------------

    def living_members(self):
        return [m for m in self.members if m.is_alive()]

    def is_wiped(self):
        """True when every active member is down - this is a party defeat."""
        return not self.living_members()

    def front_line(self):
        return [m for m in self.members if getattr(m, "row", FRONT_ROW) == FRONT_ROW]

    def back_line(self):
        return [m for m in self.members if getattr(m, "row", FRONT_ROW) == BACK_ROW]

    #: What a wipe costs: this share of each member's progress through their current level.
    WIPE_XP_LOSS = 0.15

    def fallen_members(self):
        return [m for m in self.members if not m.is_alive()]

    def wipe_penalty(self):
        """The whole group is down. Everyone loses WIPE_XP_LOSS of their experience and gets
        back up. Returns [(member, xp_lost), ...].

        Kyle, 12 Nov 2026: "When people all die the entire group loses 15% of their EXP."
        `experience` is progress through the CURRENT level, so nobody loses a level over it -
        the bar slides back and that is all.
        """
        out = []
        for member in self.members:
            lost = int(round(max(0, getattr(member, "experience", 0)) * self.WIPE_XP_LOSS))
            member.experience = max(0, getattr(member, "experience", 0) - lost)
            member.current_health = member.health
            if hasattr(member, "current_mana"):
                member.current_mana = getattr(member, "mana", 0)
            if hasattr(member, "current_rage"):
                member.current_rage = 0
            if hasattr(member, "current_energy"):
                member.current_energy = 100
            out.append((member, lost))
        return out

    def revive_at_inn(self):
        """An innkeeper raises everyone who is down, at full health and mana, for nothing.
        Returns the members raised. The way back for a party whose only healer is the one on
        the floor - and for any party too low level to own a res at all."""
        raised = []
        for member in list(self.members) + list(getattr(self, "bench", []) or []):
            if member.is_alive():
                continue
            member.current_health = member.health
            if hasattr(member, "current_mana"):
                member.current_mana = getattr(member, "mana", 0)
            raised.append(member)
        return raised

    def rest_at_inn(self, extra=()):
        """A night at the inn: everyone standing (party, bench, and anyone in extra, the leader) wakes at full health,
        mana and energy. Kyle, 5 Dec 2026: "options to rest at inn for fast recovery". Returns how many needed it."""
        rested = 0
        for member in list(extra) + list(self.members) + list(getattr(self, "bench", []) or []):
            if member is None or not member.is_alive():
                continue
            from world.storied_uses import refill
            filled = refill(member)                       # Storied flasks and horns get their charges back
            before = (-1 if filled else member.current_health, getattr(member, "current_mana", 0))
            member.current_health = member.health
            if hasattr(member, "current_mana"):
                member.current_mana = getattr(member, "mana", 0)
            if hasattr(member, "current_energy") and hasattr(member, "max_energy"):
                member.current_energy = member.max_energy
            if before != (member.current_health, getattr(member, "current_mana", 0)):
                rested += 1
        return rested

    def restore_after_combat(self):
        """
        Strip everything that belonged to the fight off everyone once it ends - see
        StatusEffectMixin.clear_combat_effects for what goes and what stays. Long buffs on a
        real-time clock (Fortitude, Might, Mark of the Wild) are deliberately left running.

        Bench included: a member swapped out mid-dungeon must not carry a boss's debuff on the
        bench. And stats are recalculated, because the effects removed here now include ones
        with stat_mods - without it a cleared debuff's penalty would stay baked into the sheet.
        """
        for member in list(self.members) + list(getattr(self, "bench", []) or []):
            if hasattr(member, "clear_combat_effects"):
                member.clear_combat_effects()
                if hasattr(member, "_recalculate_derived_stats"):
                    member._recalculate_derived_stats()
            # A PET SUMMONED FOR A TIME LEAVES WITH THE FIGHT (Kyle, 23 Nov 2026: "diego's clockwork beetle is
            # permanant...which is wrong"). A summon with a lifespan (Diego's beetle: 5 turns) only ever ran out on
            # its own turns, so a fight that ended first left it following the party for good.
            if hasattr(member, "release_temporary_pets"):
                member.release_temporary_pets()
            # LOW TIDE BETWEEN FIGHTS (Kyle, 20 Dec 2026: "Upon exiting battle we revert to low tide (0/5)")
            from combat.tide import reset as _reset_tide
            _reset_tide(member)
            from combat.force import reset as _reset_force
            _reset_force(member)

    # ------------------------------------------------------------------
    # Progression
    # ------------------------------------------------------------------

    def award_experience(self, amount, kill=False, source=None, quest=None):
        """
        Give XP to the whole roster. Active members earn full value; benched
        members earn BENCH_XP_RATIO of it so they trail without rotting.

        Returns [(member, levels_gained), ...] for members who levelled, so
        the combat log can announce them.
        """
        from world import challenges                                # some climbs only learn from quests, or fights, or making things
        amount = challenges.xp(self, amount, source or ("kill" if kill else "other"), quest)
        if amount <= 0:
            return []
        levelled = []
        for member in self.members:
            # THE DEAD LEARN NOTHING. Kyle, 12 Nov 2026: "IF one character is alive after a
            # win, only that character gets exp for the kill." It also keeps a level-up's
            # full heal from being a free resurrection.
            if not member.is_alive():
                continue
            bonus = 0
            if kill:
                # RESTED (world/town/house.py): a night in your own bed doubles kill exp until the rest runs out
                from world.town.house import spend_rested
                bonus = spend_rested(member, amount)
            earned = amount + bonus
            if kill and getattr(member, "prestige_level", 0) and getattr(member, "recruit_id", None):
                from config import get_exp_needed_for_level
                from world.prestige import KILL_CAP               # beginning again is a climb, not a carry (world/prestige.py)
                earned = min(earned, int(get_exp_needed_for_level(member.level) * KILL_CAP))
            gained = member.gain_experience(earned)
            if gained:
                levelled.append((member, gained))

        bench_amount = int(amount * BENCH_XP_RATIO)
        if bench_amount > 0:
            for member in self.bench:
                if not member.is_alive():
                    continue
                gained = member.gain_experience(bench_amount)
                if gained:
                    levelled.append((member, gained))
        return levelled

    # ------------------------------------------------------------------
    # Shared currency
    # ------------------------------------------------------------------

    def add_currency(self, amount_copper):
        """Add copper to the party's shared purse."""
        self.copper += amount_copper
        return True

    def remove_currency(self, amount_copper):
        """Spend copper from the shared purse. Returns True if successful."""
        if self.copper >= amount_copper:
            self.copper -= amount_copper
            return True
        return False

    def get_currency_string(self):
        """'45g 30s 75c' - full width on purpose, so the HUD purse does not twitch as you spend."""
        from entities.coins import coins
        return coins(self.copper, full=True)

    # ------------------------------------------------------------------
    # Serialization
    # ------------------------------------------------------------------

    def to_dict(self):
        """
        Serialize companions only. The player is saved separately by
        SaveSystem and re-attached on load, so they're never stored twice.
        Currency IS stored here (not on the player) - it's the party's
        shared purse, not the player's personal money. Old saves (pre-purse)
        have no "copper" key at all; from_dict below migrates their
        player.copper into the new shared purse rather than losing it.
        """
        # A CO-OP GROUP FIGHT (coop/fight.py) puts friends' characters in `members` while it runs and keeps the
        # party's own list in _coop_home: a save in the middle of one saves the party's own people, never a friend's.
        members = getattr(self, "_coop_home", None) or getattr(self, "_trial_home", None) or self.members
        return {
            "members": [m.to_dict() for m in members if m is not self.player and not getattr(m, "_coop_owner", None) and not getattr(m, "_trial_guest", False)],
            "bench": [m.to_dict() for m in self.bench],
            "rows": {m.name: getattr(m, "row", FRONT_ROW)
                     for m in [self.player] + self.all_recruits()},
            "copper": self.copper,
            "xp_rate": self.xp_rate,
            "prestige_xp": self.prestige_xp,
            "buff_week": self.buff_week,
            "difficulty": self.difficulty,
            "challenges": getattr(self, "challenges", None) or {},
            "bank": self.bank.to_dict(),
            "mail": self.mail.to_dict() if self.mail is not None else None,
            "market": self.market.to_dict() if self.market is not None else None,
            "shops": self._shops_for_save(),
        }

    def _shops_for_save(self):
        """What today's shops have sold you (world/shops.py), yesterday's dropped."""
        from world.shops import tidy
        return tidy(self)

    @classmethod
    def from_dict(cls, data, player):
        from entities.character import Character

        party = cls(player)
        from world.xp_rate import RATES, DEFAULT
        party.xp_rate = data.get("xp_rate", DEFAULT) if data.get("xp_rate", DEFAULT) in RATES else DEFAULT
        party.prestige_xp, party.buff_week = bool(data.get("prestige_xp", True)), data.get("buff_week")
        from world.player_difficulty import clean as _clean_difficulty
        party.difficulty = _clean_difficulty(data.get("difficulty"))
        party.challenges = dict(data.get("challenges") or {})
        for entry in data.get("members", []):
            party.members.append(Character.from_dict(entry))
        from world.pockets import share
        for m in party.members[1:]:
            share(m, player)
        # a potion on a recruit's bar may be one of the hero's (Character.relink_bars)
        for m in [player] + list(party.members):
            if hasattr(m, "relink_bars"):
                m.relink_bars([getattr(m, "consumables", None), getattr(player, "consumables", None)], final=True)
        for entry in data.get("bench", []):
            party.bench.append(Character.from_dict(entry))
            share(party.bench[-1], player)

        # A save written before the bank existed simply has no "bank" key and gets a fresh empty one
        # with its single free tab - there is no migration to write.
        if "bank" in data:
            from entities.bank import Bank
            party.bank = Bank.from_dict(data["bank"])
        try:
            from world.collection import apply_bank_bonus     # the Collection's Tome of the Deep Vault
            apply_bank_bonus(party.bank)
        except Exception:
            pass

        # Saves from before the auction house have neither; they're made on first use.
        if data.get("mail"):
            from world.mail import Mailbox
            party.mail = Mailbox.from_dict(data["mail"])
        if data.get("market"):
            from world.market.market import Market
            party.market = Market.from_dict(data["market"])
        party.shops = {k: {"day": int(v.get("day", 0)), "sold": dict(v.get("sold") or {})}
                       for k, v in (data.get("shops") or {}).items()}

        if "copper" in data:
            party.copper = data["copper"]
        else:
            # Pre-shared-purse save (currency used to live on
            # Character.copper). Migrate whatever the player was carrying
            # into the new shared purse instead of it just vanishing on
            # first load after this change. Companions never had their own
            # copper under the old model (only the player ever spent/
            # earned it), so there's nothing to collect from them.
            party.copper = getattr(player, "copper", 0)

        # Row now round-trips on the Character itself (save v6). The
        # name-keyed `rows` map is only consulted for v5 saves, where it was
        # the sole record - and it breaks if two members share a name, which
        # is exactly why the authoritative copy moved onto the Character.
        rows = data.get("rows", {})
        for member in [player] + party.all_recruits():
            if not getattr(member, "row", None):
                member.row = rows.get(
                    member.name, default_row_for(member.char_class))
        return party
