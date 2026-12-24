#!/usr/bin/env python3
"""Gallery Zero's loot (claude/raid_tier1_design.md). Idempotent.

    PYTHONPATH=. python3 tools/build_gallery_zero_loot.py

Kyle, 13 Dec 2026: "About 12 drops per boss. About 1 trash epic per boss", and "I don't want the same generic weapon or
armor over and over and over bro. We have over 90 specs." So each of the three bosses has twelve pieces of its own, two
of which drop each kill (three items a kill; the Hinge's third is the raid's one T1 token), and the raid's trash has three epics of
its own and Zero-Glass, the raid's material.

The spread, across the raid's 36 boss pieces: every one of the 11 gear niches (world/spec_gear_needs) gets a wrist or
waist piece; cloaks, necks and rings for strength, agility, intellect and healing; four trinkets (a tank's, a physical
damage dealer's, a caster's and a healer's); and ten weapons and off-hands across the weapon families. Every piece has
its own name, stat line and flavour line. Stats are written as a mix and fitted to the item level 75 curve
(entities/item_budget.fit_to_curve). Procs are percentage buffs that keep up with gear, each with a chance and a
cooldown (the loot rules). Icons are picked by entities/boss_loot's resolver until their retints are drawn.

Everything here is the Codex's lost dig and the antechamber under it: expedition kit grown through with crystal, and the
worked bronze and mosaic of whoever built the place.
"""
import copy
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

OUT = ROOT / "data/loot/raid_gallery_zero_loot.json"
TOKENS = ROOT / "data/items/set_tokens.json"
ILVL = 75
SANNORETH, COUNTERPART, HINGE = "Overseer Sannoreth", "The Counterpart", "The Hinge"

#: THE T1 TOKENS (Kyle, 13 Dec 2026): only each raid's last boss drops one, one slot a raid, six slots over the four
#: T1 raids: "One token drops from Tethys, one drops from final boss in celestial raid, one drops from last boss in
#: underdark, then last 3 from fallen bluffs." So the Hinge carries the hands, guaranteed, its armour type rolled
#: from all four, and Sannoreth and the Counterpart carry none (they drop three of their own a kill instead).
TOKEN_SLOTS = {HINGE: ["hands"]}
NO_TOKEN = [SANNORETH, COUNTERPART]


def buff_proc(trigger, chance, icd, eid, name, turns, mods, text):
    return {"trigger": trigger, "chance": chance, "icd": icd,
            "apply_effect": {"effect_id": eid, "name": name, "effect_type": "buff", "duration": turns,
                             "stat_mods": mods, "on_target": False},
            "describe": text}


#: (name, slot, armour, weapon, template, primary, secondary, identity, flavour, proc)
SANNORETH_LOOT = [
    ("Overseer's Surveying Sash", "waist", "cloth", None, "int_caster", {"intellect": 3, "spirit": 1},
     {"spell_power": 3, "hit_rating": 1}, "caster_hit",
     "Every tool loop is still full. She never put anything back where it didn't belong.", None),
    ("First-Down Bracers", "wrist", "plate", None, "str_int_hybrid", {"strength": 2, "intellect": 2, "stamina": 1},
     {"spell_power": 1, "crit_chance_physical": 1}, "paladin_dps",
     "Crusted at the cuffs with the crystal that took her. It's warm, and it shouldn't be.", None),
    ("Shaftrunner's Belt", "waist", "leather", None, "agi_physical", {"agility": 3, "stamina": 1},
     {"attack_power": 2, "haste": 1}, "agility_haste",
     "Worn by the runners who carried word up the shaft. The last one never made it to the top.", None),
    ("Codex Excavator's Cord", "waist", "mail", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "crit_chance_spell": 1}, "mail_caster",
     "Red cord, gold thread, and a little brass tag with a number where a name should be.", None),
    ("Foreman's Grip-Wraps", "wrist", "leather", None, "str_physical", {"strength": 3, "stamina": 2},
     {"crit_chance_physical": 1}, "strength_crit",
     "Wrapped so tight the knuckles never split. The foreman swung a sledge for nine hours a shift in these.", None),
    ("Cloak of the Lost Shift", "back", "cloth", None, "str_physical", {"strength": 3, "stamina": 2},
     {"hit_rating": 1}, "strength_hit",
     "Every digger's name is stitched inside the hem. Somebody went back and stitched a cross beside each one.", None),
    ("Dig-Lamp Pendant", "neck", "accessory", None, "spi_healer", {"intellect": 2, "spirit": 2},
     {"healing_power": 2}, "healer",
     "A little brass dig lamp on a chain. It lights itself when somebody near it is hurt.", None),
    ("Sannoreth's Pick", "main_hand", None, "axe_2h", "str_physical", {"strength": 4, "stamina": 2},
     {"crit_chance_physical": 2, "attack_power": 1}, "strength_crit",
     "Sold to the Codex as a surveyor's pick. It's been used for something else since.", None),
    ("Rubble-Cutter", "main_hand", None, "dagger", "agi_physical", {"agility": 3},
     {"attack_power": 2, "hit_rating": 1}, "agility_hit",
     "A chisel ground down to an edge. The crew carried them to cut each other free of the crystal.", None),
    ("Codex Survey Rod", "ranged", None, "wand", "int_caster", {"intellect": 2},
     {"spell_power": 3, "spell_penetration": 1}, "caster",
     "Graduated in Codex units nobody outside the Bastion uses. It still measures true.", None),
    ("The Tally of the Missing", "trinket", "accessory", None, "str_physical", {},
     {"attack_power": 3, "hit_rating": 1}, "physical",
     "A string of brass dig tags, one for every digger who went down. Rubbing them is a habit you won't remember starting.",
     {"trigger": "on_crit", "chance": 15, "icd": 5,
      "splash_damage": {"pct": 0.35, "school": "physical", "max_targets": 2},
      "describe": "Your critical strikes have a 15% chance to Count Them Off, striking up to two other enemies for "
                  "35% as much. Can't happen again for 5 turns."}),
    ("Seam-Bitten Signet", "ring", "accessory", None, "str_int_hybrid", {"stamina": 3},
     {"defense_rating": 2, "block_value": 1}, "tank",
     "A Codex officer's seal ring with a seam of violet running through the stone. The seal no longer prints.", None),
]

COUNTERPART_LOOT = [
    ("Mirrorface Bindings", "wrist", "cloth", None, "spi_healer", {"intellect": 2, "spirit": 2},
     {"healing_power": 3}, "healer",
     "You can see your own wrists in them, a moment late.", None),
    ("Facet-Cut Girdle", "waist", "plate", None, "int_caster", {"intellect": 3, "spirit": 1},
     {"healing_power": 2, "mp5": 1}, "plate_healer",
     "Every plate is cut like a gemstone. It throws light onto whoever the wearer is healing.", None),
    ("Bracers of the Second Self", "wrist", "mail", None, "agi_physical", {"agility": 3, "stamina": 1},
     {"attack_power": 2, "crit_chance_physical": 1}, "agility_crit",
     "They don't match, and they're not meant to. Each is the other's copy, almost.", None),
    ("Symmetry Cord", "waist", "leather", None, "agi_int_hybrid", {"agility": 2, "intellect": 2, "stamina": 1},
     {"attack_power": 1, "spell_power": 1}, "hybrid",
     "Two halves that meet exactly in the middle. Nobody ever finds the seam.", None),
    ("Lattice-Grown Bracers", "wrist", "leather", None, "int_caster", {"intellect": 3, "spirit": 1},
     {"spell_power": 2, "haste": 1}, "druid_caster",
     "Lattice crystal grown along tanned leather like frost on a window.", None),
    ("Shawl of Reflections", "back", "cloth", None, "int_caster", {"intellect": 3},
     {"spell_power": 2, "crit_chance_spell": 1}, "caster_crit",
     "It reflects whatever's in front of it, so its owner always looks a little like their enemy.", None),
    ("Choker of the Copy", "neck", "accessory", None, "agi_physical", {"agility": 3},
     {"attack_power": 2, "haste": 1}, "agility_haste",
     "A clear crystal on a black cord. Look into it and somebody very like you looks back.", None),
    ("Blank-Faced Band", "ring", "accessory", None, "int_caster", {"intellect": 3},
     {"spell_power": 2, "haste": 1}, "haste_caster",
     "Polished so smooth it has no reflection at all. Spells leave it faster.", None),
    ("Splitting Staff", "main_hand", None, "staff", "int_caster", {"intellect": 4, "spirit": 1},
     {"spell_power": 3, "crit_chance_spell": 1}, "caster_crit",
     "It forks at the head into two crystals that are slowly growing apart.", None),
    ("The Second Edge", "main_hand", None, "polearm", "agi_physical", {"agility": 4, "stamina": 1},
     {"attack_power": 2, "crit_chance_physical": 1}, "agility_crit",
     "A glaive with two blades, each a perfect copy of the other. Neither is the first.", None),
    ("Mirror-Ward", "off_hand", None, "shield", "str_int_hybrid", {"stamina": 3},
     {"block_value": 2, "defense_rating": 1}, "shield_tank",
     "A shield of polished lattice. Whoever strikes it sees themselves strike back.", None),
    ("Shard of the Self", "trinket", "accessory", None, "int_caster", {},
     {"spell_power": 3, "spell_penetration": 1}, "caster",
     "A splinter of the Counterpart that never stopped copying. It copies you now.",
     buff_proc("on_damage_cast", 10, 5, "gz_self_shard", "Twice Over", 3, {"damage_dealt_pct": 6},
               "Your damaging spells have a 10% chance to make you cast Twice Over: 6% more damage for 3 turns. "
               "Can't happen again for 5 turns.")),
]

HINGE_LOOT = [
    ("Hingepin Girdle", "waist", "plate", None, "str_int_hybrid", {"stamina": 3, "strength": 1},
     {"defense_rating": 2, "parry_rating": 1}, "tank",
     "Forged around a length of the Hinge's own bronze pin. It never quite stops turning.", None),
    ("Doorwarden's Bracers", "wrist", "plate", None, "str_physical", {"strength": 3, "stamina": 1},
     {"hit_rating": 1, "crit_chance_physical": 1}, "strength_hit",
     "Bronze guards from the antechamber's old wardens. The tiles on them are a pattern nobody's finished reading.",
     None),
    ("Mosaic-Tiled Belt", "waist", "mail", None, "agi_physical", {"agility": 3, "stamina": 1},
     {"attack_power": 2, "hit_rating": 1}, "agility_hit",
     "Small tiles of teal and ochre on mail links. Two are missing, and they were missing when you found it.", None),
    ("Threshold Cuffs", "wrist", "mail", None, "agi_int_hybrid", {"agility": 2, "intellect": 2, "stamina": 1},
     {"attack_power": 2, "mp5": 1}, "hunter",
     "Worn by whoever stood at the inner door before the door started keeping people.", None),
    ("Wraps of the Door-Kept", "wrist", "cloth", None, "int_caster", {"intellect": 3},
     {"spell_power": 2, "haste": 1}, "haste_caster",
     "Grey wrappings that came off one of the kept when it pulled free. They're cold, whatever you do.", None),
    ("Mantle-Weight Cloak", "back", "cloth", None, "agi_physical", {"agility": 3, "stamina": 1},
     {"dodge_rating": 1, "attack_power": 1}, "bear",
     "Heavy as a door curtain and almost as old. Blows sink into it and stay there.", None),
    ("Bronze Knuckle-Ring", "ring", "accessory", None, "str_physical", {"strength": 3, "stamina": 1},
     {"crit_chance_physical": 2}, "strength_crit",
     "A knuckle-plate off the Hinge's own fist, cut down small enough to wear.", None),
    ("Band of the Last Breath", "ring", "accessory", None, "spi_healer", {"intellect": 2, "spirit": 2},
     {"healing_power": 2, "mp5": 1}, "healer",
     "You'll swear it breathes when it's quiet. It's quietest when someone near you is dying.", None),
    ("The Hinge's Ruling", "main_hand", None, "sword_2h", "str_int_hybrid", {"strength": 3, "intellect": 2, "stamina": 1},
     {"spell_power": 1, "crit_chance_physical": 1}, "paladin_dps",
     "A bronze greatsword pulled from the doorframe it was set into. The frame didn't close after.", None),
    ("Keeper's Lantern Mace", "main_hand", None, "mace_1h", "spi_healer", {"intellect": 3, "spirit": 2},
     {"healing_power": 3}, "healer",
     "A caged violet lantern on a bronze haft. It lights the way back out, which is more than the Keeper did.", None),
    ("Tome of the Unread Mosaic", "off_hand", None, "tome", "int_caster", {"intellect": 3, "spirit": 1},
     {"spell_power": 2, "crit_chance_spell": 1}, "caster_crit",
     "Tiles pried off the antechamber wall and bound between bronze boards. Every caster reads them differently.", None),
    ("The Door's Patience", "trinket", "accessory", None, "str_int_hybrid", {"stamina": 3},
     {"defense_rating": 2}, "tank",
     "A shard of the inner door. It's waited a very long time, and it teaches you how.",
     buff_proc("on_damage_taken", 12, 6, "gz_door_patience", "Hold the Door", 3, {"armor_pct": 12},
               "When you're struck, a 12% chance to Hold the Door: 12% more armour for 3 turns. Can't happen again "
               "for 6 turns.")),
]

#: the trash's own epics (Kyle: "About 1 trash epic per boss")
TRASH_EPICS = [
    ("Crawler-Tooth Glaive", "ranged", None, "thrown", "agi_physical", {"agility": 3},
     {"attack_power": 2, "crit_chance_physical": 1}, "thrower",
     "Shaft Crawler teeth set in a throwing haft. They come back to the hand that threw them, mostly.", None),
    ("Echoing Locket", "neck", "accessory", None, "str_int_hybrid", {"strength": 2, "intellect": 2, "stamina": 1},
     {"spell_power": 1, "attack_power": 1}, "paladin_dps",
     "A sliver of Echo Shard in a bronze locket. It repeats the last thing you said, a heartbeat late.", None),
    ("Rag of the Hollowed Crew", "trinket", "accessory", None, "spi_healer", {},
     {"healing_power": 3, "mp5": 1}, "healer",
     "A crimson work rag, stiff with crystal dust. The crew tied them on each other's wounds.",
     {"trigger": "on_heal_cast", "chance": 12, "icd": 4,
      "apply_effect": {"effect_id": "gz_crew_rag", "name": "Patched Up", "effect_type": "hot", "duration": 3,
                       "heal_total": 0, "heal_power_coef": 1.4, "on_healed": True, "on_target": False},
      "describe": "Your heals have a 12% chance to leave the ally Patched Up, healing them again over 3 turns, "
                  "growing with your healing power. Can't happen again for 4 turns."}),
]

MATERIAL = {"item_id": "zero_glass", "name": "Zero-Glass", "rarity": "rare", "sell_price": 1200,
            "icon_id": "zero_glass",                       # sheet RM1 (claude/raid_materials_icon_prompt.md)
            "description": "Violet glass prised from the antechamber's walls. It's older than the Underdark around it, "
                           "and it's still warm."}


def _templates():
    """(armour value, weapon damage and speed) to borrow, from the game's item level 75 items."""
    armour, weapons = {}, {}
    for path in (ROOT / "data/loot").glob("*.json"):
        if path.name.startswith("raid_"):
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(data, dict):
            continue
        for _b, defs in data.items():
            if not isinstance(defs, list):
                continue
            for d in defs:
                if not isinstance(d, dict) or d.get("item_level") != ILVL:
                    continue
                if d.get("armor_value") and d.get("armor_type") and not d.get("weapon_type"):
                    armour.setdefault((d["slot"], d["armor_type"]), d["armor_value"])
                if d.get("weapon_type"):
                    weapons.setdefault(d["weapon_type"], d)
    return armour, weapons


#: armour by slot, as a share of the same armour type's chest (for a slot with no 75 example)
SLOT_SHARE = {"chest": 1.0, "legs": 1.0, "head": 0.82, "shoulder": 0.75, "hands": 0.62, "feet": 0.69,
              "waist": 0.56, "wrist": 0.44, "back": 0.16}
CHEST = {"cloth": 380, "leather": 760, "mail": 1220, "plate": 1465}


def _armour(slot, armour, table):
    """The armour an epic of this slot and type carries at 75, by the loot generator's own formula (bent past 60
    with the stats, entities/item_budget.gear_level), so it sits on the curve the audit checks."""
    if armour in (None, "accessory"):
        return 0
    from entities.item_budget import gear_level
    items = ROOT / "data/items"
    slots = json.loads((items / "slots.json").read_text(encoding="utf-8"))
    sd = slots["slots"].get(slot)
    if not sd or not sd.get("armor_slot"):
        return 0
    sw = slots["weight_tiers"][sd["weight_tier"]]
    atype = sd.get("armor_type_override") or armour
    am = json.loads((items / "armor_types.json").read_text(encoding="utf-8"))["armor_types"][atype]["armor_multiplier"]
    rm = json.loads((items / "rarity.json").read_text(encoding="utf-8"))["rarity_tiers"]["epic"]["stat_budget_multiplier"]
    return int(gear_level(ILVL, "epic") * 1.5 * am * sw * rm)


def _weapon(wtype, table):
    """Damage and speed for a weapon type at 75: a 75 of the same type if there is one, else the loot generator's."""
    if wtype in table:
        d = table[wtype]
        # its armour only comes along on a shield: a tank's sword in the table was handing 428 armour to every sword after it
        return {k: d[k] for k in ("weapon_damage_min", "weapon_damage_max", "attack_speed", "block_value",
                                  "armor_value") if d.get(k) and (k != "armor_value" or wtype == "shield")}
    from entities.loot_generator import LootGenerator
    lg = LootGenerator()
    for cls in ("Warrior", "Hunter", "Rogue", "Paladin", "Shaman", "Druid", "Priest", "Mage"):
        for _ in range(200):
            it = lg.generate_item_for_class(cls, ILVL, rarity="epic", player_level=60)
            if it is not None and it.weapon_type == wtype:
                out = {"weapon_damage_min": it.weapon_damage_min, "weapon_damage_max": it.weapon_damage_max,
                       "attack_speed": it.attack_speed}
                if it.block_value:
                    out["block_value"] = it.block_value
                if it.armor_value and wtype == "shield":
                    out["armor_value"] = it.armor_value
                return {k: v for k, v in out.items() if v}
    return {}


def make(row, table_a, table_w):
    from entities.item_budget import fit_to_curve
    name, slot, armour, weapon, template, primary, secondary, identity, flavour, proc = row
    scale = 20
    d = {"name": name, "slot": slot, "item_level": ILVL, "rarity": "epic",
         "armor_type": armour, "weapon_type": weapon, "stat_template": template,
         "primary_stats": {k: v * scale for k, v in primary.items()},
         "secondary_stats": {k: v * scale for k, v in secondary.items()},
         "armor_value": _armour(slot, armour, table_a), "required_level": 60,
         "sell_price": int(ILVL * 1.7 * 300), "flavor_text": flavour, "identity": identity}
    if weapon:
        d.update(_weapon(weapon, table_w))
        d.setdefault("armor_value", 0)
    if proc:
        d["proc"] = copy.deepcopy(proc)
    fit_to_curve(d, target=1.0)
    for group in ("primary_stats", "secondary_stats"):
        d[group] = {k: int(round(v)) for k, v in d[group].items() if v}
    return d


def build():
    table_a, table_w = _templates()
    out = {"_notes": "Gallery Zero, the Underdark raid (tools/build_gallery_zero_loot.py). Each boss drops "
                     "three of its twelve a kill, the Hinge two and the raid's T1 token; the trash has its own three "
                     "epics and Zero-Glass."}
    for boss, rows in ((SANNORETH, SANNORETH_LOOT), (COUNTERPART, COUNTERPART_LOOT), (HINGE, HINGE_LOOT)):
        out[boss] = [make(r, table_a, table_w) for r in rows]
    out["_trash_epics"] = [make(r, table_a, table_w) for r in TRASH_EPICS]
    out["_material"] = MATERIAL
    names = [d["name"] for k, v in out.items() if isinstance(v, list) for d in v]
    if len(names) != len(set(names)):
        raise SystemExit("two Gallery Zero items share a name")
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    # the T1 tokens: one guaranteed each kill, its slot from the boss's pair and its armour type from all four
    tok = json.loads(TOKENS.read_text(encoding="utf-8"))
    for boss, slots in TOKEN_SLOTS.items():
        tok["bosses"][boss] = {"tier": "T1", "slots": slots, "guaranteed": True,
                               "types": ["plate", "mail", "leather", "cloth"]}
    for boss in NO_TOKEN:
        tok["bosses"].pop(boss, None)
    TOKENS.write_text(json.dumps(tok, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Gallery Zero loot: {sum(len(v) for k, v in out.items() if isinstance(v, list))} items written")


if __name__ == "__main__":
    build()
