"""
Upgrade kits - Blacksmithing's own gear-improvement mechanic (Oct 2026).
No real WoW precedent exists for this (WoW has no "upgrade kit" item that
bumps an item's rarity in place) - this is an original Frontier mechanic,
confirmed directly with Kyle rather than guessed at, and corrected once
after the first version was built:

  "white will improve to green with kits, green to blue"  - moves an item
  UP the EXISTING rarity ladder (poor/common/uncommon/rare/epic/legendary,
  data/items/rarity.json), not a separate parallel tier system.

  "Only crafted" - gated to Item.is_crafted=True. A procedural drop or
  quest reward at the exact same rarity cannot be upgraded, even though
  nothing about rarity itself distinguishes them - is_crafted is the only
  signal that makes an item eligible.

  CORRECTION 1 (Kyle, after the first version tied kits to a fixed
  rarity jump - "one kit per jump, 2 kits to max out"): "You use the same
  kit twice. Like copper kit only upgrades copper stuff. If I make armor
  with a certain type of cloth, we use that kit to upgrade it." A kit is
  tied to the MATERIAL an item was crafted from (Item.crafting_material,
  e.g. "copper", "bronze"), not to a specific rarity transition.

  CORRECTION 2 (Kyle, after correction 1 implied the same kit could be
  applied indefinitely to keep climbing the ladder): "Yes ONE rank jump,
  but two improvements." A material's kit only ever moves an item ONE
  rarity rank total, no matter how many times it's applied - but getting
  there takes exactly TWO applications, each with a different effect:
    1st application: rarity moves up one rank AND every existing stat
    gets the normal ratio-based bump (same math as before).
    2nd application: rarity does NOT move again - it's already at its
    one-and-only rank - but stats bump AGAIN, by 1.5x the exact amount
    the FIRST application added (not 1.5x the current stat value).
    Kyle's own example: "if first upgrade...gives +1 stam and +1
    str...goes white to green. Then the next upgrade would be 1.5 stam
    and 1.5 str and green stays green." A 3rd application is simply not
    possible - Item.upgrade_count caps at 2.
  This is why the first application's per-stat delta is recorded on the
  item (Item.upgrade_deltas) rather than only mutating the stat in
  place: the second application needs that original delta to compute
  1.5x of it, and re-deriving a fresh ratio bump a second time would
  double-count the rarity jump that already happened once and for all
  on application 1.

  "Stats are just improved, usually by 1 to 2 at lower levels and more at
  higher. I want crafting to be viable for end game" + "Boost every
  existing stat" - every stat the item ALREADY has goes up together on
  the first application (no new stat lines, no player choice of which to
  boost). That bump reuses rarity.json's own stat_budget_multiplier RATIO
  between the item's current tier and the next one up (e.g. uncommon/
  common = 1.3) rather than a new hand-picked number - this guarantees
  "more at higher item level" for free (a bigger base stat produces a
  bigger absolute bump from the same percentage) without inventing a
  second balance curve alongside the one LootGenerator already tunes.

  CORRECTION 3 (Kyle, 2026-10-24 - the current rules; they supersede the ratio / 1.5x numbers described above):
    1st kit: rarity moves up one rank, every stat +10% (about +2 item levels), tagged "Refined".
    2nd kit: every stat gains another +20% of the original value (about +3 item levels), rarity stays, tagged "Flawless".
  Kits are meant to be somewhat expensive; EVERY crafting profession makes its own (copper/bronze, linen/wool/silk,
  ashwood/ironbark...), and the item must have been crafted from that kit's material.

  "let's just start with copper and bronze to lvl 75 to test the system"
  - only Copper and Bronze material tiers have real kits/gear right now
  (40 total ores/herbs exist - more tiers are coming once crafting
  expands further; MATERIAL_KITS below is deliberately just these two).
"""
import json
import math
from pathlib import Path


#: material_id (the upgrade kit consumed) -> the Item.crafting_material
#: tag it applies to. Kyle: "copper kit only upgrades copper stuff" - a
#: kit never cares what rarity the item is currently at, only what
#: material it was made from. Adding a new material tier later (Silver
#: gear, a Tailoring cloth tier, etc.) is just one more entry here plus a
#: matching recipe that crafts the kit and tags its gear with that same
#: tier string - nothing else in this module needs to change.
MATERIAL_KITS = {
    # Blacksmithing — metal tiers
    "upgrade_kit_copper":    "copper",
    "upgrade_kit_bronze":    "bronze",
    "upgrade_kit_rough_iron":"rough_iron",
    "upgrade_kit_iron":     "iron",
    "upgrade_kit_steel":     "steel",
    # The rest of the metal ladder, added when blacksmithing was carried to
    # skill 300 (tools/build_blacksmithing_300.py). Gear made from a metal with
    # no kit here is second-class against Copper - it can never be upgraded -
    # so every bar a recipe builds from needs an entry.
    # Silver and Gold are absent on purpose: they are precious, soft metals
    # that make no armour, so nothing exists to upgrade.
    "upgrade_kit_mithril":   "mithril",
    "upgrade_kit_weakstone": "weakstone",
    "upgrade_kit_tin":       "tin",
    "upgrade_kit_bronze_vein": "bronze_vein",
    "upgrade_kit_living_copper": "living_copper",
    "upgrade_kit_frostveined_tin": "frostveined_tin",
    "upgrade_kit_verdant_iron": "verdant_iron",
    "upgrade_kit_felslag":   "felslag",
    "upgrade_kit_bloodiron": "bloodiron",
    "upgrade_kit_deepearth": "deepearth",
    "upgrade_kit_dark_iron": "dark_iron",
    "upgrade_kit_truesilver": "truesilver",
    "upgrade_kit_thorium":   "thorium",
    "upgrade_kit_ashen_steel": "ashen_steel",
    "upgrade_kit_arcanite":  "arcanite",
    "upgrade_kit_elementium": "elementium",
    # Tailoring — cloth tiers (WoW anchors + Frontier tiers woven in)
    "upgrade_kit_linen":     "linen",
    "upgrade_kit_cotton":    "cotton",    # Frontier T4 — spi_healer leaning
    "upgrade_kit_wool":      "wool",
    "upgrade_kit_hempen":    "hempen",    # Frontier T5 — int_caster leaning
    "upgrade_kit_silk":      "silk",
    "upgrade_kit_mageweave": "mageweave",
    "upgrade_kit_runecloth":  "runecloth",
    # Woodworking — wood tiers
    "upgrade_kit_ashwood":   "ashwood",
    "upgrade_kit_ironbark":  "ironbark",
    # the rest of woodworking's woods (tools/build_woodworking_expansion.py, 15 Nov 2026): a Felbark or
    # Moonpetal piece had no kit, so it could never be upgraded
    "upgrade_kit_silverbark": "silverbark",
    "upgrade_kit_duskwood": "duskwood",
    "upgrade_kit_goldenleaf": "goldenleaf",
    "upgrade_kit_nightshade": "nightshade",
    "upgrade_kit_sapglow": "sapglow",
    "upgrade_kit_redbark": "redbark",
    "upgrade_kit_thornveil": "thornveil",
    "upgrade_kit_bloodroot": "bloodroot",
    "upgrade_kit_marshwillow": "marshwillow",
    "upgrade_kit_bloodwood": "bloodwood",
    "upgrade_kit_felbark": "felbark",
    "upgrade_kit_moonpetal": "moonpetal",
    "upgrade_kit_emberwood": "emberwood",
    "upgrade_kit_frostheart": "frostheart",
    "upgrade_kit_starleaf": "starleaf",
    "upgrade_kit_ebonthorn": "ebonthorn",
    "upgrade_kit_stormoak": "stormoak",
    "upgrade_kit_sunheart": "sunheart",
    # Engineering — its gear is tagged copper/bronze/iron/steel and reuses
    # Blacksmithing's kits for those, so the only new entry is its own
    # crystal-bound tier.
    "upgrade_kit_resonant":  "resonant",
    # Leatherworking — leather tiers
    "upgrade_kit_scrap":     "scrap",
    "upgrade_kit_light":     "light",
    "upgrade_kit_medium":    "medium",
    "upgrade_kit_heavy":     "heavy",
    "upgrade_kit_thick":     "thick",
    "upgrade_kit_rugged":    "rugged",
    "upgrade_kit_fiendish":  "fiendish",

    # Added 2026-10-31. These seven tiers already shipped armour and weapon recipes - 30
    # leatherworking and 17 tailoring pieces - with no kit to upgrade any of it, which is all 47
    # of validate_content's gear-no-kit failures. The gear was authored and the kit step behind
    # it never was, so a player could craft a Cragscale piece and then find the upgrade system
    # simply had no opinion about it.
    "upgrade_kit_cragscale":  "cragscale",
    "upgrade_kit_stormscale": "stormscale",
    "upgrade_kit_stonebound": "stonebound",
    # Tailoring — the cloth tiers woven between the WoW anchors above
    "upgrade_kit_spidersilk":  "spidersilk",
    "upgrade_kit_dusk_velvet": "dusk_velvet",
    "upgrade_kit_gossamer":    "gossamer",
    "upgrade_kit_thistledown": "thistledown",
}

# AND EVERY MATERIAL LEFT WITHOUT ONE (Kyle, 2 Dec 2026: "We 100% need kits"): the Master tier and the rest, written
# by tools/build_missing_kits.py into data/professions/extra_kits.json and merged in here, so the table above stays
# the hand-written part and the generated part can be rebuilt.
try:
    MATERIAL_KITS.update(json.loads((Path(__file__).resolve().parent.parent / "data" / "professions" /
                                     "extra_kits.json").read_text(encoding="utf-8")).get("kits", {}))
except (OSError, ValueError):
    pass


def _rarity_order():
    """The real rarity ladder, in real low->high order, read directly
    from data/items/rarity.json's own key order rather than a second
    hardcoded list that could drift out of sync with it ("quest" is
    excluded - it's not a point on the upgrade ladder, real items never
    sit at quest-item rarity)."""
    rarity_file = Path(__file__).parent.parent / "data" / "items" / "rarity.json"
    with open(rarity_file, 'r', encoding="utf-8") as f:
        tiers = json.load(f)["rarity_tiers"]
    return [name for name in tiers.keys() if name != "quest"]


def _next_rarity(current_rarity):
    """The one rarity rank above current_rarity, or None if current_rarity
    is already the top of the ladder (or isn't a recognized rarity at
    all)."""
    order = _rarity_order()
    if current_rarity not in order:
        return None
    idx = order.index(current_rarity)
    if idx + 1 >= len(order):
        return None
    return order[idx + 1]


#: NO KIT MAKES A LEGENDARY. Kyle, 15 Nov 2026: "A kit can't upgrade past epic! Hard no." Until then a
#: crafted epic's first kit lifted it to legendary; none could in practice only because no wood or
#: material with an epic had a kit. Now a kit on an epic keeps it epic and only does the stat bump.
KIT_RARITY_CAP = "epic"


def kit_rarity_for(current_rarity):
    """The rarity a kit's first application leaves an item at: one rank up, never above epic. An epic
    stays epic. None only for a rarity that isn't on the ladder at all."""
    order = _rarity_order()
    if current_rarity not in order:
        return None
    cap = order.index(KIT_RARITY_CAP)
    idx = order.index(current_rarity)
    if idx >= cap:
        return current_rarity
    return order[idx + 1]


def next_rarity_for(current_rarity):
    """The rank a kit would move an item TO, for the UI ("Common -> Uncommon"; an epic shows
    "Epic -> Epic", since a kit never makes a legendary - see KIT_RARITY_CAP)."""
    return kit_rarity_for(current_rarity)


#: Maximum times any kit can ever be applied to one item - exactly 2 per
#: Kyle's "ONE rank jump, but two improvements": application 1 does the
#: rank+stat bump, application 2 does a stats-only bump, and that's the
#: end of the line for that item, permanently.
MAX_UPGRADE_COUNT = 2


def get_kit_for_item(item):
    """The one upgrade kit material_id that matches this item's
    crafting_material tag, or None if the item isn't crafted, has no
    tag, or has already used up both its upgrade applications
    (Item.upgrade_count >= MAX_UPGRADE_COUNT - the material's single
    rank jump is already fully realized, whatever kit you hold)."""
    if not item.is_crafted or not item.crafting_material:
        return None
    if item.upgrade_count >= MAX_UPGRADE_COUNT:
        return None
    for kit_id, material_tier in MATERIAL_KITS.items():
        if material_tier == item.crafting_material:
            return kit_id
    return None


def can_upgrade(character, item, kit_material_id):
    """True only if: the kit is a real, known kit; the item was crafted
    from the material that kit targets (Kyle: "copper kit only upgrades
    copper stuff"); the item was produced by a real crafting profession
    (is_crafted - Kyle: "Only crafted"); the item hasn't already used
    both its upgrade applications; and the character actually holds the
    kit."""
    material_tier = MATERIAL_KITS.get(kit_material_id)
    if material_tier is None:
        return False
    if not item.is_crafted:
        return False
    if item.crafting_material != material_tier:
        return False
    if item.upgrade_count >= MAX_UPGRADE_COUNT:
        return False
    return character.get_material_quantity(kit_material_id) >= 1


#: Per-application tuning (Kyle, 2026-10-24).
FIRST_BUMP = 0.10          # +10% of every stat (and ~+2 item levels)
SECOND_BUMP_MULT = 2.0     # second kit adds 2x the first kit's delta = another +20% of the original
ILVL_GAIN = {1: 2, 2: 3}
#: The badge an upgraded item carries, by upgrade_count.
#:
#: The second tier was "Superior" until 2026-10-26, which collided head-on
#: with LootGenerator's own rare-tier prefixes
#: (ARMOR_NAME_PREFIXES["rare"] = ["Superior", "Masterwork", "Battleworn"]).
#: Every blue item in the game is already named "Superior Something", so a
#: second, unrelated meaning for the same word made an ordinary rare drop read
#: as an upgraded item - which is exactly how Kyle read it off a screenshot.
#: Taking the tag out of the item's NAME (done earlier the same day) fixed the
#: display but not the vocabulary clash; this fixes the word itself.
#:
#: "Flawless" is checked free against every prefix, noun and suffix table, and
#: works across all five crafting professions - unlike a metal-specific word
#: like "Tempered", which would read oddly on a tailored robe.
UPGRADE_TAGS = {1: "Refined", 2: "Flawless"}


def upgrade_tag(item):
    """'Refined' / 'Flawless' / None - the badge an upgraded item carries.

    Kyle, 2026-10-26: "the name does not change ... it doesnt become
    'improved iron sword' or 'refined iron sword' but its still 'iron sword'
    with an indication that its refined on the item card etc."

    So this is purely a DISPLAY value: an Iron Sword stays named "Iron
    Sword" forever, and the UI renders this tag beside it (item card,
    tooltip, inventory row). upgrade_item never touches item.name.

    An earlier version did rename the item, which was wrong twice over -
    against the design above, and buggy: "Superior" is also one of
    LootGenerator's rare-tier quality prefixes
    (ARMOR_NAME_PREFIXES["rare"] = ["Superior", "Masterwork",
    "Battleworn"]), so the rename logic stripped that legitimately-rolled
    word off any crafted rare it touched, and a twice-upgraded one read
    "Superior Superior Chestguard". Keeping the tag out of the name
    sidesteps the collision completely.
    """
    tag = UPGRADE_TAGS.get(getattr(item, "upgrade_count", 0))
    if tag is None and getattr(item, "rework_count", 0):
        # a found piece reworked by a trade (world/rework.py) shows its state on the same line of the card
        from world.rework import rework_tag
        tag = rework_tag(item)
    return tag


def _grant_rarity_stats(item, new_rarity):
    """A crafted COMMON item has no bonus stats (LootGenerator.STATLESS_RARITIES), but an uncommon one does. When a kit
    lifts a stat-less item into a rarity that carries stats, give it the stats that rarity would have rolled at its item
    level, so a "green" crafted piece is never a green with nothing on it."""
    if item.primary_stats or item.secondary_stats:
        return
    try:
        from entities.loot_generator import LootGenerator
        gen = LootGenerator()
        template = item.stat_template or "str_physical"
        from world.jewelcrafting import no_sockets
        with no_sockets():      # the stats are copied, so no socket may have taken its cut
            if item.weapon_type:
                ref = gen.generate_weapon(item.slot, item.weapon_type, template, item.item_level, new_rarity)
            else:
                ref = gen.generate_armor_piece(item.slot, item.armor_type, template, item.item_level, new_rarity)
    except Exception:
        return
    item.primary_stats = dict(ref.primary_stats)
    item.secondary_stats = dict(ref.secondary_stats)


def _stat_dict_delta(old_stats, bump_ratio):
    """{stat: new_value} and {stat: delta} for applying bump_ratio to
    every entry in old_stats via math.ceil (see upgrade_item's docstring
    for why ceil, not round/int)."""
    new_stats = {}
    deltas = {}
    for stat, value in old_stats.items():
        new_value = math.ceil(value * bump_ratio)
        new_stats[stat] = new_value
        deltas[stat] = new_value - value
    return new_stats, deltas


def upgrade_item(character, item, kit_material_id):
    """Consume one kit and apply ONE of the item's two possible upgrade
    applications (mutates and returns it - there's no reason to
    construct a new Item identity for what is conceptually the same
    physical sword getting better, and mutating in place means every
    existing reference to this item - equipped slot, inventory list -
    automatically sees the upgrade with no swap-out step needed anywhere
    else in the codebase).

    1ST application (item.upgrade_count == 0 going in): rarity moves up exactly one rank, never past epic (an epic stays
    epic: KIT_RARITY_CAP), every stat gets +10% (at least
    +1 each), item level +2, and the item is tagged "Refined". A stat-less common piece first receives the stats its new
    rarity carries. The exact per-stat delta is recorded on item.upgrade_deltas.

    2ND application (item.upgrade_count == 1 going in): rarity stays ("green stays green"), every stat gains 2x the
    first application's delta (another +20% of the original), item level +3, tagged "Flawless".

    Returns the same `item` on success, or None on failure (can_upgrade's
    checks re-run here rather than trusted from the caller, same
    defensive convention as SmeltingManager.smelt/BlacksmithingManager.craft -
    guarantees the kit is never consumed on a failed upgrade attempt).
    """
    if not can_upgrade(character, item, kit_material_id):
        return None

    if not character.consume_material(kit_material_id, 1):
        return None

    if item.upgrade_count == 0:
        from_rarity = item.rarity
        to_rarity = kit_rarity_for(from_rarity)      # capped at epic (Kyle: "A kit can't upgrade past epic")
        if to_rarity is None:
            # No real crafted recipe currently outputs anything high
            # enough on the ladder to hit this - defensive only.
            return None

        bump_ratio = 1.0 + FIRST_BUMP
        item.rarity = to_rarity
        _grant_rarity_stats(item, to_rarity)

        # Every stat the item ALREADY has goes up by +10% - no new stat lines (beyond the rarity grant above), no player
        # choice of which to boost. math.ceil so even a tiny stat (a single +1) always goes up by at least 1.
        new_primary, primary_deltas = _stat_dict_delta(item.primary_stats, bump_ratio)
        new_secondary, secondary_deltas = _stat_dict_delta(item.secondary_stats, bump_ratio)
        item.primary_stats = new_primary
        item.secondary_stats = new_secondary

        deltas = {"primary_stats": primary_deltas, "secondary_stats": secondary_deltas}
        for field in ("armor_value", "weapon_damage_min", "weapon_damage_max", "block_value"):
            old_value = getattr(item, field)
            if old_value:
                new_value = math.ceil(old_value * bump_ratio)
                setattr(item, field, new_value)
                deltas[field] = new_value - old_value
            else:
                deltas[field] = 0

        item.upgrade_deltas = deltas
        item.upgrade_count = 1
        item.item_level += ILVL_GAIN[1]
        item.sell_price = max(item.sell_price, int(item.sell_price * 1.15))

    else:
        # Second (and final) application - rarity frozen, stats bump
        # again by exactly 1.5x the deltas the FIRST application
        # recorded. item.upgrade_deltas is guaranteed set here since
        # upgrade_count can only reach 1 via the branch above.
        deltas = item.upgrade_deltas or {}

        for stat, delta in deltas.get("primary_stats", {}).items():
            if stat in item.primary_stats:
                item.primary_stats[stat] += math.ceil(delta * SECOND_BUMP_MULT)
        for stat, delta in deltas.get("secondary_stats", {}).items():
            if stat in item.secondary_stats:
                item.secondary_stats[stat] += math.ceil(delta * SECOND_BUMP_MULT)
        for field in ("armor_value", "weapon_damage_min", "weapon_damage_max", "block_value"):
            delta = deltas.get(field, 0)
            if delta:
                setattr(item, field, getattr(item, field) + math.ceil(delta * SECOND_BUMP_MULT))

        item.upgrade_count = 2
        item.item_level += ILVL_GAIN[2]
        item.sell_price = max(item.sell_price, int(item.sell_price * 1.2))
        # upgrade_deltas has done its job - clear it so nothing could
        # ever read it for a (nonexistent) 3rd application.
        item.upgrade_deltas = None

    item.hold_stamina()
    # item.name is deliberately NOT touched - an upgraded Iron Sword is still
    # "Iron Sword". The "Refined"/"Superior" state is read off upgrade_count
    # by the UI via upgrade_tag(item) and drawn as a badge beside the name.
    return item
