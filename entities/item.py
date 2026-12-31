"""
Item class. Represents a single equippable item instance.
Items are generated procedurally by loot_generator.py using JSON-defined
armor types, weapon types, stat templates, rarity tiers, and slot weights
(see data/items/*.json and docs/EQUIPMENT_SYSTEM_DESIGN.md).
"""
import json
from functools import lru_cache
from pathlib import Path


def whole(value):
    """Round half up to a whole number. Python's round() sends 0.5 to 0 and 2.5 to 2."""
    import math
    return int(math.floor(float(value) + 0.5))


def whole_stats(primary_stats, secondary_stats, armor_value=0):
    """(primary, secondary, armor) with every stat a whole number and bonus armour folded in.

    Kyle, 10 Nov, for the second time: "i asked you to remove these partial values from
    gear....still havent." and "when an item gets +armor - it should not appear as a bonus
    stat but it should just go into the armor."

    - A stat is a whole number. "+0.3% Crit" is not a thing an item says; a stat that rounds
      to nothing is not on the item.
    - "armor" as a stat is added to the item's armour value and removed from the stat list, so
      the card reads one line - "207 Armor" - the way the real one does. Character armour is
      the sum of both either way, so nothing about how hard anyone is to hit changes.

    Non-numbers are passed through untouched (nothing stores one today; it would be a bug
    elsewhere and not this function's to hide).
    """
    armor = armor_value or 0
    out = []
    for group in (primary_stats, secondary_stats):
        clean = {}
        for stat, value in (group or {}).items():
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                clean[stat] = value
                continue
            if stat == "armor":
                armor += value
                continue
            value = whole(value)
            if value != 0:
                clean[stat] = value
        out.append(clean)
    return out[0], out[1], whole(armor)




#: STAMINA ON EVERYTHING FROM ITEM LEVEL 60 (Kyle, 23 Dec 2026: "Yes bro. Treat it like wow", "On 60+ gear"). Only gear made
#: for tanks carried any: 387 of the 441 other hand-made pieces at item level 69 had none, so a mage walked into a raid on
#: 1,400 health beside a tank on 19,000, and any hit the tank would notice killed everybody else. In WoW every piece from
#: there up has some, whoever it's for. This is the least a piece carries: a chest at 60, then 6% more an item level (the
#: curve everything else past 60 is on), shared out over the slots. A piece with more keeps what it has.
STAMINA_FROM = 60
STAMINA_CHEST = 20.0
STAMINA_SLOTS = {"chest": 1.0, "legs": 1.0, "head": 1.0, "shoulder": 0.75, "hands": 0.75, "feet": 0.75, "waist": 0.75,
                 "wrist": 0.55, "back": 0.55, "neck": 0.55, "ring": 0.5, "main_hand": 0.5, "off_hand": 0.5,
                 "ranged": 0.4, "two_hand": 1.0}
STAMINA_RARITY = {"uncommon": 0.8, "rare": 0.9, "epic": 1.0, "legendary": 1.1}
_TWO_HANDERS = {"axe_2h", "mace_2h", "sword_2h", "polearm", "staff"}


def stamina_floor(slot, item_level, rarity, weapon_type=None, armor_type=None):
    """The least Stamina a piece carries. 0 under item level 60, and for the slots that are about what they do and not
    what they give: trinkets, and the idols, librams and totems that go where a bow would."""
    if (item_level or 0) < STAMINA_FROM or rarity not in STAMINA_RARITY or armor_type == "bag":
        return 0
    if weapon_type in ("idol", "libram", "totem", "relic", "sigil") or armor_type in ("idol", "libram", "totem", "relic"):
        return 0
    base = str(slot or "").rstrip("0123456789").rstrip("_")
    share = STAMINA_SLOTS.get("two_hand" if weapon_type in _TWO_HANDERS else base, 0)
    return whole(STAMINA_CHEST * 1.06 ** (item_level - STAMINA_FROM) * share * STAMINA_RARITY[rarity])


def _saved_price(data):
    """A saved item's sell price. Quest rewards from before the price curve (16 Nov 2026) were saved at 0, which
    the constructor reads as "deliberately worthless" (a recruit's kit, starting gear) and keeps, so they sold for
    nothing forever. A 0 on a quest reward (the "unique_" id world/quest.build_unique_reward_set gives every one;
    no authored reward carries an id of its own) loads as None, "price me", and the curve prices it. Recruit kits
    have their own ids and stay at 0."""
    price = data.get("sell_price", 0)
    if price == 0:
        item_id = str(data.get("item_id") or "")
        if item_id.startswith("unique_"):
            return None
    return price

_ITEM_EFFECTS = None


def item_effect(name, slot):
    """The table effect for a hand-crafted trinket or relic of this name and slot, or None."""
    global _ITEM_EFFECTS
    if _ITEM_EFFECTS is None:
        import json
        import os
        path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "items",
                            "item_effects.json")
        try:
            with open(path, encoding="utf-8") as fh:
                _ITEM_EFFECTS = json.load(fh).get("effects", {})
        except (OSError, ValueError):
            _ITEM_EFFECTS = {}
    fx = _ITEM_EFFECTS.get(name)
    if not fx or (fx.get("slot") and slot and fx["slot"] != slot):
        return None
    return fx


@lru_cache(maxsize=1)
def _renamed():
    try:
        return json.loads((Path(__file__).resolve().parent.parent / "data/items/renamed.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def new_name(name):
    """What a piece of gear is called now. 5,700 of them got plainer names on 31 Dec 2026, and a save from before that has the old ones."""
    return _renamed().get(name, name)


@lru_cache(maxsize=1)
def _was():
    return {new: old for old, new in _renamed().items()}


def seed_name(name):
    """The name a piece's sockets are rolled from: what it was called first, so a new name never moves its sockets or its stats."""
    return _was().get(name, name)


class Item:
    """A single equippable item instance."""

    def __init__(self, item_id, name, slot, item_level, rarity,
                 armor_type=None, weapon_type=None, stat_template=None,
                 primary_stats=None, secondary_stats=None, armor_value=0,
                 required_level=1, sell_price=0, flavor_text="",
                 set_id=None, sockets=None, enchant_id=None,
                 weapon_damage_min=0, weapon_damage_max=0, attack_speed=0.0,
                 block_value=0, bag_capacity=0, icon_id=None,
                 is_crafted=False, crafting_material=None,
                 upgrade_count=0, upgrade_deltas=None, attachment=None,
                 recipe_id=None, recipe_profession=None, vendor_price=None,
                 proc=None, use=None):
        self.item_id = item_id
        self.name = name
        # a ring's a ring, whichever finger it was made for: companions' own rings were made for "ring1", so they'd never go in the second place, and they had no picture (Kyle, 27 Dec 2026)
        # and a two-hander goes in the main hand. Four hundred of them were written down as "two_hand", there's no such place on a character, and a click did nothing (28 Dec 2026; tools/qa_every_slot_fits.py)
        self.slot = {"ring1": "ring", "ring2": "ring", "trinket1": "trinket", "trinket2": "trinket", "two_hand": "main_hand", "one_hand": "main_hand"}.get(slot, slot)
        self.item_level = item_level
        self.rarity = rarity  # "common", "uncommon", "rare", "epic", (poor/legendary reserved)

        # Armor items carry armor_type; weapons carry weapon_type. One will be None.
        # Bag items use armor_type="bag" - not on ARMOR_LADDER, so
        # can_wear_armor_type() in proficiency.py fails open and any class
        # can equip any bag, same as accessories. See entities/equipment.py
        # BAG_SLOTS docstring for the rest of the bag system.
        self.armor_type = armor_type
        self.weapon_type = weapon_type

        # stat_template determines which core stats this item rolls
        # (e.g. "str_physical", "int_caster") - independent of armor_type/weapon_type
        self.stat_template = stat_template

        # WHOLE NUMBERS, AND ARMOUR IS ARMOUR. Every item in the game is built through here -
        # generated, hand-authored, crafted, loaded from a save - so this is the one place the
        # two rules can be enforced for all of them. See whole_stats below.
        self.primary_stats, self.secondary_stats, self.armor_value = whole_stats(
            primary_stats, secondary_stats, armor_value)

        if not recipe_id and not bag_capacity:
            self.hold_stamina()

        # Weapon combat stats (0 for non-weapons and shields).
        # weapon_damage_min/max is the per-hit damage roll range at 1.0x speed;
        # attack_speed is seconds-per-hit (WoW convention: lower = faster, e.g. Dagger 1.7, 2H 3.4).
        # DPS = ((min+max)/2) / attack_speed
        self.weapon_damage_min = weapon_damage_min
        self.weapon_damage_max = weapon_damage_max
        self.attack_speed = attack_speed

        # Shields only: contributes directly to Character.block derived stat
        self.block_value = block_value

        # Bags only (armor_type="bag"): how many extra backpack slots this
        # bag adds while equipped. 0 for every non-bag item. See
        # Character.inventory_capacity for how this gets summed.
        self.bag_capacity = bag_capacity
        #: What a SHOP charges for this, when the catalog says so. None means "work it
        #: out from sell_price", which is what every procedurally generated item does.
        #: Bags are hand-authored and priced in data/items/bags.json, and that figure was
        #: being thrown away - generate_bag never passed it, so the shop fell back to
        #: sell_price * 4 and a 6-slot bag cost 60 copper instead of its listed price.
        #: Kyle: "we need to make bags way more expensive....6 slot bags for 60c is fuck
        #: all. a 6 slot bag should start around 10s."
        self.vendor_price = vendor_price

        # Optional: real icon art (assets/icons/bags/<icon_id>.png,
        # IconRenderer.BAG_ICON_DIR). Procedural armor/weapons don't set
        # this - they render as rarity-colored boxes with text (see
        # InventoryScreen). Bags are the one hand-authored item category
        # with real per-item art (Kyle's 13-bag icon sheet), so this field
        # exists specifically for them; None elsewhere is correctly a
        # no-op (nothing else looks it up yet).
        self.icon_id = icon_id

        self.required_level = required_level
        # ONE PRICE CURVE for all gear (entities/pricing.py). Whatever built this item used to
        # hand in its own guess - the generator item_level x 1, boss loot x 1.7, quest rewards
        # nothing at all - which is how a level 58 blue came to sell for 1s 2c.
        #   None      "price me" - quest rewards and anything else with no opinion
        #   0 or 1    deliberately worthless (starting gear, a recruit's own kit) - left alone,
        #             so nobody funds a mount by stripping new recruits
        #   more      at least the curve; a higher figure is kept, which is how an upgraded or
        #             socketed item keeps its premium through a save and load
        # Bags are hand-priced in data/items/bags.json and recipe scrolls by skill; neither is
        # gear in this sense.
        if slot != "recipe" and not recipe_id and armor_type != "bag" and not bag_capacity:
            if sell_price is None or sell_price > 1:
                from entities.pricing import gear_sell_price
                sell_price = max(int(sell_price or 0),
                                 gear_sell_price(item_level, rarity, slot, weapon_type))
        self.sell_price = int(sell_price or 0)
        self.flavor_text = flavor_text

        # Scaffolding for later phases (Section 9/10 of design doc) - unused in Phase 5
        # A StatusEffect proc dict (combat/status_effects.py, fire_proc_trigger) - what makes a
        # trinket DO something rather than sit there as a stat stick. Kyle, 10 Nov: "trinkets
        # over 50+ WILL AND MUST start to actually do stuff." Character._sync_equipment_procs
        # hangs it on the wearer as a synthetic effect while the item is equipped. None for
        # every ordinary item. Copied, so two drops of the same item never share one dict.
        self.proc = dict(proc) if proc else None
        # AN ON-USE (30 Nov 2026, Kyle: trinkets and relics are "half-ass stat sticks with no proc or on use
        # function"). An ability entry in data/abilities/*.json shape (effect_type, cooldown, stat_mods, ranks...)
        # that Character._sync_item_uses puts in the wearer's ability book while the item is equipped. None for
        # every ordinary item.
        self.use = dict(use) if use else None
        # The hand-crafted trinkets and relics take their effect from data/items/item_effects.json when they carry
        # none of their own (tools/build_item_effects.py says why it isn't written into the item files).
        if self.proc is None and self.use is None:
            fx = item_effect(name, slot)
            if fx:
                self.proc = dict(fx["proc"]) if fx.get("proc") else None
                self.use = dict(fx["use"]) if fx.get("use") else None

        self.set_id = set_id
        # WHICH SPEC'S VERSION of a set piece this is ("enhancement", "elemental"...). One set
        # per class, but a hybrid class's pieces come in a version per spec and can be
        # exchanged between them - see world/gear_sets.py. None for a set with one version
        # and for everything that is not a set piece.
        self.set_variant = None
        # SOCKETS (world/jewelcrafting.py): [{"color": "red"|"yellow"|"blue", "gem": cut gem id or
        # None}], and the bonus that turns on when every socket holds a gem that fits.
        self.sockets = sockets or []
        self.socket_bonus = {}
        self.enchant_id = enchant_id

        # True only for items produced by a real crafting profession
        # (Blacksmithing, Oct 2026 - Kyle: "I will want to massively
        # expand crafting"). Gates upgrade kits (world/upgrade_manager.py):
        # Kyle's explicit call - "Only crafted" - upgrade kits work on
        # Blacksmithed gear, not procedural drops or quest rewards, even
        # though those can also roll the same rarity tiers. Defaults
        # False so every existing item (procedural loot, hand-authored
        # unique_item_defs, bags) is correctly "not upgradeable" without
        # needing to touch any of those call sites.
        self.is_crafted = is_crafted

        # Which material TIER this item was crafted from (e.g. "copper",
        # "bronze", "silver") - None for anything not crafted. Kyle
        # corrected the upgrade-kit design (Oct 2026) after seeing the
        # first version: "You use the same kit twice. Like copper kit
        # only upgrades copper stuff. If I make armor with a certain
        # type of cloth, we use that kit to upgrade it." - so a kit is
        # tied to the MATERIAL an item was made from, not to a specific
        # rarity jump, and this is the tag that match is made against
        # (world/upgrade_manager.py). Set by each crafting profession's
        # manager at craft time (e.g. BlacksmithingManager reads it off
        # the recipe's own output spec), never inferred from item_level
        # or rarity - a Tailoring "linen" item and a Blacksmithing
        # "copper" item could easily share the same item_level/rarity
        # while needing completely different kits.
        self.crafting_material = crafting_material

        # How many times an upgrade kit has been applied to this item -
        # capped at 2 (world/upgrade_manager.py enforces the cap; this
        # field is just the counter). Kyle, Oct 2026, after first saying
        # a material caps at exactly one rarity rank: "Yes ONE rank
        # jump, but two improvements" - it takes 2 kit applications to
        # reach that one rank: the 1ST bumps both rarity AND stats (the
        # original ratio-based bump), the 2ND bumps stats ONLY (rarity
        # stays put) by 1.5x the first application's own stat increase -
        # "if first upgrade...gives +1 stam and +1 str...goes white to
        # green. Then the next upgrade would be 1.5 stam and 1.5 str and
        # green stays green." A 3rd application is never possible once
        # upgrade_count reaches 2.
        self.upgrade_count = upgrade_count

        # The exact per-stat increase the FIRST kit application granted
        # (e.g. {"primary_stats": {"stamina": 1, "strength": 1}, ...}) -
        # recorded so the second application can compute "1.5x the first
        # one" instead of re-deriving a bump from a ratio a second time
        # (which would double-count the rarity change the first
        # application already banked). None until the first upgrade
        # happens, and never read again after the second.
        self.upgrade_deltas = upgrade_deltas
        # a found piece reworked by a trade (world/rework.py): reworks used (two at most) and what each added,
        # so a reroll can take them off again
        self.rework_count = 0
        self.rework_log = []

        # The permanent attachment fitted to this weapon (a scope, a set of
        # limbs) as its material_id, or None. See world/attachment_manager.py -
        # a separate system from upgrade kits on purpose: an attachment goes on
        # ANY ranged weapon including dropped ones, is matched by weapon_type
        # rather than crafting_material, applies exactly once, and gives flat
        # weapon damage. An item can carry both; they never touch each other's
        # fields. The damage is baked into weapon_damage_min/max at fit time,
        # so this field is a record of WHAT was fitted (for the item card and
        # to block a second one), not a modifier anything re-applies on load.
        self.attachment = attachment

        # Recipe scrolls / pattern items (Oct 2026): an item with a recipe_id is a learnable
        # recipe scroll. Right-clicking calls character.learn_recipe(recipe_id, recipe_profession,
        # skill_required). recipe_profession is the profession this recipe belongs to
        # (e.g. "blacksmithing"). Both are None for all normal gear/consumable/material items.
        self.recipe_id = recipe_id
        self.recipe_profession = recipe_profession

        # THE COLLECTION (docs/collection_design.md). A collectable is a bag item with a collection_id, learned for
        # every character with a right-click (entities/account_collection.py). An heirloom copy taken from the
        # Collection carries heirloom_id instead: it's real gear, fitted to its wearer and re-fitted as they level
        # (world/collection.py), bound to the account, so it can't be sold, mailed or auctioned.
        self.collection_id = None
        self.heirloom_id = None
        # BOUGHT WITH WAYMARKS (Kyle, 3 Dec 2026: "The things with callboard marks will never be on AH"): this copy
        # of a recipe scroll came off a Callboard Quartermaster's shelf, so it stays with whoever bought it
        self.waymark_bound = False
        #: STORIED (world/storied.py): {"id", "chapter"} on a thing found lying in the world
        self.storied = None
        #: a CLASS WEAPON (world/class_weapons.py): {"id", "form", "rank", "kept"}
        self.class_weapon = None
        #: two halves put together (world/joined_weapons.py): [the one half's own save, the other's]
        self.joined = None
        #: what had been put into the whole weapon before it was taken apart; one of the halves keeps it
        self.whole = None
        #: from a heroic: the card says so (world/heroic.py heroic_def)
        self.heroic = False
        #: from a harder raid: "uncharted", "untamed" or "unbound" (world/raid_tiers.py)
        self.raid_tier = None
        self.plain_effects = None                        # what it did before its difficulty grew it (raid_tiers.grow_effects)

    def get_dps(self):
        """Damage per second for weapons. Returns 0 for non-weapons/shields.

        Not currently used anywhere (2026-09-06) - combat is turn-based
        and attack_speed never gates swing frequency, so a real "damage
        per SECOND" figure doesn't correspond to anything that happens in
        actual combat; the inventory tooltip that used to show this was
        removed (see ui/screens/inventory_screen.py) because two items
        dealing IDENTICAL damage (same damage_tier - see
        data/items/weapon_types.json) could still show different "DPS"
        purely from a leftover attack_speed value, which is misleading
        now that speed doesn't affect anything. Kept rather than deleted
        in case a real per-second stat becomes meaningful again later
        (e.g. if auto-attacks ever get real-time pacing).
        """
        if self.attack_speed <= 0:
            return 0.0
        avg_damage = (self.weapon_damage_min + self.weapon_damage_max) / 2
        return round(avg_damage / self.attack_speed, 1)

    def get_all_stat_bonuses(self):
        """Merge primary + secondary stats into a single dict for equip application."""
        merged = dict(self.primary_stats)
        for stat, value in self.secondary_stats.items():
            merged[stat] = merged.get(stat, 0) + value
        # a timewalking copy scales its gems and enchantment with the rest (world/timewalking.py)
        f = getattr(self, "tw_scale", None) or 1.0
        if self.sockets:
            # gems in the sockets, and the socket bonus when they all fit
            from world.jewelcrafting import socket_stats
            for stat, value in socket_stats(self).items():
                merged[stat] = merged.get(stat, 0) + (value * f if f != 1.0 else value)
        if self.enchant_id:
            # the enchantment read onto it (world/enchanting.py)
            from world.enchanting import stats as _enchant_stats
            for stat, value in _enchant_stats(self).items():
                merged[stat] = merged.get(stat, 0) + (value * f if f != 1.0 else value)
        return merged

    def get_rarity_color(self):
        """Return the RGB color tuple for this item's rarity (for UI)."""
        if getattr(self, "storied", None):
            from world.storied import hue
            if hue(self.storied.get("chapter", 1)):
                return hue(self.storied["chapter"])
        from pathlib import Path
        import json
        rarity_file = Path(__file__).parent.parent / "data" / "items" / "rarity.json"
        with open(rarity_file, 'r', encoding="utf-8") as f:
            rarity_data = json.load(f)["rarity_tiers"]
        tier = rarity_data.get(self.rarity, rarity_data["common"])
        return tuple(tier["color"])

    def is_weapon(self):
        return self.weapon_type is not None

    def is_armor(self):
        return self.armor_type is not None and self.armor_type not in ("accessory", "weapon")

    def is_bag(self):
        return self.armor_type == "bag"

    @property
    def is_gear(self):
        """False for a recipe scroll - an Item in the bag that is not something you wear.

        The inventory screen routes every click and tooltip on
        getattr(item, "is_gear", True). Item had no such attribute, so a scroll read as gear,
        went down the equip path, and was DELETED: equip_item took it out of the bag and
        Equipment.equip had no "recipe" slot to put it in. Kyle, 10 Nov: "i can click on it...
        and it vanishes." Every pattern, plan, recipe and schematic in the game.
        """
        return self.slot not in ("recipe", "collection") and not self.recipe_id and not self.collection_id

    @property
    def is_sellable(self):
        """An heirloom copy belongs to the account, not this character: no vendor, no auction, no letter."""
        return not self.heirloom_id

    @property
    def market_locked(self):
        return bool(self.heirloom_id) or bool(getattr(self, "waymark_bound", False))

    def hold_stamina(self):
        """At least stamina_floor's Stamina on it. Called as it's made, and again by anything that takes a share off its
        stats or lifts its item level (sockets, a rework, an upgrade kit, a set piece changed for another spec's)."""
        least = stamina_floor(self.slot, self.item_level, self.rarity, self.weapon_type, self.armor_type)
        if least > (self.primary_stats or {}).get("stamina", 0):
            self.primary_stats = {**(self.primary_stats or {}), "stamina": least}
        return self

    def to_dict(self):
        """Serialize for save system."""
        if getattr(self, "tw_original", None) is not None:
            return self.tw_original.to_dict()      # a timewalking copy saves as the real item
        return {
            "item_id": self.item_id,
            "name": self.name,
            "slot": self.slot,
            "item_level": self.item_level,
            "rarity": self.rarity,
            "armor_type": self.armor_type,
            "weapon_type": self.weapon_type,
            "stat_template": self.stat_template,
            "primary_stats": self.primary_stats,
            "secondary_stats": self.secondary_stats,
            "armor_value": self.armor_value,
            "weapon_damage_min": self.weapon_damage_min,
            "weapon_damage_max": self.weapon_damage_max,
            "attack_speed": self.attack_speed,
            "block_value": self.block_value,
            "bag_capacity": self.bag_capacity,
            "icon_id": self.icon_id,
            "required_level": self.required_level,
            "sell_price": self.sell_price,
            "flavor_text": self.flavor_text,
            "set_id": self.set_id,
            "set_variant": getattr(self, "set_variant", None),
            "sockets": self.sockets,
            "socket_bonus": getattr(self, "socket_bonus", {}),
            "enchant_id": self.enchant_id,
            "is_crafted": self.is_crafted,
            "crafting_material": self.crafting_material,
            "upgrade_count": self.upgrade_count,
            "upgrade_deltas": self.upgrade_deltas,
            # a found piece reworked by a trade (world/rework.py): how many times, and what each one added
            "rework_count": getattr(self, "rework_count", 0),
            "rework_log": list(getattr(self, "rework_log", None) or []),
            "attachment": self.attachment,
            "recipe_id": self.recipe_id,
            "storied": getattr(self, "storied", None),
            **({"class_weapon": self.class_weapon} if getattr(self, "class_weapon", None) else {}),
            **({"joined": self.joined} if getattr(self, "joined", None) else {}),
            **({"whole": self.whole} if getattr(self, "whole", None) else {}),
            "waymark_bound": bool(getattr(self, "waymark_bound", False)),
            **({"raid_tier": self.raid_tier} if getattr(self, "raid_tier", None) else {}),
            **({"heroic": self.heroic} if getattr(self, "heroic", False) else {}),       # True, or "mythic"
            "recipe_profession": self.recipe_profession,
            "proc": self.proc,
            **({"plain_effects": self.plain_effects} if getattr(self, "plain_effects", None) else {}),
            "use": self.use,
            "collection_id": self.collection_id,
            "heirloom_id": self.heirloom_id,
            # which spell power and healing scale its numbers are on (entities/power_scale.py)
            "power_scale": 3,
        }

    @classmethod
    def from_dict(cls, data):
        """Deserialize from save data."""
        item = cls(
            item_id=data["item_id"],
            name=new_name(data["name"]),
            slot=data["slot"],
            item_level=data["item_level"],
            # a kit never makes a legendary (world/upgrade_manager.KIT_RARITY_CAP, Kyle 15 Nov 2026: "A kit
            # can't upgrade past epic! Hard no"), so a save holding a kit-made one loads it back as the epic it was
            rarity=("epic" if data["rarity"] == "legendary" and data.get("is_crafted")
                    and data.get("upgrade_count", 0) > 0 else data["rarity"]),
            armor_type=data.get("armor_type"),
            weapon_type=data.get("weapon_type"),
            stat_template=data.get("stat_template"),
            primary_stats=data.get("primary_stats", {}),
            secondary_stats=data.get("secondary_stats", {}),
            armor_value=data.get("armor_value", 0),
            weapon_damage_min=data.get("weapon_damage_min", 0),
            weapon_damage_max=data.get("weapon_damage_max", 0),
            attack_speed=data.get("attack_speed", 0.0),
            block_value=data.get("block_value", 0),
            bag_capacity=data.get("bag_capacity", 0),
            icon_id=data.get("icon_id"),
            required_level=data.get("required_level", 1),
            sell_price=_saved_price(data),
            flavor_text=data.get("flavor_text", ""),
            set_id=data.get("set_id"),
            sockets=data.get("sockets", []),
            enchant_id=data.get("enchant_id"),
            is_crafted=data.get("is_crafted", False),
            crafting_material=data.get("crafting_material"),
            upgrade_count=data.get("upgrade_count", 0),
            upgrade_deltas=data.get("upgrade_deltas"),
            attachment=data.get("attachment"),
            recipe_id=data.get("recipe_id"),
            recipe_profession=data.get("recipe_profession"),
            proc=data.get("proc"),
            use=data.get("use"),
        )
        item.collection_id = data.get("collection_id")
        item.heirloom_id = data.get("heirloom_id")
        item.waymark_bound = bool(data.get("waymark_bound", False))
        item.heroic = data.get("heroic") or False
        item.raid_tier = data.get("raid_tier")
        item.plain_effects = data.get("plain_effects")
        item.storied = data.get("storied")
        item.class_weapon = data.get("class_weapon")
        item.joined = data.get("joined")
        item.whole = data.get("whole")
        item.rework_count = int(data.get("rework_count", 0) or 0)
        item.rework_log = list(data.get("rework_log") or [])
        item.socket_bonus = dict(data.get("socket_bonus") or {})
        _scale = data.get("power_scale", 1)
        if _scale < 3:
            from entities import power_scale as _ps
            _deltas = item.upgrade_deltas.get("secondary_stats") if isinstance(item.upgrade_deltas, dict) else None

            def _lift(stats):
                stats = dict(stats or {})
                if _scale < 2:
                    # SAVED BEFORE 15 Nov 2026, when spell power and healing got cheaper on items (Kyle:
                    # "1 int = 1.5 sp =2 Healing"). Combat divides the lift back out.
                    stats = _ps.lift_all(stats)
                # ...and before ratings: a whole percent becomes RATING_PER_PCT rating points, turned
                # back into the same percent when the character wears it
                return {k: _ps.lift_rating(k, v) for k, v in stats.items()}
            item.secondary_stats = _lift(item.secondary_stats)
            item.socket_bonus = _lift(item.socket_bonus)
            if isinstance(_deltas, dict):
                item.upgrade_deltas["secondary_stats"] = _lift(_deltas)
        item.set_variant = data.get("set_variant")
        if item.set_variant == "cryomancer":
            item.set_variant = "cryotherapist"      # renamed 13 Nov 2026; old saves still say the old name
        if item.set_id:
            # A version that has since been renamed or re-sorted (Venom was "hybrid" and is now
            # "caster") must not leave a saved piece pointing at nothing: it becomes the set's
            # first version, and an Artifact Keeper will swap it for free.
            from world import gear_sets as _gs
            _kinds = list(_gs.variants(_gs.get(item.set_id)) or [])
            if _kinds and item.set_variant not in _kinds:
                item.set_variant = _kinds[0]
            # A set piece saved before its art existed has no icon_id. Give it one on load, so
            # nobody has to re-earn a piece to see it drawn.
            from world.gear_sets import icon_for
            item.icon_id = icon_for(item.set_id, item.slot, item.set_variant) or item.icon_id
        if not item.icon_id and item.armor_type != "bag":
            # saved without a picture: it gets one now, and it's the same one every time
            from gear_icons import pick_armor_icon, pick_weapon_icon
            seed = f"{item.item_id}{item.name}"
            item.icon_id = pick_weapon_icon(item.weapon_type, seed=seed, rarity=item.rarity) if item.weapon_type else pick_armor_icon(item.slot, item.armor_type, seed=seed, rarity=item.rarity)
        return item

    def __repr__(self):
        return f"<Item {self.name} (ilvl {self.item_level}, {self.rarity}, {self.slot})>"
