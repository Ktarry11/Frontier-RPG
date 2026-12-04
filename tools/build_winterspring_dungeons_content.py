#!/usr/bin/env python3
"""Winterspring's two dungeons: creatures, fighting kits, encounter tables, zone levels and boss loot. Idempotent.

    PYTHONPATH=. python3 tools/build_winterspring_dungeons_content.py

The maps are tools/handbuilt_winterspring_dungeons.py; the bosses are docs/winterspring_dungeon_boss_prompts.md, and
their pictures Kyle's WD1 sheet (4 Dec 2026). Kyle: "58-60 and 60 - both with heroics too".

    MAZTHORIL           Frostwarden Ylthas 58 | The Shardmother 59 | Arcanist Neltheria 59 (the floor's last)
      THE DEEP LAIR     Hoardkeeper Rimescale 60 | Azurmaw, Eldest of Mazthoril 60 (the last)
    DARKWHISPER GORGE   Gatewarden Zhaarok 60 | The Whisperer 60 | Grothak the Pit-Fed 60 (the floor's last)
      THE RIFT          The Bound Watcher 60 | Lord Ixarath, Breaker of Seals 60 (the last)

THE NUMBERS are the Drowned Palace's (the 54-60 band): boss basic 10L - 200, trash basic 4L - 10, boss health 2.5 a
boss and 2.8 the last of a floor. Every boss carries something dangerous (tools/qa_dungeon_boss_turns.py).

LOOT. Four items a boss, item level = boss level + 3, spread over every armour type and the six stat templates.

REPUTATION. Every boss kill pays Everlook (tools/build_everlook.py writes the faction's dungeon_rep), the road to
exalted.
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, dmg, dot, debuff, buff, loot_audit)
from tools.build_plaguelands_dungeons_content import (  # noqa: E402
    opener, phase, stun_hit, shell, heal, last_gasp, hit_with)
from tools import handbuilt_winterspring_dungeons as WD  # noqa: E402

LOOT = ROOT / "data/loot/winterspring_dungeons_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
M1, M2, D1, D2 = WD.MAZ, WD.LAIR, WD.DWG, WD.RIFT
ZONE_LEVELS = {M1: [58, 60], M2: [59, 60], D1: [60, 60], D2: [60, 60]}


def B(level):
    return 10 * level - 200


def T(level):
    return 4 * level - 10


#: name -> (template, lo, hi, boss multiplier or None, sprite, floors it walks)
ROSTER = {
    # ---- Mazthoril: the blue flight and what guards its caves
    "Mazthoril Frostguard":       ("humanoid_warrior", 58, 60, None, "az_blue_dragonspawn", (M1, M2)),
    "Azure Spellweaver":          ("humanoid_caster", 58, 60, None, "az_mana_wyrm_leader", (M1, M2)),
    "Mazthoril Crystal Guardian": ("elemental_bruiser", 59, 60, None, "sk_crystal_elemental", (M1, M2)),
    "Rime Elemental":             ("elemental_caster", 58, 60, None, "elemental_water", (M1, M2)),
    "Clutch Whelp":               ("beast_fast", 58, 60, None, "az_blue_whelp", (M1, M2)),
    "Hoard Drake":                ("beast_large", 60, 60, None, "az_blue_drake", (M2,)),
    "Frostwarden Ylthas":         ("humanoid_warrior", 58, 58, 2.5, "wd_frostwarden_ylthas", (M1,)),
    "The Shardmother":            ("elemental_bruiser", 59, 59, 2.5, "wd_shardmother", (M1,)),
    "Arcanist Neltheria":         ("humanoid_caster", 59, 59, 2.8, "wd_arcanist_neltheria", (M1,)),
    "Hoardkeeper Rimescale":      ("beast_large", 60, 60, 2.5, "wd_hoardkeeper_rimescale", (M2,)),
    "Azurmaw, Eldest of Mazthoril": ("beast_large", 60, 60, 2.8, "wd_azurmaw", (M2,)),
    # ---- Darkwhisper Gorge: the demons walking out through the broken seal
    "Seal-Breaker Felguard":      ("humanoid_warrior", 60, 60, None, "fw_felguard", (D1, D2)),
    "Whispering Eredar":          ("demon_caster", 60, 60, None, "az_eredar_warlock", (D1, D2)),
    "Rift Imp":                   ("demon_caster", 60, 60, None, "imp_2", (D1, D2)),
    "Pit Felhound":               ("demon_hound", 60, 60, None, "az_felhound", (D1, D2)),
    "Rift Doomguard":             ("humanoid_warrior", 60, 60, None, "doomguard_2", (D1, D2)),
    "Fallen Watcher":             ("undead_warrior", 60, 60, None, "az_ghost_guard", (D2,)),
    "Gatewarden Zhaarok":         ("humanoid_warrior", 60, 60, 2.5, "wd_gatewarden_zhaarok", (D1,)),
    "The Whisperer":              ("demon_caster", 60, 60, 2.5, "wd_the_whisperer", (D1,)),
    "Grothak the Pit-Fed":        ("beast_large", 60, 60, 2.8, "wd_grothak", (D1,)),
    "The Bound Watcher":          ("undead_warrior", 60, 60, 2.5, "wd_bound_watcher", (D2,)),
    "Lord Ixarath, Breaker of Seals": ("humanoid_warrior", 60, 60, 2.8, "wd_lord_ixarath", (D2,)),
}
BOSSES = [n for n, r in ROSTER.items() if r[3]]
FINALS = {M2: "Azurmaw, Eldest of Mazthoril", D2: "Lord Ixarath, Breaker of Seals"}


def summon(name, creature, cooldown, max_alive, max_casts):
    return dict(name=name, kind="summon", amount=0, cooldown=cooldown, mana_cost=0,
                summon={"name": creature, "template": ROSTER[creature][0], "kit": kit_slug(creature),
                        "count": 1, "level_offset": -1, "max_alive": max_alive, "max_casts": max_casts})


def boss_kit(level, school, basic, second, heavy, spread, mechanic, phase_name, *, signature, aoe=True, extra=()):
    b = B(level)
    kit = [opener(basic, b, school), dmg(second, int(b * 0.88), cooldown=4, school=school),
           dmg(heavy, int(b * 1.3), cooldown=4, school=school)]
    kit.append(dmg(spread, int(b * 0.68), cooldown=5, school=school, is_aoe=True) if aoe
               else dot(spread, int(b * 0.36), 5, 4, school=school))
    if mechanic:
        kit.append(mechanic)
    kit.extend(extra)
    kit.extend(signature)
    kit.append(phase(phase_name, level, school))
    return kit


def kits():
    k = {}
    t = T
    # ---- Mazthoril's trash
    k["Mazthoril Frostguard"] = [dmg("Warding Glaive", t(60)), dmg("Frost Sweep", int(t(60) * 0.64), cooldown=5,
                                                                   school="frost", is_aoe=True),
                                 buff("Dragonscale Ward", 6, 3, {"armor": 240})]
    k["Azure Spellweaver"] = [dmg("Arcane Bolt", t(60), school="arcane"),
                              dmg("Arcane Explosion", int(t(60) * 0.64), cooldown=5, school="arcane", is_aoe=True),
                              debuff("Spellweave", 5, 3, {"haste": -15}, school="arcane")]
    k["Mazthoril Crystal Guardian"] = [dmg("Crystal Fist", t(60) + 10, school="arcane"),
                                       dmg("Shard Burst", int(t(60) * 0.64), cooldown=5, school="arcane", is_aoe=True),
                                       stun_hit("Encase", int(t(60) * 0.6), cooldown=6, school="frost")]
    k["Rime Elemental"] = [dmg("Rime Bolt", t(60), school="frost"),
                           dot("Frostbite", int(t(60) * 0.26), 4, 3, school="frost", dispel_type="magic"),
                           debuff("Numbing Cold", 5, 3, {"haste": -12}, school="frost")]
    k["Clutch Whelp"] = [dmg("Frost Bite", t(59), school="frost"), dmg("Frost Breath", int(t(59) * 0.86), cooldown=3,
                                                                        school="frost"),
                         debuff("Chilled", 5, 3, {"agility": -30}, school="frost")]
    k["Hoard Drake"] = [dmg("Azure Claw", t(60) + 10), dmg("Frost Breath", int(t(60) * 0.64), cooldown=5,
                                                           school="frost", is_aoe=True),
                        buff("Hoard Rage", 6, 3, {"attack_power": 50})]
    # ---- Darkwhisper's trash
    k["Seal-Breaker Felguard"] = [dmg("Fel Axe", t(60), school="fire"), dmg("Cleave", int(t(60) * 0.64), cooldown=5,
                                                                            is_aoe=True),
                                  buff("Fel Armor", 6, 3, {"armor": 240})]
    k["Whispering Eredar"] = [dmg("Shadow Bolt", t(60), school="shadow"),
                              dot("Whispered Curse", int(t(60) * 0.26), 4, 3, school="shadow", dispel_type="curse"),
                              heal("Dark Mending", int(t(60) * 1.4))]
    k["Rift Imp"] = [dmg("Firebolt", t(59), school="fire"), dmg("Fire Burst", int(t(59) * 0.64), cooldown=5,
                                                                school="fire", is_aoe=True),
                     dot("Immolate", int(t(59) * 0.26), 4, 3, school="fire", dispel_type="magic")]
    k["Pit Felhound"] = [dmg("Fel Bite", t(60), school="fire"), dmg("Lunge", int(t(60) * 0.86), cooldown=3),
                         debuff("Mana Snap", 5, 3, {"intellect": -40}, school="arcane")]
    k["Rift Doomguard"] = [dmg("Doom Blade", t(60) + 10, school="fire"),
                           dmg("War Stomp", int(t(60) * 0.64), cooldown=5, is_aoe=True),
                           stun_hit("Cripple", int(t(60) * 0.6), cooldown=6, school="shadow")]
    k["Fallen Watcher"] = [dmg("Moonglaive", t(60)), dmg("Glaive Toss", int(t(60) * 0.64), cooldown=5, is_aoe=True),
                           debuff("Bound to the Seal", 5, 3, {"haste": -15}, school="shadow")]
    # ---- Mazthoril's bosses
    k["Frostwarden Ylthas"] = boss_kit(          # the gate's warden: runes on the floor you mustn't stand on
        58, "frost", "Warden's Glaive", "Frost Rune", "Glaive Arc", "Runes Underfoot",
        stun_hit("Rune of Binding", int(B(58) * 0.7), cooldown=6, school="frost"), "The Gate Holds",
        extra=[summon("Frostguard, to Me", "Mazthoril Frostguard", 5, 2, 4)],
        signature=[dmg("Every Rune at Once", int(B(58) * 1.2), cooldown=6, school="frost", is_aoe=True),
                   last_gasp("Shatter the Floor", 58, "frost")])
    k["The Shardmother"] = boss_kit(             # shatters into shards and pulls them back
        59, "arcane", "Crystal Fist", "Shard Spray", "Crystal Crush", "Shatter",
        stun_hit("Encased in Crystal", int(B(59) * 0.7), cooldown=6, school="frost"), "Pulled Back Together",
        extra=[shell("Reform", 6, 3, int(B(59) * 1.3), school="arcane")],
        signature=[dmg("Thousand Shards", int(B(59) * 1.2), cooldown=6, school="arcane", is_aoe=True),
                   dot("Splinters", int(B(59) * 0.5), 5, 4, dispel_type="bleed")])
    k["Arcanist Neltheria"] = boss_kit(          # a dragon in a mage's shape, until she stops pretending
        59, "arcane", "Arcane Lance", "Frostfire Bolt", "Ley Burst", "Arcane Storm",
        hit_with("Spell Shackle", int(B(59) * 0.7), {"haste": -15, "spell_power": -40}, 3, school="arcane", cooldown=5),
        "She Stops Pretending",
        extra=[heal("Drink the Ley", int(B(59) * 1.2), cooldown=6, school="arcane")],
        signature=[dmg("Dragon's Breath", int(B(59) * 1.3), cooldown=6, school="frost", is_aoe=True),
                   dmg("Claw Under the Sleeve", int(B(59) * 2.0), cooldown=6),
                   last_gasp("The Full Dragon", 59, "arcane", mult=1.7)])
    k["Hoardkeeper Rimescale"] = boss_kit(       # buries you in coins and ice
        60, "frost", "Old Claws", "Frost Breath", "Tail Sweep", "Coin Avalanche",
        stun_hit("Buried in Gold", int(B(60) * 0.7), cooldown=6), "Not One Coin",
        extra=[summon("Whelps, Defend", "Clutch Whelp", 5, 2, 4)],
        signature=[dmg("Frozen Hoard", int(B(60) * 1.2), cooldown=6, school="frost", is_aoe=True),
                   dmg("Blind-Side Bite", int(B(60) * 2.0), cooldown=6)])
    k[FINALS[M2]] = boss_kit(                    # round the frozen clutch: hardest near the eggs
        60, "frost", "Eldest's Claw", "Frost Breath", "Wing Buffet", "Blizzard",
        stun_hit("Frozen Solid", int(B(60) * 0.75), cooldown=6, school="frost"), "For the Clutch",
        extra=[summon("Wake, Little Ones", "Clutch Whelp", 4, 2, 5),
               hit_with("Mother's Glare", int(B(60) * 0.7), {"healing_power": -60, "haste": -10}, 3, school="frost",
                        cooldown=5)],
        signature=[dmg("The Mountain's Breath", int(B(60) * 1.3), cooldown=6, school="frost", is_aoe=True),
                   dmg("Eldest's Fury", int(B(60) * 2.0), cooldown=6),
                   last_gasp("Ten Thousand Winters", 60, "frost", mult=1.8)])
    # ---- Darkwhisper's bosses
    k["Gatewarden Zhaarok"] = boss_kit(          # carries a piece of the seal as a shield
        60, "physical", "Fel Axe", "Seal-Stone Bash", "Cleaving Chop", "Fel Cleave",
        stun_hit("Shield of the Seal", int(B(60) * 0.7), cooldown=6), "The Gate Is Mine",
        extra=[shell("Seal-Stone Wall", 6, 3, int(B(60) * 1.3))],
        signature=[dmg("Through the Seal", int(B(60) * 2.0), cooldown=6),
                   last_gasp("Felfire Charge", 60, "fire")])
    k["The Whisperer"] = boss_kit(               # voices in your head, your friends turned on you
        60, "shadow", "Whisper", "Mind Lash", "Shadow Burst", "Chorus of Voices",
        hit_with("You Don't Trust Them", int(B(60) * 0.7), {"healing_power": -60, "spell_power": -40}, 3,
                 school="shadow", cooldown=5),
        "Every Voice at Once",
        extra=[heal("Feed on Doubt", int(B(60) * 1.2), cooldown=6, school="shadow")],
        signature=[dmg("Turned Against You", int(B(60) * 1.2), cooldown=6, school="shadow", is_aoe=True),
                   dot("Whispers in the Dark", int(B(60) * 0.5), 5, 4, school="shadow", dispel_type="magic")])
    k["Grothak the Pit-Fed"] = boss_kit(        # hungry, and up out of the rift
        60, "fire", "Four Fists", "Gnash", "Pit Slam", "Fel Belch",
        stun_hit("Grabbed", int(B(60) * 0.7), cooldown=6), "Still Hungry",
        extra=[summon("Felhounds, Feed", "Pit Felhound", 5, 2, 4)],
        signature=[dmg("Swallow Whole", int(B(60) * 2.0), cooldown=6),
                   dmg("The Pit Erupts", int(B(60) * 1.2), cooldown=6, school="fire", is_aoe=True),
                   last_gasp("Last Meal", 60, "fire", mult=1.7)])
    k["The Bound Watcher"] = boss_kit(           # held the seal for ten thousand years, and begs you to finish it
        60, "shadow", "Moonglaive", "Glaive Toss", "Chained Strike", "Shards of the Seal",
        stun_hit("Bound by the Chain", int(B(60) * 0.7), cooldown=6, school="shadow"), "Please, Finish It",
        extra=[shell("Ten Thousand Years", 6, 3, int(B(60) * 1.3), school="shadow")],
        signature=[dmg("The Seal Pulls", int(B(60) * 1.2), cooldown=6, school="shadow", is_aoe=True),
                   dot("Fel in the Wound", int(B(60) * 0.5), 5, 4, school="fire", dispel_type="magic")])
    k[FINALS[D2]] = boss_kit(                    # the last thing between Winterspring and the rift
        60, "fire", "Burning Brand", "Chain Lash", "Doom", "Rain of Fire",
        stun_hit("Chained", int(B(60) * 0.75), cooldown=6, school="shadow"), "The Rift Opens Wider",
        extra=[summon("Through the Breach", "Rift Doomguard", 4, 2, 5),
               hit_with("Mark of Ruin", int(B(60) * 0.7), {"healing_power": -60, "haste": -10}, 3, school="shadow",
                        cooldown=5)],
        signature=[dmg("Breaker of Seals", int(B(60) * 1.3), cooldown=6, school="fire", is_aoe=True),
                   dmg("Brand of Ixarath", int(B(60) * 2.0), cooldown=6, school="fire"),
                   last_gasp("The Rift Takes Him", 60, "fire", mult=1.8)])
    return k


#: boss -> [(item, slot, suffix, (a|w, type) or None, stat template)], four each, spread over every type
POOLS = {
    "Frostwarden Ylthas": [
        ("Frostwarden's Glaive", "main_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Warden-Rune Bracers", "wrist", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Gatekeeper's Scaled Boots", "feet", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Ward of the Frozen Gate", "neck", "of the Owl", None, "spi_healer")],
    "The Shardmother": [
        ("Shardmother's Core", "off_hand", "of the Invoker", ("w", "tome"), "int_caster"),
        ("Crystal-Grown Pauldrons", "shoulder", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Shard-Studded Jerkin", "chest", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Reformed Crystal Band", "ring", "of the Prophet", None, "spi_healer")],
    "Arcanist Neltheria": [
        ("Neltheria's Ley Staff", "main_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Mantle of Borrowed Shape", "shoulder", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Dragonclaw Gauntlets", "hands", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Study-Warden's Girdle", "waist", "of the Bear", ("a", "plate"), "str_physical")],
    "Hoardkeeper Rimescale": [
        ("Hoardkeeper's Fang", "main_hand", "of the Tiger", ("w", "dagger"), "agi_physical"),
        ("Gilded Frost Legplates", "legs", "of the Champion", ("a", "plate"), "str_physical"),
        ("Coin-Sewn Robe", "chest", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Scale of the Old Drake", "back", "of the Owl", None, "spi_healer")],
    "Azurmaw, Eldest of Mazthoril": [
        ("Eldest's Frost Talon", "main_hand", "of the Bear", ("w", "axe_2h"), "str_physical"),
        ("Clutch-Warden Hauberk", "chest", "of the Prophet", ("a", "mail"), "spi_healer"),
        ("Azure Wing Leggings", "legs", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Signet of the Frozen Clutch", "ring", "of the Sorcerer", None, "int_caster")],
    "Gatewarden Zhaarok": [
        ("Shield of the Broken Seal", "off_hand", "of the Bear", ("w", "shield"), "str_physical"),
        ("Gatewarden's Spiked Helm", "head", "of the Champion", ("a", "plate"), "str_physical"),
        ("Felscorched Sash", "waist", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Seal-Breaker Boots", "feet", "of the Monkey", ("a", "leather"), "agi_physical")],
    "The Whisperer": [
        ("Hood of a Thousand Voices", "head", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Whisper-Woven Leggings", "legs", "of the Wolf", ("a", "leather"), "agi_int_hybrid"),
        ("Doubt-Eater Gloves", "hands", "of the Physician", ("a", "mail"), "spi_healer"),
        ("The Quiet Wand", "ranged", "of the Invoker", ("w", "wand"), "int_caster")],
    "Grothak the Pit-Fed": [
        ("Grothak's Gnawed Club", "main_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Pit-Fed Hide Vest", "chest", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Chain-Broken Bracers", "wrist", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Rim of the Pit Mantle", "shoulder", "of the Hunt", ("a", "mail"), "agi_physical")],
    "The Bound Watcher": [
        ("Watcher's Moonglaive", "main_hand", "of the Monkey", ("w", "polearm"), "agi_physical"),
        ("Seal-Bound Vestments", "chest", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Ten Thousand Year Cloak", "back", "of the Sorcerer", None, "int_caster"),
        ("Chains of the Last Watch", "waist", "of the Wolf", ("a", "mail"), "agi_int_hybrid")],
    "Lord Ixarath, Breaker of Seals": [
        ("Brand of the Seal-Breaker", "main_hand", "of the Champion", ("w", "sword_2h"), "str_physical"),
        ("Doom Lord's Pauldrons", "shoulder", "of the Bear", ("a", "plate"), "str_physical"),
        ("Rift-Woven Mantle", "shoulder", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Ring of the Shut Rift", "ring", "of the Owl", None, "spi_healer")],
}


def build_loot():
    from tools.build_durotar_content import make
    from entities.item_budget import budget_ratio, fit_to_curve
    out, rows, moved = {}, [], 0
    for b, items in POOLS.items():
        ilvl = ROSTER[b][2] + 3
        built = []
        for (name, slot, suffix, typ, template) in items:
            kw = {}
            if typ and typ[0] == "a":
                kw["armor_type"] = typ[1]
            elif typ:
                kw["weapon_type"] = typ[1]
            d = make(name, slot, suffix, ilvl, "", **kw)
            d.pop("flavor_text", None)
            d["stat_template"] = template
            d["item_id"] = "wsd_" + kit_slug(name)
            r = budget_ratio(d)
            if r is not None and not 0.65 <= r <= 1.45:
                fit_to_curve(d)
                moved += 1
            built.append(d)
            rows.append((name, slot, "weapon" if typ and typ[0] == "w" else "armor", typ[1] if typ else None,
                         template))
        out[b] = built
    return out, rows, moved


def _other_item_names():
    import glob
    import re
    names = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if p.endswith("winterspring_dungeons_boss_loot.json"):
            continue
        names.update(re.findall(r'"name": "([^"]+)"', Path(p).read_text(encoding="utf-8")))
    return names


def check(k, loot):
    bad = []
    if set(k) != set(ROSTER):
        bad.append(f"kits and roster differ: {sorted(set(k) ^ set(ROSTER))}")
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    for fl in WD.FLOORS:
        placed = set(WD.BOSSES[fl])
        ours = {n for n in BOSSES if fl in ROSTER[n][5]}
        if placed != ours:
            bad.append(f"{fl}: bosses on the map {sorted(placed)} differ from the roster {sorted(ours)}")
        on_map = {m for p in WD._trash(fl) for (_x, _y, m, _l) in p}
        theirs = {n for n, r in ROSTER.items() if fl in r[5] and not r[3]}
        if on_map - theirs:
            bad.append(f"{fl}: trash on the map that isn't this floor's: {sorted(on_map - theirs)}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, (_t, lo_, hi_, _m, sprite, _f) in ROSTER.items():
        prior = existing.get(name)
        if prior and prior.get("level_range") != [lo_, hi_]:
            bad.append(f"{name} already exists elsewhere at {prior.get('level_range')}; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite}.png").exists():
            bad.append(f"{name}'s sprite {sprite} is not on disk")
    names = [i["name"] for v in loot.values() for i in v]
    dup = [n for n, c in Counter(names).items() if c > 1]
    if dup:
        bad.append(f"duplicate item names: {dup}")
    clash = sorted(set(names) & _other_item_names())
    if clash:
        bad.append(f"item names already used elsewhere: {clash}")
    import creature_sprites as CS
    for name, r in ROSTER.items():
        if CS.sprite_for(name, r[0]) != r[4]:
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {r[4]}")
    return bad


def _write(path, data, raw):
    indent, newline = _detect_format(json.loads(raw), raw)
    path.write_text(json.dumps(data, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")


def main():
    for fl in WD.FLOORS:
        WD.build_floor(fl)
    k = kits()
    loot, rows, moved = build_loot()
    bad = check(k, loot)
    problems = loot_audit(rows)
    if bad or problems:
        print("FAILED - fix the data, not the check:")
        for b in bad + problems:
            print("  -", b)
        return 1
    creatures = {}
    for name, (template, lo, hi, mult, _s, _f) in ROSTER.items():
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): v for n, v in k.items()}, "ability_kits.json")

    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    caves = enc["zones"].setdefault(WD.REGION, {"name": WD.REGION}).setdefault("caves", {})
    for fl in WD.FLOORS:
        caves[fl] = {"name": fl, "creatures": {n: (0 if r[3] else 4) for n, r in ROSTER.items() if fl in r[5]}}
    _write(ENCOUNTERS, enc, raw)
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update(ZONE_LEVELS)
    _write(LEVELS, lv, raw)
    out = {"_notes": ("Boss loot for Winterspring's two dungeons, Mazthoril (58-60) and Darkwhisper Gorge (60), off "
                      "Winterspring South. ONE item per kill from the boss's four; item_level = boss level + 3. "
                      "Hand-authored in tools/build_winterspring_dungeons_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import os
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items "
          f"({moved} put on the item curve)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
