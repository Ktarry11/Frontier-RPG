"""
Consumable class - potions, elixirs, food buffs, etc.
Separate from Item (gear) to keep types clean and independent.
"""


#: How long a cooked meal leaves you well fed.
WELL_FED_SECONDS = 1800

#: Stat keys that do not read well title-cased ("Hp5", "Healing Power").
BONUS_LABELS = {"retaliation": "% Retaliation Damage", "hp5": "Health per turn", "mp5": "Mana per turn", 
                "crit_chance_physical": "% Physical Crit", "crit_chance_spell": "% Spell Crit",
                "dodge": "% Dodge", "haste": "% Haste"}


def bonus_text(stat_bonuses):
    """'+3 Stamina, +2 Health per turn' - one wording for the log, the bag and the recipe list."""
    from entities.power_scale import RATING_KEYS, item_stat_label
    parts = []
    for key, value in (stat_bonuses or {}).items():
        if key in RATING_KEYS:
            # an elixir's crit or dodge is a rating, like gear's (entities/power_scale.py)
            parts.append(f"+{value:g} {item_stat_label(key)}")
            continue
        label = BONUS_LABELS.get(key, key.replace("_", " ").title())
        parts.append(f"+{value}{label}" if label.startswith("%") else f"+{value} {label}")
    return ", ".join(parts)


#: A POTION'S SIZE (Kyle, 16 Nov 2026: "maybe lets not heal this much HP and mana lmao"). It used to be its base x
#: (1 + the drinker's level x a multiplier) x the world curve, so a Supreme Healing Potion restored 327,045 health to
#: a level-55 character with about 1,600. Now, as in WoW, a potion restores a fixed amount set by ITS level: a share of
#: a typical health or mana bar at that level (a warrior's health and a mage's mana before gear, measured that day),
#: and the better potions of a level (Sansam, Dreamfoil) a little more.
HP_AT = ((1, 212), (5, 236), (10, 317), (18, 500), (25, 684), (33, 859), (40, 1044), (48, 1304), (55, 1596), (60, 1869))
MP_AT = ((1, 436), (10, 693), (25, 1583), (40, 2465), (55, 3850), (60, 4505))
POTION_SHARE = {"health_potion": 0.40, "mana_potion": 0.35}


def _at(table, lv):
    lv = max(table[0][0], min(table[-1][0], lv))
    for (a, va), (b, vb) in zip(table, table[1:]):
        if a <= lv <= b:
            return va + (vb - va) * (lv - a) / max(1, b - a)
    return table[-1][1]


def potion_amount(kind, level, effect_value):
    """Health or mana a potion of this level restores. effect_value only says how good it is for its level: the
    usual potion of a level sits on the line from 150 at 1 to 1,100 at 55, and one above it restores up to 40% more."""
    usual = 150 + (1100 - 150) * (max(1, level) - 1) / 54
    better = max(0.8, min(1.4, (effect_value or usual) / usual))
    table = HP_AT if kind == "health_potion" else MP_AT
    return int(round(POTION_SHARE[kind] * _at(table, level) * better))


#: sentences the game writes itself, so an item's own text only keeps what else it says
_SAID = None


def _own_words(text):
    """What's left of an item's text once the part about what it does is taken out: "Salted hard enough to keep for a season."."""
    import re
    global _SAID
    if _SAID is None:
        _SAID = re.compile(r"(?i)^(restores|grants|hits every enemy|staggers|uses your turn|taking damage|shared with|a drink's buff|(battle|guardian) (buff|elixir)|ammo buff|gadget \(|flask\b.*(slot|guardian)|a flask (is|takes)|one weapon oil|it takes the place)"
                           r"|[+]\d|for \d+ minutes")
    return [x for x in re.split(r"(?<=[.!?])\s+", (text or "").strip()) if x and not _SAID.search(x)]


def _and(parts):
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1] if parts else ""


def _long(seconds):
    m = int(round((seconds or 0) / 60))
    return f"{m // 60} hour{'s' if m >= 120 else ''}" if m and m % 60 == 0 else f"{m} minutes"


def _thrower_level(c):
    """The player's level when there's a game on, for what a bomb does: it grows with whoever throws it."""
    try:
        from world.market.market import _LIVE
        return max(c.required_level or 1, _LIVE["party"].player.level)
    except (ImportError, KeyError, AttributeError, TypeError):
        return c.required_level or 1


#: what has to be off before another goes on
_ONLY_ONE = {"battle": "Battle elixir. You can only have one at a time.", "guardian": "Guardian elixir. You can only have one at a time.",
             "flask": "Takes the place of your battle and guardian elixirs.", "ammo": "You can only use one kind of ammo at a time.",
             "oil": "You can only have one on your weapon at a time.", "gadget": "You can only have one gadget on at a time."}


def what_it_does(c):
    """The effect in plain words with its numbers, or None for the kinds whose own text already has them (bandages, tents, cures).
    Kyle, 31 Dec 2026: "we should ensure descriptions have values", "I know vendor bought food is notoriously bad for that"."""
    kind, data = c.consumable_type, c._data()
    if kind in ("health_potion", "mana_potion"):
        return f"Restores {c.restore_amount():,} {'health' if kind == 'health_potion' else 'mana'}."
    stats = _and(bonus_text(c.stat_bonuses).split(", ")) if c.stat_bonuses else ""
    if kind in ("meal", "drink"):
        out = [f"Restores {c.restore_amount():,} {'health' if kind == 'meal' else 'mana'} over {int(c.effect_duration)} seconds. Stops if you take damage, and can't be used in combat."]
        if stats:
            out.append(f"Gives {stats} for {_long(data.get('buff_duration') or WELL_FED_SECONDS)}.")
        if data.get("party"):
            out.append("Feeds the whole party.")
        if stats and kind == "drink":
            out.append("Stacks with food.")
        return " ".join(out)
    if kind == "explosive":
        out = f"Hits every enemy for {c.bomb_damage(_thrower_level(c)):,} {data.get('damage_school', 'fire')} damage"
        fx = data.get("apply_effect_targets") or {}
        if fx:
            n = int(fx.get("duration", 1))
            turns = f"{n} turn{'s' if n != 1 else ''}"
            if fx.get("effect_type") == "dot":
                out += f", then {int(fx.get('potency', 0)):,} more each turn for {turns}"
            else:
                out += f" and stuns them for {turns}"
        return out + ". Deals more damage as you level up."
    if stats and kind in ("elixir", "food", "ammo", "gadget"):
        return f"{stats} for {_long(c.effect_duration)}. {_ONLY_ONE.get(c.buff_category, '')}".strip()
    return None


def well_fed_seconds(consumable_id):
    """How long a meal's buff lasts: half an hour, or what the meal itself says ("buff_duration": the Unwound Hours' last an hour)."""
    from entities.consumable_manager import get_consumable_manager
    return (get_consumable_manager().consumables_db.get(consumable_id) or {}).get("buff_duration") or WELL_FED_SECONDS


#: the mark that says you've been bandaged lately
BANDAGED = "first_aid_bandaged"
#: how many turns until that person can be bandaged again (Kyle, 31 Dec 2026: "for like 15 turns"). Every other kind of healing still works on them.
BANDAGE_WAIT = 15
#: what nobody has time for in a fight (Kyle, 31 Dec 2026: "remove food from combat")
NOT_IN_A_FIGHT = ("tent", "meal", "drink", "food", "recruit_feast", "recruit_letters", "recruit_story")


def _clears(effect, schools):
    """Whether a dressing that clears these ends this effect: by its kind (poison, disease), or as a wound that bleeds or burns."""
    if not schools:
        return False
    from combat.status_effects import EffectType
    hurts = getattr(effect, "effect_type", None) == EffectType.DOT
    school = str(getattr(effect, "damage_school", None) or "physical")
    return getattr(effect, "dispel_type", None) in schools or (hurts and ("bleed" in schools and school == "physical" or "burn" in schools and school == "fire"))



class Consumable:
    """A consumable item (potion, elixir, food buff) with quantity tracking."""
    
    def __init__(self, consumable_id, name, consumable_type, description, effect_value, 
                 effect_duration, level_multiplier, required_level, cooldown_seconds,
                 stack_limit, vendor_price, sell_price, buff_category=None,
                 stat_bonuses=None):
        """
        Args:
            consumable_id: unique identifier (e.g., "healing_potion_minor")
            name: display name
            consumable_type: "health_potion", "mana_potion", "elixir", "food", etc.
            description: flavor text / tooltip
            effect_value: HP restored or mana restored (health_potion/mana_potion only -
                           elixir/food buffs use stat_bonuses instead, see below)
            effect_duration: seconds (0 = instant, >0 = duration buff)
            level_multiplier: unused for elixir/food (Kyle's call: buffs are flat values,
                               not level-scaled - real scaling comes later from
                               crafting/quality tiers, not a formula). Still applies to
                               health/mana potions.
            required_level: minimum character level to use
            cooldown_seconds: shared potion cooldown (WoW-style, typically 5s)
            stack_limit: max quantity per stack (typically 20)
            vendor_price: copper cost to buy from vendor
            sell_price: copper refund if sold back
            buff_category: "guardian" | "battle" | "food" (for buff stacking rules -
                            one active per category, same as WoW's elixir/food slots)
            stat_bonuses: dict of {stat_name: amount} applied while the buff is active,
                          e.g. {"intellect": 12} or {"intellect": 8, "spell_power": 4}.
                          Keys are anything Character._recalculate_derived_stats() reads
                          from its gear-bonus pool (strength, stamina, intellect, spirit,
                          agility, spell_power, healing_power, attack_power, crit_chance_
                          physical/spell, hit_rating, dodge, parry, block, haste, mp5,
                          spell_penetration, school spell powers, ...) - same vocabulary
                          gear suffixes use, so a consumable buff and a gear stat are
                          indistinguishable to every downstream formula. Only used for
                          elixir/food; None for potions.
        """
        self.consumable_id = consumable_id
        self.name = name
        self.consumable_type = consumable_type
        # NOTE: icon_id is a derived property further down, not a stored
        # field - see its docstring for why.
        self.description = description
        self.effect_value = effect_value
        self.effect_duration = effect_duration
        self.level_multiplier = level_multiplier
        self.required_level = required_level
        self.cooldown_seconds = cooldown_seconds
        self.stack_limit = stack_limit
        self.vendor_price = vendor_price
        self.sell_price = sell_price
        self.buff_category = buff_category  # "guardian", "battle", "food", or None
        self.stat_bonuses = stat_bonuses or {}

        self.quantity = 1  # number in this stack
    
    @property
    def description(self):
        """What it does, with its numbers, then anything else its own text says. Every screen that shows an item shows this one."""
        does = None if getattr(self, "storied", None) or not hasattr(self, "stat_bonuses") else what_it_does(self)
        if not does:
            return self._text
        own = self._data().get("description") or self._text
        return " ".join([does] + _own_words(own))

    @description.setter
    def description(self, text):
        self._text = text

    def _data(self):
        from entities.consumable_manager import get_consumable_manager
        return get_consumable_manager().consumables_db.get(self.consumable_id) or {}

    def whole_party(self):
        """A field kit goes round everybody. Any other bandage goes on the one person you pick."""
        return self.consumable_type == "bandage" and bool(self._data().get("whole_party"))

    @staticmethod
    def can_have_a_bandage(who):
        return getattr(who, "current_health", 0) > 0 and not any(getattr(e, "effect_id", None) == BANDAGED for e in (getattr(who, "active_effects", None) or []))

    def can_use(self, character, party=None):
        """Check if character can use this consumable. party: who's in the fight with them, for a bandage."""
        if character.level < self.required_level:
            return False
        if self.quantity <= 0 and not getattr(self, "storied", None):
            return False           # the last one went from somebody else's bar
        from world.challenges import no_potion
        if no_potion(self.consumable_type):
            return False
        if self.consumable_type == "revive":
            return True    # Al'ar Down is used FOR the fallen, from the bag (InventoryScreen._use_revive)
        if getattr(character, "current_health", 1) <= 0:
            return False   # no potion, bandage or meal raises the dead - only a res does
        # FOOD AND DRINK ARE NOT ON THE POTION COOLDOWN, and they do not set it. They fill different
        # bars and you are meant to be able to do both at once - the first build shared the cooldown,
        # so drinking while eating silently did nothing: no log line, no mana, no error. Their cost is
        # the twenty seconds of standing still, not a cooldown.
        # A BANDAGE has a wait of its own (Survival), so it goes with a potion and not in place of one
        if self.consumable_type == "bandage":
            return any(self.can_have_a_bandage(m) for m in (party or [character]))
        if character.consumable_cooldown > 0 and self.consumable_type not in ("meal", "drink"):
            return False
        # A FLASK fills both elixir slots (Kyle, 14 Dec 2026: "proper raid flasks (battle + guardian)"), so it needs
        # both free, and while it's up neither kind of elixir goes on
        if self.buff_category == "flask" and (character.guardian_buff is not None
                                              or character.battle_buff is not None):
            return False
        if self.buff_category == "guardian" and character.guardian_buff is not None:
            return False  # Can't stack two guardian elixirs
        if self.buff_category == "battle" and character.battle_buff is not None:
            return False  # Can't stack two battle elixirs
        # A cooked meal is a "meal" first: you can always start eating, even with a Well Fed buff
        # already up. The slot check only blocks a second STAT-ONLY food, which is what it was for.
        if (self.buff_category == "food" and character.food_buff is not None
                and self.consumable_type != "meal"):
            return False  # Can't stack two food buffs
        if self.buff_category == "ammo" and character.ammo_buff is not None:
            return False  # One quiver at a time
        return True

    def why_not(self, in_a_fight=False):
        """What to say when using it did nothing."""
        kind, mine = self.consumable_type, getattr(self, "_last_refusal", None)
        self._last_refusal = None
        if mine:
            return mine
        if kind == "revive" and in_a_fight:
            return f"{self.name} can't be used in a fight."
        if kind == "explosive":
            return f"{self.name} needs an enemy to throw it at."
        if kind == "curio":
            return f"{self.name} works while you carry it. There's nothing to use."
        if (self._data() or {}).get("resets_hearth"):
            return "Your hearthstone is ready already."
        return f"{self.name} had no effect."

    def bomb_damage(self, level=None):
        """What an Engineering explosive does to each enemy, thrown by a character of this level: its authored
        number on the world curve at the thrower's level, like a potion (combat/world_curve.py)."""
        from combat.world_curve import world_scale
        return int(round((self.effect_value or 0) * world_scale(level or self.required_level or 1)))
    
    def restore_amount(self, level=None):
        """Health or mana this restores, for a drinker of this level (None: the item's own level).

        THE WORLD CURVE (combat/world_curve.py, 15 Nov 2026): health and mana bars grow x2.9 more by 60 than they
        used to, so a potion is sized by it at the drinker's level and a meal or drink at its own level (a
        level-5 loaf is still a level-5 loaf at 60). One place, so combat and every tooltip agree."""
        from combat.world_curve import world_scale
        if self.consumable_type in ("health_potion", "mana_potion"):
            return potion_amount(self.consumable_type, self.required_level or 1, self.effect_value)
        if self.consumable_type in ("meal", "drink"):
            return int(round(self.effect_value * world_scale(self.required_level or 1)))
        return int(self.effect_value or 0)

    def _verb(self):
        """What the log says you did with it: a potion or elixir is drunk; a rune, a dust, a charm, a brace or a
        gadget (the 29 Nov 2026 crafting expansion) is used."""
        n = self.name.lower()
        return "Drank" if any(w in n for w in ("potion", "elixir", "draught", "tonic", "anti-venom", "flask")) \
            else "Used"

    def use(self, character, combat_log=None, enemies=None, party=None, on=None):
        """
        Apply consumable effect to character. Returns True if successful.
        This is called from combat engine or inventory screen. on: who a bandage goes on (whoever's using it, if nobody's picked).
        """
        if combat_log is not None and self.consumable_type in NOT_IN_A_FIGHT:
            return False
        if not self.can_use(character, [on] if on is not None else party if self.whole_party() else None):
            return False
        
        # Apply effect based on type
        if self.consumable_type == "health_potion":
            scaled_value = self.restore_amount(character.level)
            character.heal(scaled_value)
            log_msg = f"Used {self.name}: +{scaled_value} HP"
        
        elif self.consumable_type == "mana_potion":
            scaled_value = self.restore_amount(character.level)
            old_mana = character.current_mana
            character.current_mana = min(character.mana, character.current_mana + scaled_value)
            actual_restore = character.current_mana - old_mana
            log_msg = f"Used {self.name}: +{actual_restore} Mana"
        
        elif self.consumable_type == "elixir":
            # Elixirs are buffs - store them in the appropriate buff slot. Flat
            # values, no level scaling (Kyle's call - see stat_bonuses docstring).
            character.apply_consumable_buff(self.buff_category, self)
            bonus_str = bonus_text(self.stat_bonuses)
            # weapon oils (Enchanting) share the elixir path with their own slot, "oil"
            verb = self._data().get("verb") or ("Rubbed on" if self.buff_category == "oil" else "Drank")
            log_msg = f"{verb} {self.name}: {bonus_str}"
        
        elif self.consumable_type == "food":
            # Food buffs go in the food slot - same flat-value treatment as elixirs.
            character.apply_consumable_buff("food", self)
            bonus_str = bonus_text(self.stat_bonuses)
            log_msg = f"Ate {self.name}: {bonus_str} for {self.effect_duration}s"
        
        elif self.consumable_type in ("meal", "drink"):
            # A PARTY FEAST sets the table for everyone: each living member gets the regen and the buff from one use
            diners = [character]
            if getattr(self, "party_feast", False) and party:
                diners += [m for m in party if m is not character and getattr(m, "current_health", 0) > 0]
            for _other in diners[1:]:
                _other.start_consumable_regen("meal" if self.consumable_type == "meal" else "drink",
                                              self.restore_amount(), self.effect_duration, self.name)
                if self.stat_bonuses and self.buff_category in ("food", "drink"):
                    _other.apply_consumable_buff(self.buff_category, self, seconds=WELL_FED_SECONDS)
            # Sit down and get the bar back. effect_value is the TOTAL restored and effect_duration
            # is how long it takes - the slowness is the cost, and it is why this is cheap and a
            # potion is not.
            kind = "meal" if self.consumable_type == "meal" else "drink"
            restore = self.restore_amount()
            character.start_consumable_regen(kind, restore, self.effect_duration, self.name)
            verb = "Eating" if kind == "meal" else "Drinking"
            bar = "health" if kind == "meal" else "mana"
            log_msg = (f"{verb} {self.name}: {restore} {bar} over "
                       f"{int(self.effect_duration)}s. Stops if you take a hit.")
            # A COOKED meal carries the Well Fed buff on top of the regen, which is the entire reason
            # to cook rather than buy. Vendor meals have no stat_bonuses and skip this.
            # WELL FED LASTS HALF AN HOUR, as every meal's description says. It was applied with
            # effect_duration - the twenty-odd seconds the meal takes to eat - so the buff was
            # gone before the next pull and cooked food looked like it gave nothing (Kyle, 12 Nov:
            # "Also food should give buffs!").
            if self.stat_bonuses and self.buff_category in ("food", "drink"):
                # a cooked drink carries its own buff in its own slot, so it stacks with a meal's
                fed = well_fed_seconds(self.consumable_id)
                character.apply_consumable_buff(self.buff_category, self, seconds=fed)
                word = "Well fed" if self.buff_category == "food" else "Refreshed"
                log_msg += f" {word}: {bonus_text(self.stat_bonuses)} for {'1 hour' if fed >= 3600 else '30 minutes'}."
            if len(diners) > 1:
                log_msg += f" The whole party shares it ({len(diners)})."

        elif self.consumable_type in ("recruit_feast", "recruit_letters", "recruit_story"):
            # WAYMARK GOODS FOR THE PEOPLE YOU TRAVEL WITH (Kyle, 3 Dec 2026: "items to speed up friendship of
            # recruits? Single use items etc....nothing game breaking but pure quality of life"). world/waymark_goods.py
            from world.waymark_goods import use_recruit_item
            ok, log_msg = use_recruit_item(self.consumable_type)
            if not ok:
                if combat_log is not None:
                    combat_log.append(log_msg)
                self._last_refusal = log_msg
                return False

        elif self.consumable_type == "curio":
            # carried, not used: the Pathfinder's Lantern works from the bags (world/pathfinder.py)
            return False

        elif self.consumable_type == "lure":
            # Beast Lure: no stats. While it burns, beasts answer the party's encounter rolls more
            # often - effect_value is the percentage (25 lesser, 50 normal, 100 greater) - so a
            # skinner is not waiting on the table to deal them an animal. Lighting another
            # replaces the one burning; they do not add up.
            character.beast_lure_seconds = float(self.effect_duration)
            character.beast_lure_pct = int(self.effect_value)
            log_msg = (f"Lit {self.name}: beasts are {int(self.effect_value)}% more likely to turn up "
                       f"for {int(self.effect_duration // 60)} minutes.")

        elif self.consumable_type == "ammo":
            # Crafted arrows / bolts (Woodworking): a timed ranged-attack buff in its own slot, since the game has
            # no ammunition mechanic.  Same flat-value treatment as elixirs and food.
            character.apply_consumable_buff("ammo", self)
            bonus_str = bonus_text(self.stat_bonuses)
            log_msg = f"Nocked {self.name}: {bonus_str} for {int(self.effect_duration)}s"

        elif self.consumable_type == "explosive":
            # ENGINEERING EXPLOSIVES (15 Nov 2026, Kyle: "full on fix and audit engineering"). They were in the
            # data with damage numbers and no code read them: use() fell through to False, so every bomb in the
            # game was a brick. A bomb hits EVERY living enemy, in its own school, and some (a concussion charge)
            # also stagger them. Only in a fight - the combat screen passes the enemies and ends the turn.
            foes = [e for e in (enemies or []) if getattr(e, "is_alive", lambda: False)()]
            if not foes:
                return False
            from entities.consumable_manager import get_consumable_manager
            entry = get_consumable_manager().consumables_db.get(self.consumable_id) or {}
            school = entry.get("damage_school", "fire")
            dmg = self.bomb_damage(getattr(character, "level", 1))
            # Goblin Engineering hits harder (world/specialisations.py)
            from world.specialisations import bomb_multiplier
            dmg = int(round(dmg * bomb_multiplier(character)))
            hits = []
            for foe in foes:
                foe._unavoidable_hit = True          # a blast can't be dodged, parried or blocked
                try:
                    landed = foe.take_damage(dmg, school, attacker_level=getattr(character, "level", None),
                                             attacker=character)
                finally:
                    foe._unavoidable_hit = False
                hits.append(f"{foe.name} {landed}")
                spec = dict(entry.get("apply_effect_targets") or {})
                if spec and foe.is_alive() and hasattr(foe, "apply_status_effect"):
                    from combat.status_effects import StatusEffect
                    spec.setdefault("real_time_seconds", None)
                    spec.setdefault("source_name", self.name)
                    foe.apply_status_effect(StatusEffect(**spec))
            log_msg = f"Threw {self.name}: {', '.join(hits)} {school} damage"

        elif self.consumable_type == "gadget":
            # ENGINEERING GADGETS (15 Nov 2026): every one had effect 0 and no handler. What each does is in its
            # data: stat_bonuses run in the gadget slot for effect_duration seconds (a lantern, a goggle set, the
            # repair kits); apply_effect puts a turn-based status on the user (a target dummy, a decoy); heal_pct
            # restores a share of health at once (a repair bot).
            from entities.consumable_manager import get_consumable_manager
            entry = get_consumable_manager().consumables_db.get(self.consumable_id) or {}
            parts = []
            if self.stat_bonuses:
                character.apply_consumable_buff("gadget", self)
                parts.append(f"{bonus_text(self.stat_bonuses)} for {int(self.effect_duration // 60)} minutes")
            spec = dict(entry.get("apply_effect") or {})
            if spec and hasattr(character, "apply_status_effect"):
                from combat.status_effects import StatusEffect
                spec.pop("on_target", None)
                spec.setdefault("real_time_seconds", None)
                spec.setdefault("source_name", self.name)
                # Gnomish Engineering: a gadget's effect lasts longer (world/specialisations.py)
                from world.specialisations import gadget_extra_turns
                if spec.get("duration"):
                    spec["duration"] = int(spec["duration"]) + gadget_extra_turns(character)
                character.apply_status_effect(StatusEffect(**spec))
                parts.append(f"{spec.get('name', self.name)} for {spec.get('duration', 1)} turns")
            if entry.get("resets_hearth"):
                # the Recall Device: the hearthstone is ready again (world/travel_manager.py)
                from world.travel_manager import get_travel_manager
                tm = get_travel_manager()
                if tm.hearth_ready():
                    return False
                tm.hearth_steps_left = 0
                parts.append("your hearthstone is ready")
            pct = float(entry.get("heal_pct") or 0)
            if pct > 0:
                amount = max(1, int(character.health * pct / 100.0))
                character.heal(amount)
                parts.append(f"+{amount} health")
            if not parts:
                return False
            log_msg = f"Used {self.name}: {'; '.join(parts)}"

        elif self.consumable_type == "cure":
            # A cure (tools/build_crafting_expansion_nov29.py): every effect of its school(s) comes off the drinker.
            # Kyle, 29 Nov 2026, on a group without a given cleanse in a dungeon built around one: "if we ramp up
            # crafting it could work?" Every encounter mechanic tags its effect with a dispel school, so a cure answers
            # all of them without knowing any of them. Read from the data file when drunk, so saves carry nothing new.
            from entities.consumable_manager import get_consumable_manager
            schools = set((get_consumable_manager().consumables_db.get(self.consumable_id) or {}).get("cleanse") or [])
            from combat.status_effects import EffectType

            def cured(e):
                if getattr(e, "dispel_type", None) in schools:
                    return True
                # "bleed" (a leatherworker's tourniquet): physical damage over time, which no dispel touches
                return ("bleed" in schools and getattr(e, "effect_type", None) == EffectType.DOT
                        and str(getattr(e, "damage_school", "physical") or "physical") == "physical")
            gone = [e for e in list(getattr(character, "active_effects", []) or []) if cured(e)]
            if not gone:                                    # it used to be drunk for nothing
                self._last_refusal = f"{character.name} has nothing for {self.name} to cure."
                return False
            for e in gone:
                if hasattr(character, "_discard_effect"):
                    character._discard_effect(e)
                else:
                    character.active_effects.remove(e)
            names = ", ".join(sorted({e.name for e in gone}))
            log_msg = f"{self._verb()} {self.name}: {names}"

        elif self.consumable_type == "bandage":
            # Survival (tools/build_first_aid.py): a third of it a turn for three turns, or the whole of it at once when there's no fight on
            from combat.status_effects import EffectType, StatusEffect
            data, amount = self._data(), int(self.effect_value)
            kit, schools = self.whole_party(), set(data.get("cleanse") or [])
            on = [m for m in party if self.can_have_a_bandage(m)] if kit and party else [on or character]
            for m in on:
                for e in [e for e in (getattr(m, "active_effects", None) or []) if _clears(e, schools)]:
                    m._discard_effect(e) if hasattr(m, "_discard_effect") else m.active_effects.remove(e)
                if data.get("mana_pct") and getattr(m, "mana", 0):
                    m.current_mana = min(m.mana, m.current_mana + int(m.mana * data["mana_pct"] / 100))
                if data.get("grants") and combat_log is not None:                  # what the cloth does, for as long as the bandage is working
                    m.apply_status_effect(StatusEffect("first_aid_cloth", self.name, EffectType.BUFF, 3, stat_mods=dict(data["grants"]), source_name=self.name, real_time_seconds=None))
                if combat_log is None:
                    healed = m.heal(amount)
                    log_msg = f"Used {self.name}: +{int(healed or 0)} HP"
                else:
                    m.apply_status_effect(StatusEffect("first_aid_bandage", self.name, EffectType.HOT, 3, potency=amount // 3, source_name=self.name, real_time_seconds=None))
                    m.apply_status_effect(StatusEffect(BANDAGED, "Recently Bandaged", EffectType.DEBUFF, BANDAGE_WAIT, source_name=self.name, real_time_seconds=None))
                    log_msg = (f"{character.name} opens a {self.name}: {amount} health each over 3 turns for {', '.join(x.name for x in on)}" if kit
                               else f"{character.name} puts on a {self.name}: {amount} health over 3 turns" if m is character
                               else f"{character.name} bandages {m.name} with a {self.name}: {amount} health over 3 turns")

        elif self.consumable_type == "tent":
            from world.camp import pitch
            from world.market.market import _LIVE
            if combat_log is not None or _LIVE.get("zone_manager") is None:
                return False
            live = _LIVE.get("party")
            ok, self.last_said = pitch(self, getattr(live, "player", None) or character, live, _LIVE["zone_manager"])
            return ok                       # yours to keep: it isn't used up

        elif self.consumable_type == "status_potion":
            # A potion that puts a status effect on the drinker for a few turns: Free Action (can't be
            # stunned), Invulnerability (90% less physical damage). The effect lives in the data file
            # (apply_effect), read when it's drunk, so saves carry nothing new. Turn-based, like every
            # proc-applied effect: without real_time_seconds=None it would last 30 real minutes.
            from entities.consumable_manager import get_consumable_manager
            from combat.status_effects import StatusEffect
            spec = dict((get_consumable_manager().consumables_db.get(self.consumable_id) or {})
                        .get("apply_effect") or {})
            if not spec or not hasattr(character, "apply_status_effect"):
                return False
            spec.pop("on_target", None)
            spec.setdefault("real_time_seconds", None)
            spec.setdefault("source_name", self.name)
            character.apply_status_effect(StatusEffect(**spec))
            log_msg = f"{self._verb()} {self.name}: {spec.get('name', self.name)} for {spec.get('duration', 1)} turns"

        else:
            return False
        
        # Consume the item
        self.quantity -= 1
        if self.consumable_type not in ("meal", "drink", "bandage"):
            # TURNS, despite the field's name (3 Dec 2026): a fight counts the drinker's own turns, the overworld
            # counts a turn's worth of seconds (Ability.OVERWORLD_SECONDS_PER_TURN)
            character.consumable_cooldown = self.cooldown_seconds
        
        if combat_log is not None:
            combat_log.append(log_msg)
        
        return True

    @property
    def icon_id(self):
        """The icon file stem for this consumable, or None if it has no art.

        Derived from consumable_id rather than stored, for two reasons:

        1. No save migration. Every Consumable in every existing save picks
           up its art the moment the files land, including ones built by
           from_dict from a save written before the art existed.
        2. No drift. A stored icon_id in the JSON (68 entries) would have to
           be kept in step by hand every time a consumable is renamed or a
           power tier is added; deriving it means consumable_icons.py is the
           single place the mapping lives.

        The UI reads this through icon_ui_helper.get_item_icon_surface, which
        already does getattr(consumable, "icon_id", None), so nothing on the
        rendering side needed changing.
        """
        from entities.consumable_icons import icon_for
        return icon_for(self.consumable_id)

    def to_dict(self):
        """Serialize for save/load."""
        return {
            "consumable_id": self.consumable_id,
            "name": self.name,
            "consumable_type": self.consumable_type,
            "description": self._text,
            "effect_value": self.effect_value,
            "effect_duration": self.effect_duration,
            "level_multiplier": self.level_multiplier,
            "required_level": self.required_level,
            "cooldown_seconds": self.cooldown_seconds,
            "stack_limit": self.stack_limit,
            "vendor_price": self.vendor_price,
            "sell_price": self.sell_price,
            "buff_category": self.buff_category,
            "stat_bonuses": self.stat_bonuses,
            "quantity": self.quantity,
        }
    
    @staticmethod
    def from_dict(data):
        """Deserialize from save data."""
        if data.get("storied_use"):                       # a Storied flask or horn (world/storied_uses.py)
            from world.storied_uses import from_dict
            return from_dict(data)
        c = Consumable(
            data["consumable_id"],
            data["name"],
            data["consumable_type"],
            data["description"],
            data["effect_value"],
            data["effect_duration"],
            data["level_multiplier"],
            data["required_level"],
            data["cooldown_seconds"],
            data["stack_limit"],
            data["vendor_price"],
            data["sell_price"],
            data.get("buff_category"),
            data.get("stat_bonuses"),
        )
        c.quantity = data.get("quantity", 1)
        c.name = c._data().get("name") or c.name            # some of them have plainer names than an old save remembers
        return c
    
    def __repr__(self):
        return f"<Consumable {self.name} x{self.quantity}>"
