"""STORIED THINGS YOU USE: a flask with three charges, a horn, a bomb that comes back, a bag, a toy (docs/storied_design.md).

Kyle, 24 Dec 2026: "they can be on use items. Like a storied potion that restores mana and HP but has 3 charges. Or a storied item that's a bag to help early
level characters... don't limit yourself!"

A StoriedUse sits in the bags with the potions and can go on the action bar. It's never used up: a charge goes each time, and a rest at an inn fills it again. What it
does is a list of small effects, sized by its chapter: STRONGER a chapter, and a charge more on chapters 3 and 5.

    make(sid, row, chapter, item_level, rarity)     -> StoriedUse
    bag(sid, row, chapter, item_level, rarity)      -> Item, a bag
    refill(character)                               every one of theirs, at an inn
"""
import random

from entities.consumable import Consumable

#: how much stronger each chapter is than the first
STRONGER = (1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7)
#: a bag on each later chapter. Kyle: bags cap at 20 slots
SLOTS = (None, 14, 16, 18, 20, 20, 20, 20)
STAT_WORDS = {"attack_power": "attack power", "spell_power": "spell power", "healing_power": "healing power", "haste": "Haste Rating", "armor": "armour",
              "crit_chance_physical": "Critical Strike Rating", "crit_chance_spell": "Spell Critical Strike Rating", "dodge_rating": "Dodge Rating"}
#: a stat for each item level, for a short burst (turns) and for half an hour
BURST = {"attack_power": 1.5, "spell_power": 1.1, "healing_power": 1.6, "haste": 1.0, "armor": 10, "stamina": .9, "strength": .8, "agility": .8, "intellect": .8,
         "spirit": 1.0, "crit_chance_physical": .9, "crit_chance_spell": .9, "dodge_rating": .9}


def _word(stat):
    return STAT_WORDS.get(stat, stat.replace("_", " ").title())


def _parse(does):
    """"heal=25,mana=25" -> [("heal", "25"), ("mana", "25")]"""
    return [(a, b) for a, _, b in (x.strip().partition("=") for x in does.split(","))]


class StoriedUse(Consumable):
    is_gear = False
    market_locked = True

    def __init__(self, sid, chapter, name, does, charges, icon, item_level, rarity, required_level, sell_price, flavor_text, lines=()):
        kinds = [k for k, _v in _parse(does)]
        super().__init__(consumable_id="storied_" + sid, name=name, consumable_type="explosive" if "bomb" in kinds else "storied", description="", effect_value=0,
                         effect_duration=0, level_multiplier=0, required_level=required_level, cooldown_seconds=5, stack_limit=1, vendor_price=0,
                         sell_price=sell_price)
        self.storied = {"id": sid, "chapter": chapter}
        self.does, self.most, self.charges, self.storied_icon = does, charges, charges, icon
        self.item_level, self.rarity, self.flavor_text, self.lines = item_level, rarity, flavor_text, list(lines)
        self.description = self.says()

    # ------------------------------------------------------------ what it does
    def strength(self):
        return STRONGER[min(self.storied["chapter"], len(STRONGER)) - 1]

    def pct(self, v):
        return int(round(float(v) * self.strength()))

    def burst(self, stat, share=1.0):
        return max(1, int(round(BURST[stat] * self.item_level * share)))

    def says(self):
        """What it does and how much, and nothing else (docs/skill_text_standard.md)."""
        out = []
        for kind, v in _parse(self.does):
            if kind == "heal":
                out.append(f"restore {self.pct(v)}% of your health")
            elif kind == "mana":
                out.append(f"restore {self.pct(v)}% of your mana")
            elif kind == "energy":
                out.append(f"gain {self.pct(v)} energy")
            elif kind == "party_heal":
                out.append(f"restore {self.pct(v)}% of everyone's health in your party")
            elif kind == "party_mana":
                out.append(f"restore {self.pct(v)}% of everyone's mana in your party")
            elif kind == "ward":
                out.append(f"gain a ward that absorbs {self.pct(v)}% of your maximum health for 5 turns")
            elif kind == "buff":
                out.append(f"gain {self.burst(v)} {_word(v)} for 5 turns")
            elif kind == "party_buff":
                out.append(f"give everyone in your party {self.burst(v, .6)} {_word(v)} for 5 turns")
            elif kind == "cure":
                out.append(f"remove every {v.replace('+', ' and ')} effect from you")
            elif kind == "free":
                out.append(f"can't be stunned or held for {v} turns")
            elif kind == "bomb":
                out.append(f"hit every enemy for {self.blast()} {v.capitalize()} damage. It takes your turn")
            elif kind == "revive":
                out.append(f"bring a fallen friend back with {self.pct(v)}% of their health, out of combat")
            elif kind == "lure":
                out.append(f"make beasts {self.pct(v)}% more likely to turn up for 30 minutes")
            elif kind == "hearth":
                out.append("make your hearthstone ready")
            elif kind == "toy":
                return "Use: " + v.replace(";", ",")
        text = "Use: " + ", and ".join(filter(None, (", ".join(out[:-1]), out[-1]))) + "."
        return text

    def blast(self):
        return int(round(self.item_level * 5.0 * self.strength()))

    def get_rarity_color(self):
        from world.storied import hue
        if hue(self.storied["chapter"]):
            return hue(self.storied["chapter"])
        import json
        from pathlib import Path
        tiers = json.loads((Path(__file__).parent.parent / "data/items/rarity.json").read_text(encoding="utf-8"))["rarity_tiers"]
        return tuple(tiers.get(self.rarity, tiers["common"])["color"])

    @property
    def icon_id(self):
        return self.storied_icon

    @property
    def toy(self):
        return self.does.startswith("toy")

    # ------------------------------------------------------------ using it
    def can_use(self, character, party=None):
        """party is for bandages (entities/consumable.py). The fight hands it to whatever's on the bar, and this didn't take it, so clicking one closed
        the game (William, 1 Jan 2027, with the Trogg's Throwing Stone)."""
        kinds = [k for k, _v in _parse(self.does)]
        if character.level < self.required_level or (self.charges <= 0 and not self.toy):
            return False
        if self.toy or "revive" in kinds:
            return True
        return getattr(character, "current_health", 1) > 0 and character.consumable_cooldown <= 0

    def use(self, character, combat_log=None, enemies=None, party=None, on=None):
        if not self.can_use(character):
            return False
        from combat.status_effects import StatusEffect
        said = []
        crowd = [m for m in (party or [character]) if getattr(m, "current_health", 0) > 0] or [character]

        def status(who, stats, turns, **more):
            who.apply_status_effect(StatusEffect(effect_id=self.consumable_id, name=self.name, effect_type="buff", duration=turns, stat_mods=stats,
                                                 real_time_seconds=None, source_name=self.name, **more))

        def heal(who, share):
            before = who.current_health
            who.heal(max(1, int(who.health * share / 100)))
            return int(round(who.current_health - before))

        def mana(who, share):
            had = getattr(who, "current_mana", 0) or 0
            who.current_mana = min(getattr(who, "mana", 0) or 0, had + int((getattr(who, "mana", 0) or 0) * share / 100))
            return int(round(who.current_mana - had))
        for kind, v in _parse(self.does):
            if kind == "heal":
                said.append(f"+{heal(character, self.pct(v))} health")
            elif kind == "mana":
                said.append(f"+{mana(character, self.pct(v))} mana")
            elif kind == "energy" and hasattr(character, "current_energy"):
                character.current_energy = min(getattr(character, "max_energy", 100) or 100, (character.current_energy or 0) + self.pct(v))
                said.append(f"+{self.pct(v)} energy")
            elif kind == "party_heal":
                said.append(f"+{sum(heal(m, self.pct(v)) for m in crowd)} health across the party")
            elif kind == "party_mana":
                said.append(f"+{sum(mana(m, self.pct(v)) for m in crowd)} mana across the party")
            elif kind == "ward":
                size = int(character.health * self.pct(v) / 100)
                status(character, {}, 5, absorb=size)
                said.append(f"a ward that absorbs {size}")
            elif kind == "buff":
                status(character, {v: self.burst(v)}, 5)
                said.append(f"+{self.burst(v)} {_word(v)} for 5 turns")
            elif kind == "party_buff":
                for m in crowd:
                    status(m, {v: self.burst(v, .6)}, 5)
                said.append(f"+{self.burst(v, .6)} {_word(v)} for the party for 5 turns")
            elif kind == "free":
                status(character, {"cc_immune": 1}, int(v))
                said.append(f"nothing can hold you for {v} turns")
            elif kind == "cure":
                schools = set(v.split("+"))
                gone = [e for e in list(getattr(character, "active_effects", []) or []) if getattr(e, "dispel_type", None) in schools or (
                    "bleed" in schools and getattr(e, "effect_type", None) == "dot" and str(getattr(e, "damage_school", "") or "physical") == "physical")]
                if not gone and len(_parse(self.does)) == 1:      # a charge isn't spent on nothing
                    self._last_refusal = f"{character.name} has nothing for {self.name} to cure."
                    return False
                for e in gone:
                    character._discard_effect(e) if hasattr(character, "_discard_effect") else character.active_effects.remove(e)
                said.append(", ".join(sorted({e.name for e in gone})) + " gone" if gone else "nothing to cure")
            elif kind == "bomb":
                foes = [e for e in (enemies or []) if e.is_alive()]
                if not foes:
                    return False
                for foe in foes:
                    foe._unavoidable_hit = True
                    try:
                        said.append(f"{foe.name} {foe.take_damage(self.blast(), v, attacker_level=character.level, attacker=character)}")
                    finally:
                        foe._unavoidable_hit = False
            elif kind == "revive":
                fallen = next((m for m in (party or []) if not m.is_alive()), None)
                if fallen is None:
                    return False
                fallen.current_health = max(1, int(fallen.health * self.pct(v) / 100))
                said.append(f"{fallen.name} is back on their feet")
            elif kind == "lure":
                character.beast_lure_seconds, character.beast_lure_pct = 1800.0, self.pct(v)
                said.append(f"beasts are {self.pct(v)}% more likely to turn up")
            elif kind == "hearth":
                from world.travel_manager import get_travel_manager
                tm = get_travel_manager()
                if tm.hearth_ready():
                    self._last_refusal = "Your hearthstone is ready already."
                    return False
                tm.hearth_steps_left = 0
                said.append("your hearthstone is ready")
            elif kind == "toy":
                said.append(random.choice(self.lines or ["Nothing happens, but it was nice."]))
        self.last_said = said[-1] if self.toy else f"{self.name}: {', '.join(said)}."
        if not self.toy:
            self.charges -= 1
            character.consumable_cooldown = self.cooldown_seconds
        if combat_log is not None:
            combat_log.append(self.last_said)
        return True

    # ------------------------------------------------------------ keeping it
    def to_dict(self):
        return {"storied_use": dict(self.storied), "charges": self.charges}

    def __repr__(self):
        return f"<StoriedUse {self.name} {self.charges}/{self.most}>"


def make(sid, row, chapter, item_level, rarity):
    charges = row["charges"] + (chapter >= 3) + (chapter >= 5)
    return StoriedUse(sid, chapter, row["name"], row["use"], charges, row["icon_id"], item_level, rarity,
                      60 if item_level >= 60 else max(1, item_level - 3), row["sell_price"] if chapter == 1 else item_level * 51, row["flavor_text"],
                      row.get("lines") or ())


def from_dict(data):
    from world import storied
    s = data["storied_use"]
    out = storied.make(s["id"], int(s.get("chapter", 1)))
    if out is not None:
        out.charges = min(out.most, int(data.get("charges", out.most)))
    return out


def bag(sid, row, chapter, item_level, rarity):
    from entities.item import Item
    slots = row["slots"] if chapter == 1 else max(row["slots"], SLOTS[min(chapter, len(SLOTS)) - 1])
    return Item(item_id="storied_" + sid, name=row["name"], slot="bag", item_level=item_level, rarity=rarity, armor_type="bag", bag_capacity=slots,
                required_level=60 if item_level >= 60 else max(1, item_level - 3), sell_price=row["sell_price"] if chapter == 1 else item_level * 51,
                flavor_text=row["flavor_text"], icon_id=row["icon_id"])


def refill(character):
    n = 0
    for c in getattr(character, "consumables", None) or []:
        if isinstance(c, StoriedUse) and c.charges < c.most:
            c.charges = c.most
            n += 1
    return n
