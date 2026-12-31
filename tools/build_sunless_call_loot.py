#!/usr/bin/env python3
"""The Sunless Call's loot (claude/raid_tier1_design.md). Idempotent.

    PYTHONPATH=. python3 tools/build_sunless_call_loot.py

Built the way Gallery Zero's is (tools/build_gallery_zero_loot.py, whose helpers this borrows): twelve pieces a boss,
three of them a kill (two and the raid's one T1 token off the Shadow), five trash epics, and Stormtide Pearl, the raid's material. Kyle:
"About 12 drops per boss. About 1 trash epic per boss", "I don't want the same generic weapon or armor over and over",
and "dont pigeon hole people". So every boss's twelve spread across tanks, healers, casters and physical damage, and
the raid covers all eleven gear niches between them.

Procs keep up with gear: each is a percentage buff (damage dealt, healing done, damage taken), with its chance and
its cooldown in the text (the loot rules).

Everything here comes from the crossing and what's under it: the hired boat and the Chorus that sang at it, the naga
holding the rim, the wrecks the Hand pulled down, the naga's temple, and at the bottom the black stone of the one they
were calling, which isn't what they think it is.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

from tools.build_gallery_zero_loot import buff_proc, make, _templates  # noqa: E402

OUT = ROOT / "data/loot/raid_sunless_call_loot.json"
TOKENS = ROOT / "data/items/set_tokens.json"
CHORUS, SSARATH, HAND = "The Chorus of Nine", "Tidewarden Ssarath", "The Drowning Hand"
YSANDRA, SHADOW = "High Tidecaller Ysandra", "Shadow of Tethys"

#: THE T1 TOKEN (Kyle, 13 Dec 2026): "One token drops from Tethys", and only from him, one slot a raid across the
#: four T1 raids. He carries the shoulders, guaranteed, its armour type rolled from all four. The other four drop
#: three of their own a kill instead (entities/boss_loot).
TOKEN_SLOTS = {SHADOW: ["shoulder"]}
NO_TOKEN = [CHORUS, SSARATH, HAND, YSANDRA]


def pct(trigger, chance, icd, eid, name, turns, key, value, text):
    return buff_proc(trigger, chance, icd, eid, name, turns, {key: value}, text)


#: (name, slot, armour, weapon, template, primary, secondary, identity, flavour, proc)
CHORUS_LOOT = [
    ("Sash of the Low Voice", "waist", "cloth", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "haste": 1}, "haste_caster",
     "It hums when the sea is close. On the boat home it never stopped.", None),
    ("Bracers of the Held Note", "wrist", "plate", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"healing_power": 2, "spirit": 1}, "plate_healer",
     "Whoever wore these held the boat together with one hand and the wounded with the other.", None),
    ("Deckhand's Lashing Belt", "waist", "leather", None, "agi_physical", {"agility": 3, "stamina": 2},
     {"hit_rating": 1, "attack_power": 2}, "agility_hit",
     "Tarred rope, knotted the way Cinderwharf sailors knot it. It held a man to the mast through the whole song.",
     None),
    ("Cord of the Rail", "waist", "mail", None, "agi_int_hybrid", {"agility": 2, "intellect": 2, "stamina": 1},
     {"attack_power": 2, "spell_power": 1}, "enhancement",
     "Cut from the boat's rail after the third wave came over it. The salt never washed out.", None),
    ("Wristwraps of the Broken Voice", "wrist", "leather", None, "int_caster", {"intellect": 3, "spirit": 1},
     {"spell_power": 2, "crit_chance_spell": 1}, "druid_caster",
     "The siren's own wrappings, cracked and stiff. They still twitch when someone sings.", None),
    ("Siren-Scale Mantle", "back", "cloth", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "spell_penetration": 1}, "caster_pen",
     "Grey scales that shimmer green when you aren't looking at them directly.", None),
    ("Choker of Nine Notes", "neck", "accessory", None, "spi_healer", {"intellect": 2, "spirit": 2, "stamina": 1},
     {"healing_power": 2}, "healer",
     "Nine little shells on a cord, each one a different pitch. Eight of them are cracked.", None),
    ("Band of the Hired Boat", "ring", "accessory", None, "str_physical", {"strength": 3, "stamina": 2},
     {"hit_rating": 1}, "strength_hit",
     "The boatman's own ring, paid over as a deposit. He never came back to ask for it.", None),
    ("Crossing Gaff", "main_hand", None, "polearm", "str_physical", {"strength": 4, "stamina": 2},
     {"crit_chance_physical": 1, "attack_power": 2}, "strength_crit",
     "A boat hook with an edge ground onto it partway through the fight. It did the job.", None),
    ("Shell-Knife of the High Voice", "main_hand", None, "dagger", "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 3, "haste": 1}, "caster_dagger",
     "Thin as a fin and sharp as the note it was named for.", None),
    ("Spyglass of the North Jetty", "ranged", None, "gun", "agi_physical", {"agility": 3, "stamina": 1},
     {"attack_power": 2, "crit_chance_physical": 1}, "agility_crit",
     "A long brass glass with a barrel fitted under it. You can see what you're shooting at a mile off.", None),
    ("Ninth Note", "trinket", "accessory", None, "int_caster", {},
     {"spell_power": 3, "crit_chance_spell": 1}, "caster",
     "A siren's last note, caught in a shell before it could finish. Hold it to your ear and it goes on singing.",
     pct("on_damage_cast", 10, 5, "sun_ninth_note", "The Note Holds", 3, "damage_dealt_pct", 6,
         "Your spells have a 10% chance to make The Note Hold: 6% more damage for 3 turns. Can't happen again for "
         "5 turns.")),
]

SSARATH_LOOT = [
    ("Tidewarden's Girdle", "waist", "plate", None, "str_int_hybrid", {"stamina": 3, "strength": 1},
     {"defense_rating": 2, "block_value": 1}, "tank",
     "Naga gold over black coral. Ssarath had it made for a waist twice the width of yours.", None),
    ("Lip-Guard Vambraces", "wrist", "plate", None, "str_physical", {"strength": 3, "stamina": 1},
     {"crit_chance_physical": 1, "hit_rating": 1}, "strength_crit",
     "Worn by the guard who held the Lip. The trident marks on them aren't his.", None),
    ("Myrmidon Coral Belt", "waist", "mail", None, "agi_physical", {"agility": 3, "stamina": 1},
     {"attack_power": 2, "haste": 1}, "agility_haste",
     "Plates of coral grown together and filed flat. It's lighter than it looks.", None),
    ("Wavecaller's Cuffs", "wrist", "mail", None, "int_caster", {"intellect": 3, "spirit": 1},
     {"healing_power": 2, "mp5": 1}, "mail_healer",
     "They're cold and wet every morning, whatever you dry them on.", None),
    ("Ringed Scale Bindings", "wrist", "leather", None, "agi_int_hybrid", {"agility": 2, "intellect": 2,
                                                                          "stamina": 1},
     {"attack_power": 1, "healing_power": 1}, "hybrid",
     "Ringed scales sewn on leather. Its maker couldn't decide between a fighter and a healer, so they made it "
     "for both.", None),
    ("Drape of the Lip", "back", "cloth", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "crit_chance_spell": 1}, "caster_crit",
     "A war banner off the Lip, cut down and hemmed. The naga's sigil is still on the back.", None),
    ("Pendant of the Tide Drum", "neck", "accessory", None, "spi_healer", {"intellect": 2, "spirit": 2},
     {"healing_power": 2, "haste": 1}, "healer_haste",
     "A drumhead's centre stone. Wear it and you'll keep time without trying.", None),
    ("Signet of the Rim", "ring", "accessory", None, "int_caster", {"intellect": 3},
     {"spell_power": 2, "hit_rating": 1}, "caster_hit",
     "Ssarath sealed his orders with this. Every order said the same thing: nobody gets over the edge.", None),
    ("Ssarath's Barbed Trident", "main_hand", None, "polearm", "agi_physical", {"agility": 4, "stamina": 2},
     {"crit_chance_physical": 2, "attack_power": 1}, "agility_crit",
     "Three barbed tines in naga gold. It doesn't come out of what it goes into without a fight.", None),
    ("Breakwater Bulwark", "off_hand", None, "shield", "str_int_hybrid", {"stamina": 3, "strength": 1},
     {"block_value": 2, "parry_rating": 1}, "shield_tank",
     "Cut from a Breakwater Golem's chest. It still turns waves aside on its own.", None),
    ("Coral-Hilted Cutlass", "main_hand", None, "sword_1h", "str_physical", {"strength": 3, "stamina": 1},
     {"attack_power": 2, "haste": 1}, "strength_haste",
     "A naga officer's sword, short enough to use in a crowd. The rim was always crowded.", None),
    ("Ssarath's Battle-Drum", "trinket", "accessory", None, "str_physical", {},
     {"attack_power": 3, "crit_chance_physical": 1}, "physical",
     "Small enough to hang off a belt, and loud enough to march a whole camp to the edge.",
     pct("on_crit", 15, 6, "sun_battle_drum", "Drum the Advance", 3, "damage_dealt_pct", 6,
         "Your critical strikes have a 15% chance to Drum the Advance: 6% more damage for 3 turns. Can't happen "
         "again for 6 turns.")),
]

HAND_LOOT = [
    ("Drowned Bosun's Belt", "waist", "leather", None, "agi_physical", {"agility": 3, "stamina": 1},
     {"dodge_rating": 1, "attack_power": 2}, "bear",
     "It came up off a drowned bosun, still buckled. The Hand had let him go.", None),
    ("Salvager's Wristguards", "wrist", "plate", None, "str_int_hybrid", {"stamina": 3, "strength": 1},
     {"defense_rating": 2}, "tank",
     "Diving gauntlets with the hands cut off. Someone went down for the wrecks and came back without them.", None),
    ("Wreck-Diver's Cord", "waist", "cloth", None, "spi_healer", {"intellect": 2, "spirit": 2},
     {"healing_power": 3}, "healer",
     "A diver's safety line, knotted round a waist. It's still tied to nothing at the other end.", None),
    ("Drowned Navigator's Belt", "waist", "plate", None, "str_physical", {"strength": 3, "stamina": 1},
     {"hit_rating": 1, "crit_chance_physical": 1}, "strength_hit",
     "Charts in a waterproof pouch, every one of them ending at the vortex.", None),
    ("Bracers of the Last Breath", "wrist", "cloth", None, "int_caster", {"intellect": 3},
     {"spell_power": 2, "crit_chance_spell": 1}, "caster_crit",
     "Silver, with one bubble trapped in each. Nobody knows how it got in there.", None),
    ("Pull-Rope Cloak", "back", "cloth", None, "agi_physical", {"agility": 3, "stamina": 1},
     {"attack_power": 2, "crit_chance_physical": 1}, "agility_crit",
     "Sailcloth from a ship the Hand dragged under. It dries out and then it's wet again.", None),
    ("Locket of the Undertow", "neck", "accessory", None, "str_int_hybrid", {"stamina": 3, "strength": 1},
     {"dodge_rating": 1, "defense_rating": 1}, "tank",
     "A locket full of seawater. Open it and it doesn't spill.", None),
    ("Ring of the Second Surfacing", "ring", "accessory", None, "agi_physical", {"agility": 3},
     {"haste": 1, "attack_power": 2}, "agility_haste",
     "Found on a hand that came back up. Only the hand.", None),
    ("Anchor-Chain Maul", "main_hand", None, "mace_2h", "str_int_hybrid", {"strength": 3, "intellect": 2,
                                                                         "stamina": 1},
     {"crit_chance_physical": 1, "spell_power": 1}, "paladin_dps",
     "An anchor's crown on a length of its own chain, hafted for a pair of hands. The Hand couldn't hold onto it.",
     None),
    ("Wreckwood Staff", "main_hand", None, "staff", "int_caster", {"intellect": 3, "spirit": 1, "stamina": 1},
     {"healing_power": 2, "mp5": 1}, "druid_healer",
     "A spar off a sunken hull, still sprouting barnacles. They open and close as you heal.", None),
    ("The Drowned Ledger", "off_hand", None, "tome", "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "haste": 1}, "haste_caster",
     "A shipping ledger, every page swollen and unreadable but the last: a list of everyone aboard.", None),
    ("Heart of the Undertow", "trinket", "accessory", None, "str_int_hybrid", {"stamina": 3},
     {"defense_rating": 2}, "tank",
     "A knot of water that holds its shape in your hand. Press on it and it presses back harder.",
     pct("on_damage_taken", 12, 6, "sun_undertow_heart", "Hold Your Ground", 3, "physical_damage_taken_pct", -8,
         "When you're hit, a 12% chance to Hold Your Ground: 8% less physical damage taken for 3 turns. Can't "
         "happen again for 6 turns.")),
]

YSANDRA_LOOT = [
    ("Tidecaller's Sash", "waist", "cloth", None, "int_caster", {"intellect": 3, "spirit": 1},
     {"spell_power": 2, "hit_rating": 1}, "caster_hit",
     "Woven with the summoning's words, round and round. They don't mean what she thought they meant.", None),
    ("Acolyte's Pearl Belt", "waist", "plate", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"healing_power": 2, "crit_chance_spell": 1}, "plate_healer",
     "Black pearls, each one a prayer that was never answered.", None),
    ("Hymnal Wraps", "wrist", "mail", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "crit_chance_spell": 1}, "mail_caster",
     "Strips of a hymnal, wound tight. The verses are in naga, and every one of them has been crossed out and "
     "rewritten.", None),
    ("Bindings of the Wrong God", "wrist", "plate", None, "str_int_hybrid", {"strength": 2, "intellect": 2,
                                                                           "stamina": 1},
     {"attack_power": 1, "spell_power": 1}, "paladin_dps",
     "Gold cuffs cast for an idol's four arms. They fit two of yours.", None),
    ("Wavecrest Belt of the Temple", "waist", "mail", None, "agi_int_hybrid", {"agility": 2, "intellect": 2,
                                                                             "stamina": 1},
     {"attack_power": 2, "mp5": 1}, "hunter",
     "The temple guard's belt, with loops for a bow and a hymnal both.", None),
    ("Shroud of the Crown Mould", "back", "cloth", None, "spi_healer", {"intellect": 2, "spirit": 2},
     {"healing_power": 2, "mp5": 1}, "healer",
     "The cloth they laid over the crown's mould while it cooled. The crown's shape is still pressed into it.",
     None),
    ("Pearl of the Second Altar", "neck", "accessory", None, "int_caster", {"intellect": 3},
     {"spell_power": 2, "crit_chance_spell": 1}, "caster_crit",
     "One of the altar's pearls, prised loose. It's the only one that didn't crack.", None),
    ("Ysandra's Seal", "ring", "accessory", None, "spi_healer", {"intellect": 2, "spirit": 2},
     {"healing_power": 2, "haste": 1}, "healer_haste",
     "She wore this to every summoning. Her finger had worn a groove in the gold.", None),
    ("Sunless Tidecaller's Scepter", "main_hand", None, "mace_1h", "spi_healer", {"intellect": 3, "spirit": 2},
     {"healing_power": 3}, "healer",
     "The head is a closed shell. On the bad nights it opens.", None),
    ("Temple Guard's Glaive", "main_hand", None, "polearm", "str_physical", {"strength": 4, "stamina": 2},
     {"hit_rating": 1, "attack_power": 2}, "strength_hit",
     "A long naga blade on a black coral pole. The temple guards carried them crossed at the altar.", None),
    ("Totem of the Calling Tide", "ranged", None, "totem", "agi_int_hybrid", {"agility": 2, "intellect": 2,
                                                                             "stamina": 1},
     {"attack_power": 2, "spell_power": 2}, "enhancement",
     "A carved naga totem, the tide in its mouth. Shamans who carry it say it pulls toward the deep.",
     pct("on_crit", 12, 6, "sun_calling_tide", "The Tide Comes In", 3, "damage_dealt_pct", 5,
         "Your critical strikes have a 12% chance to bring The Tide In: 5% more damage for 3 turns. Can't happen "
         "again for 6 turns.")),
    ("Vial of the Answered Hymn", "trinket", "accessory", None, "spi_healer", {},
     {"healing_power": 3, "mp5": 1}, "healer",
     "Water from the altar's basin. When Ysandra fell, it stopped being black.",
     pct("on_heal_cast", 12, 5, "sun_answered_hymn", "Answered", 3, "healing_done_pct", 8,
         "Your heals have a 12% chance to be Answered: 8% more healing for 3 turns. Can't happen again for 5 "
         "turns.")),
]

SHADOW_LOOT = [
    ("Girdle of the Weight", "waist", "leather", None, "str_physical", {"strength": 3, "stamina": 2},
     {"crit_chance_physical": 1, "hit_rating": 1}, "strength_crit",
     "Black hide that doesn't stretch and doesn't give. It feels heavier the longer you wear it.", None),
    ("Bracers of Pressed Stone", "wrist", "leather", None, "spi_healer", {"intellect": 2, "spirit": 2},
     {"healing_power": 3}, "druid_healer",
     "Stone from the floor of the Hush, pressed so thin it bends.", None),
    ("Carapace Belt of the Deep", "waist", "mail", None, "int_caster", {"intellect": 3, "spirit": 1},
     {"healing_power": 2, "crit_chance_spell": 1}, "mail_healer",
     "Plates of black shell with a green sheen under it, like a beetle's back.", None),
    ("Silenced Bindings", "wrist", "mail", None, "agi_int_hybrid", {"agility": 2, "intellect": 2, "stamina": 1},
     {"attack_power": 2, "haste": 1}, "hunter_haste",
     "Cut from the bell rope in the Hush. The bell hasn't rung since he came.", None),
    ("Wristguards of the Sunless", "wrist", "leather", None, "int_caster", {"intellect": 3, "stamina": 1},
     {"spell_power": 2, "hit_rating": 1}, "druid_caster",
     "Nothing grows down there, and these are the only things that ever did.", None),
    ("Mantle of the Dark Water", "back", "cloth", None, "int_caster", {"intellect": 3},
     {"spell_power": 2, "haste": 1}, "haste_caster",
     "Black and heavy, and it doesn't move when you move. It sits on you like deep water.", None),
    ("Collar of Silence", "neck", "accessory", None, "spi_healer", {"intellect": 3, "spirit": 1},
     {"healing_power": 2, "mp5": 1}, "healer",
     "A flat black collar. Put it on and you can't hear your own heart.", None),
    ("Ring of the Unmade Mould", "ring", "accessory", None, "str_int_hybrid", {"stamina": 3},
     {"parry_rating": 1, "defense_rating": 1}, "tank",
     "Gold from the naga's crown, after it slid off his head. It's been crushed into a ring.", None),
    ("Weight of the Sea", "main_hand", None, "mace_2h", "str_physical", {"strength": 4, "stamina": 2},
     {"crit_chance_physical": 2, "attack_power": 1}, "strength_crit",
     "A block of black stone on a haft. It's heavier than it has any right to be, and it falls like it's being "
     "pushed.", None),
    ("Staff of the Lightless Floor", "main_hand", None, "staff", "int_caster", {"intellect": 4, "stamina": 1},
     {"spell_power": 3, "crit_chance_spell": 1}, "caster_crit",
     "Black column stone, carved by nobody. Light doesn't go into it and doesn't come back out.", None),
    ("Diving Beetle's Edge", "main_hand", None, "sword_1h", "agi_physical", {"agility": 3, "stamina": 1},
     {"attack_power": 2, "hit_rating": 1}, "agility_hit",
     "A curved length of shell, edged like a blade. Under the water it cuts without slowing.", None),
    ("Silence of the Deep", "trinket", "accessory", None, "agi_physical", {},
     {"attack_power": 3, "haste": 1}, "physical",
     "A stone from the Hush that makes no sound when you drop it. Everything round it goes still.",
     pct("on_crit", 15, 6, "sun_quiet_below", "The Quiet", 3, "damage_dealt_pct", 7,
         "Your critical strikes have a 15% chance to bring The Quiet: 7% more damage for 3 turns. Can't happen "
         "again for 6 turns.")),
]

TRASH_EPICS = [
    ("Spume-Glass Wand", "ranged", None, "wand", "int_caster", {"intellect": 2, "stamina": 1},
     {"spell_power": 3, "crit_chance_spell": 1}, "caster_crit",
     "A shard of hardened sea foam. It fizzes when it fires.", None),
    ("Shoal-Glass Throwing Fins", "ranged", None, "thrown", "agi_physical", {"agility": 3},
     {"attack_power": 2, "haste": 1}, "thrower",
     "Glassfin scales, filed and balanced. They come back to the water if you miss.", None),
    ("Angler's Lure Lantern", "off_hand", None, "tome", "spi_healer", {"intellect": 2, "spirit": 2},
     {"healing_power": 3}, "healer",
     "The Angler's light, still glowing in a little cage. Hold it up and the hurt come to you.", None),
    ("Matriarch's Brood-Shell", "off_hand", None, "shield", "agi_physical", {"agility": 3, "stamina": 2},
     {"dodge_rating": 1, "attack_power": 2}, "tinker_shield",
     "A shell her young grew up under. It's light enough to swing with.", None),
    ("Drowner's Last Bubble", "trinket", "accessory", None, "int_caster", {},
     {"spell_power": 3, "haste": 1}, "caster",
     "A bubble caught in clear resin, the last breath of someone the Hush took.",
     pct("on_damage_cast", 10, 5, "sun_last_bubble", "One More Breath", 3, "damage_dealt_pct", 5,
         "Your spells have a 10% chance to give you One More Breath: 5% more damage for 3 turns. Can't happen "
         "again for 5 turns.")),
]

MATERIAL = {"item_id": "stormtide_pearl", "name": "Stormtide Pearl", "rarity": "rare", "sell_price": 1200,
            "icon_id": "stormtide_pearl",                  # sheet RM1 (claude/raid_materials_icon_prompt.md)
            "description": "A pearl from the vortex, grey as a storm cloud. Hold it up and there's lightning moving "
                           "inside it."}


def build():
    table_a, table_w = _templates()
    out = {"_notes": "The Sunless Call, the Tempest raid (tools/build_sunless_call_loot.py). Each boss drops three of "
                     "its twelve a kill, the Shadow two and the raid's T1 token; the trash has its own five epics and Stormtide "
                     "Pearl."}
    for boss, rows in ((CHORUS, CHORUS_LOOT), (SSARATH, SSARATH_LOOT), (HAND, HAND_LOOT),
                       (YSANDRA, YSANDRA_LOOT), (SHADOW, SHADOW_LOOT)):
        out[boss] = [make(r, table_a, table_w) for r in rows]
    out["_trash_epics"] = [make(r, table_a, table_w) for r in TRASH_EPICS]
    out["_material"] = MATERIAL
    names = [d["name"] for k, v in out.items() if isinstance(v, list) for d in v]
    if len(names) != len(set(names)):
        raise SystemExit("two Sunless Call items share a name")
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tok = json.loads(TOKENS.read_text(encoding="utf-8"))
    for boss, slots in TOKEN_SLOTS.items():
        tok["bosses"][boss] = {"tier": "T1", "slots": slots, "guaranteed": True,
                               "types": ["plate", "mail", "leather", "cloth"]}
    for boss in NO_TOKEN:
        tok["bosses"].pop(boss, None)
    TOKENS.write_text(json.dumps(tok, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"The Sunless Call loot: {sum(len(v) for k, v in out.items() if isinstance(v, list))} items written")


if __name__ == "__main__":
    build()
