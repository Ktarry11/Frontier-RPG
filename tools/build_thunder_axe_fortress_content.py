#!/usr/bin/env python3
"""Thunder Axe Fortress (34-38): creatures, fighting kits, the encounter table, zone levels, boss loot and the Atlas
lore. Idempotent.

    PYTHONPATH=. python3 tools/build_thunder_axe_fortress_content.py [--dry]

Desolace North's dungeon, the Burning Blade's stronghold on the ridge (claude/desolace_brief.md; Kyle, 20 Dec 2026: "Both
now", Thunder Axe Fortress at about 34-38). The map is tools/handbuilt_thunder_axe_fortress.py and the fights are
combat/encounters/thunder_axe_fortress.py: two mechanics a boss on normal, a third on heroic, and no answer repeats
anywhere in the dungeon.

    Gate-Burner Urzog 35          burned the gate off its hinges and holds it now
    Houndmaster Skarra 35         keeps the Blade's felhounds in burrows dug into the ridge
    Felweaver Ishkara 36          fouled the Highborne's moonwell to feed the warlocks
    Blademaster Torvash 37        the Blade's swordmaster, in the great hall
    Warlord Kazhrok 38            the warlord, down in the pit under the hall, calling something up
    Archivist Sael'thera 37       heroic only: the Highborne who kept the library, ten thousand years dead

KITS (Kyle, 17 Dec 2026: "dont make bosses boring. Each dungeon should be memorable!"): every boss has a full kit of
its own, written for who it is, on top of the script's mechanics. No two share a kit.
THE NUMBERS: bosses at x2.5, Kazhrok x2.8. Packs of 4 and 5. LOOT: one item per kill from the boss's four, item level =
the boss's level + 3. Kazhrok is a 30-39 last boss, so he rolls the shared dungeon epic at 2% (tools/epic_table.py).
ART: each creature names its own "taf_" sprite, with a stand-in from the game's own art until a sheet lands (Kyle:
"use existing for what we can").
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_gilded_canopy_content as GCC  # noqa: E402
from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, loot_audit, dmg, dot, debuff, buff)
from tools.build_tempest_openworld import enrage, stun  # noqa: E402
from tools.build_plaguelands_dungeons_content import heal  # noqa: E402
from tools.build_white_expanse_content import build_loot  # noqa: E402
from tools import handbuilt_thunder_axe_fortress as TA  # noqa: E402

LOOT = ROOT / "data/loot/thunder_axe_fortress_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
NAME, PARENT = TA.NAME, TA.REGION
ZONE_LEVELS = {NAME: list(TA.LEVELS)}
FINAL = "Warlord Kazhrok"
HEROIC_ONLY = ("Archivist Sael'thera",)

#: name -> (template, lo, hi, boss multiplier or None, art, stand-in, kit shape, school, [ability names])
TRASH = {
    "Burning Blade Gatewatch":  ("humanoid_warrior", 34, 35, None, "taf_gatewatch", "br_grunt", "warrior",
                                 "physical", ["Notched Axe", "Shove Them Back", "Gate-Hardened"]),
    "Burning Blade Cutthroat":  ("humanoid_rogue", 34, 36, None, "taf_cutthroat", "br_outrunner", "beast",
                                 "physical", ["Curved Knife", "Slip Behind", "Opened Up"]),
    "Burning Blade Felcaller":  ("humanoid_caster", 35, 37, None, "taf_felcaller", "br_warlock", "caster", "fire",
                                 ["Fel Bolt", "Green Fire", "Fel Burn"]),
    "Fortress Felhound":        ("demon_hound", 35, 36, None, "taf_felhound", "fw_felhound", "beast", "shadow",
                                 ["Fel Bite", "Lunge", "Gnawed Mana"]),
    "Moon-Drowned Sentinel":    ("undead_warrior", 36, 37, None, "taf_moon_sentinel", "az_ghost_guard", "warrior",
                                 "frost", ["Drowned Glaive", "Cold as the Well", "Sentinel's Guard"]),
    "Burning Blade Bladesworn": ("humanoid_warrior", 37, 37, None, "taf_bladesworn", "br_warcaller", "warrior",
                                 "physical", ["Twin Blades", "Blade Dance", "Bladesworn Oath"]),
    "Pit Imp":                  ("demon_caster", 37, 38, None, "taf_pit_imp", "imp_2", "caster", "fire",
                                 ["Firebolt", "Imp Fire", "Singed"]),
    "Pit Voidwalker":           ("demon_caster", 37, 38, None, "taf_pit_voidwalker", "voidwalker_2", "bruiser",
                                 "shadow", ["Void Fist", "Suffering", "Dark Weight"]),
    "Pit Infernal":             ("elemental_bruiser", 38, 38, None, "taf_pit_infernal", "fw_infernal", "bruiser",
                                 "fire", ["Burning Fist", "Crater", "Smouldering"]),
    "Unquiet Highborne":        ("undead_caster", 37, 37, None, "taf_unquiet_highborne", "az_ghost_noble", "caster",
                                 "arcane", ["Arcane Bolt", "Old Words", "Unread"]),
}
ADDS = {
    "Gate Reaver":              ("humanoid_warrior", 35, 35, None, "taf_gate_reaver", "br_grunt", "warrior",
                                 "physical", ["Reaver's Axe", "To the Gate", "Braced"]),
    "Kennel Felhound":          ("demon_hound", 35, 35, None, "taf_kennel_felhound", "felhound_2", "beast",
                                 "shadow", ["Kennel Bite", "Worry the Healer", "Fel-Torn"]),
}
BOSSES_ROSTER = {
    "Gate-Burner Urzog":        ("humanoid_warrior", 35, 35, 2.5, "taf_boss_urzog", "br_overlord", "boss",
                                 "physical", ["Gate-Ram Maul"]),
    "Houndmaster Skarra":       ("humanoid_warrior", 35, 35, 2.5, "taf_boss_skarra", "dm_chain_handler", "boss",
                                 "physical", ["Leash Hook"]),
    "Felweaver Ishkara":        ("humanoid_caster", 36, 36, 2.5, "taf_boss_ishkara", "fel_cultist", "boss", "fire",
                                 ["Fel Weave"]),
    "Blademaster Torvash":      ("humanoid_warrior", 37, 37, 2.5, "taf_boss_torvash", "br_warcaller", "boss",
                                 "physical", ["Blademaster's Edge"]),
    "Warlord Kazhrok":          ("humanoid_warrior", 38, 38, 2.8, "taf_boss_kazhrok", "dm_warlord", "boss",
                                 "physical", ["Thunder Axe"]),
    "Archivist Sael'thera":     ("undead_caster", 37, 37, 2.5, "taf_boss_saelthera", "az_ghost_arcanist", "boss",
                                 "arcane", ["Arcane Lash"]),
}
ROSTER = {**TRASH, **ADDS, **BOSSES_ROSTER}
BOSSES = list(BOSSES_ROSTER)


def sprite(name):
    meant, standin = ROSTER[name][4], ROSTER[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THUNDER AXE FORTRESS (generated by tools/build_thunder_axe_fortress_content.py; do not edit by hand)\n"
RULES_END = "    # END THUNDER AXE FORTRESS\n"


def write_sprite_rules():
    import re
    from tools import build_sundered_bastion_content as SB
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        assert SB.RULES_START in s
        s = s.replace(SB.RULES_START, block + SB.RULES_START, 1)
    path.write_text(s, encoding="utf-8")


def _summon(ability, creature, count=1, max_alive=2, casts=3):
    return dict(name=ability, kind="summon", amount=0, cooldown=6, mana_cost=0,
                summon={"name": creature, "template": ROSTER[creature][0], "kit": kit_slug(creature), "count": count,
                        "level_offset": -1, "max_alive": max_alive, "max_casts": casts})


def boss_kit(name):
    """Each boss's own kit: who it is, in four to six abilities. The script's mechanics come on top; no kit name
    repeats a mechanic's, or the mechanic would go quiet."""
    lvl = ROSTER[name][2]
    b = GCC.B(lvl)
    basic = ROSTER[name][8][0]
    K = {
        "Gate-Burner Urzog": [
            dmg(basic, int(b * 1.2)), dmg("Splinter the Bar", int(b * 1.5), cooldown=4),
            dot("Pitch Burns", int(b * 0.3), 4, 3, school="fire", dispel_type="magic"),
            stun("Shoulder Charge", int(b * 0.7), cooldown=6),
            enrage("Nobody Passes", int(b * 0.25))],
        "Houndmaster Skarra": [
            dmg(basic, int(b * 1.2)), dmg("Hook and Drag", int(b * 1.5), cooldown=4),
            dot("Kennel Rot", int(b * 0.3), 4, 3, school="nature", dispel_type="disease"),
            debuff("Hobbled", 5, 2, {"agility": -2 * lvl}),
            _summon("Sic Them", "Kennel Felhound")],
        "Felweaver Ishkara": [
            dmg(basic, int(b * 1.2), school="fire"), dmg("Fel Lance", int(b * 1.5), cooldown=4, school="fire"),
            dmg("Green Well-Fire", int(b * 0.6), cooldown=5, school="fire", is_aoe=True),
            heal("Drink From the Well", int(b * 1.3), cooldown=8, school="fire"),
            dict(dmg("The Well Boils Over", int(b * 1.6), cooldown=99, school="fire", is_aoe=True), hp_below=0.25)],
        "Blademaster Torvash": [
            dmg(basic, int(b * 1.2)), dmg("Mirror Cut", int(b * 1.5), cooldown=4),
            dmg("Sweep the Hall", int(b * 0.65), cooldown=5, is_aoe=True),
            buff("Blademaster's Poise", 7, 2, {"dodge_rating": 6 * lvl}),
            _summon("Bladesworn, To Me", "Burning Blade Bladesworn", casts=2)],
        "Warlord Kazhrok": [
            dmg(basic, int(b * 1.2)), dmg("Axe Through the Floor", int(b * 1.6), cooldown=4),
            dmg("Thunderclap", int(b * 0.65), cooldown=5, is_aoe=True),
            debuff("Ringing Ears", 6, 2, {"haste": -15}, school="nature"),
            enrage("The Blade Burns", int(b * 0.25))],
        "Archivist Sael'thera": [
            dmg(basic, int(b * 1.2), school="arcane"), dmg("Reading Aloud", int(b * 1.5), cooldown=4, school="arcane"),
            dmg("Scattered Pages", int(b * 0.6), cooldown=5, school="arcane", is_aoe=True),
            debuff("Shushed", 6, 2, {"intellect": -2 * lvl}, school="arcane")],
    }
    return K[name]


def kit(name):
    if not ROSTER[name][3]:
        saved = GCC.ALL
        GCC.ALL = {n: r[:9] for n, r in ROSTER.items()}
        try:
            return GCC.kit(name)
        finally:
            GCC.ALL = saved
    return boss_kit(name)


#: boss -> four (name, slot, suffix, (a|w, type) or None, template); every pool covers three roles or more
POOLS = {
    "Gate-Burner Urzog": [
        ("Urzog's Gate-Ram Maul", "two_hand", "of the Executioner", ("w", "mace_2h"), "str_physical"),
        ("Burned Gate Hauberk", "chest", "of the Tempest", ("a", "mail"), "agi_physical"),
        ("Ash-Singed Cord", "waist", "of the Witchfire", ("a", "cloth"), "int_caster"),
        ("Charred Gatewatch Beads", "neck", "of the Swift Hand", None, "spi_healer")],
    "Houndmaster Skarra": [
        ("Houndmaster's Skinning Knife", "main_hand", "of the Beastmaster", ("w", "dagger"), "agi_physical"),
        ("Kennel-Cut Leggings", "legs", "of the Lifebloom", ("a", "leather"), "spi_healer"),
        ("Felhound-Collar Girdle", "waist", "of the Executioner", ("a", "plate"), "str_physical"),
        ("Mana-Gnawed Mantle", "shoulder", "of the Torrent", ("a", "cloth"), "int_caster")],
    "Felweaver Ishkara": [
        ("Felweaver's Grimoire", "off_hand", "of the Pyre", ("w", "tome"), "int_caster"),
        ("Robes of the Fouled Well", "chest", "of the Lifebloom", ("a", "cloth"), "spi_healer"),
        ("Drowned Sentinel's Greaves", "legs", "of the Quickblade", ("a", "leather"), "agi_physical"),
        ("Fel-Silver Signet", "ring", "of the Crusade", None, "str_int_hybrid")],
    "Blademaster Torvash": [
        ("Torvash's Thunder-Edged Blade", "two_hand", "of the Berserker", ("w", "sword_2h"), "str_physical"),
        ("Bladesworn Pauldrons", "shoulder", "of the Nightstalker", ("a", "mail"), "agi_physical"),
        ("Blademaster's Mending Bracers", "wrist", "of the Oracle", ("a", "mail"), "spi_healer"),
        ("Stance-Breaker's Ring", "ring", "of the Hourglass", None, "int_caster")],
    "Warlord Kazhrok": [
        ("Kazhrok's Thunder Axe", "two_hand", "of the Warmonger", ("w", "axe_2h"), "str_physical"),
        ("Fel Pit Grips", "hands", "of the Viper", ("a", "leather"), "agi_int_hybrid"),
        ("Warlord's Fel-Branded Staff", "two_hand", "of the Witchfire", ("w", "staff"), "int_caster"),
        ("Mantle of the Open Pit", "shoulder", "of the Dawn", ("a", "cloth"), "spi_healer")],
    "Archivist Sael'thera": [
        ("Sael'thera's Unread Codex", "off_hand", "of the Oracle", ("w", "tome"), "spi_healer"),
        ("Archivist's Silver Circlet", "head", "of the Moon", ("a", "cloth"), "int_caster"),
        ("Library-Dust Jerkin", "chest", "of the Longbow", ("a", "leather"), "agi_physical"),
        ("Highborne Reading Gauntlets", "hands", "of the Sentinel", ("a", "plate"), "str_physical")],
}

LORE_TEXT = {
    NAME: "Thunder Axe Fortress is older than anything else in Desolace. The Highborne built it on the ridge before the "
          "Sundering, round a moonwell, with a library under the north wall, and it stood empty for ten thousand "
          "years. Then the Burning Blade came west out of Ashenvale and took it. They've fouled the moonwell to feed "
          "their warlocks and dug kennels into the ridge for their hounds. Under the great hall they found a pit that "
          "goes down a long way, and the fires on the ridge burn green because of whatever they're calling up out of it.",
    "Gate-Burner Urzog": "Urzog burned the fortress gate off its hinges the night the Blade came, and he's held what's "
                         "left of it ever since. He calls his reavers to the gate, and he swings that maul at the "
                         "front of the line hard enough that it carries through to whoever's standing behind.",
    "Houndmaster Skarra": "Skarra keeps the Blade's felhounds in burrows she had dug into the ridge, and she feeds "
                          "them on whatever magic she can catch. She sets the pack on whoever's keeping the party "
                          "alive, and her hounds' bite leaves a venom that slows the healer down.",
    "Felweaver Ishkara": "The moonwell was the reason the Highborne built here, and Ishkara is the reason it runs "
                         "green. She draws the well's power through whoever's closest until the healer can mend them "
                         "free, and when she starts weaving, somebody has to stop her before the well answers. When she's "
                         "nearly beaten, the well boils over across the whole court.",
    "Blademaster Torvash": "Torvash is the best sword the Burning Blade has in the west, and he knows it. In his "
                           "stance every blow that lands on him is answered, and each cut he puts in the tank leaves "
                           "them a little more open to the next one.",
    "Warlord Kazhrok": "Kazhrok took the fortress, and he's the one who found the pit. He fights in it now, with the "
                       "axe the ridge is named for, and as the fight turns he opens the pit wider and calls up what's "
                       "down there. At the end he stops holding anything back.",
    "Archivist Sael'thera": "Sael'thera kept the fortress's library for the Highborne, and ten thousand years haven't "
                            "stopped her. On a heroic run she's waiting among the shelves, and the rot in her old "
                            "pages settles into the back of the party while she drinks from whoever's weakest.",
}


def check(loot):
    bad = []
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    TA.build()
    if TA.SKIPPED:
        bad.append(f"props with no floor: {TA.SKIPPED}")
    if set(TA.BOSSES) != set(BOSSES):
        bad.append(f"bosses on the map {sorted(TA.BOSSES)} differ from the roster {sorted(BOSSES)}")
    if {n for (_x, _y, n) in TA.SPEC["heroic_bosses"]} != set(HEROIC_ONLY):
        bad.append("the map's heroic-only bosses aren't HEROIC_ONLY")
    if TA.trash_names() ^ set(TRASH):
        bad.append(f"trash on the map and the roster differ: {sorted(TA.trash_names() ^ set(TRASH))}")
    for p in TA.trash():
        if not 4 <= len(p) <= 5:
            bad.append(f"a pack of {len(p)}")
        for (_x, _y, c, lvl) in p:
            if not ROSTER[c][1] <= lvl <= ROSTER[c][2]:
                bad.append(f"{c} placed at {lvl}, outside {ROSTER[c][1]}-{ROSTER[c][2]}")
    if TA.SPEC["final"] != FINAL:
        bad.append("the map's last boss isn't FINAL")
    from combat.encounters import _load, BOSSES as SCRIPTED
    _load()
    bad += [f"{n} has no encounter script" for n in BOSSES if n not in SCRIPTED]
    for n in BOSSES:
        cls = SCRIPTED.get(n)
        mech = {m.name for m in getattr(cls, "MECHS", []) if m.kind not in ("fixate", "adds")}
        clash = mech & {a["name"] for a in boss_kit(n)}
        if clash:
            bad.append(f"{n}'s kit shares a name with its mechanics, which silences them: {sorted(clash)}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, r in ROSTER.items():
        prior = existing.get(name)
        if prior and list(prior.get("level_range") or [])[:2] != [r[1], r[2]]:
            bad.append(f"{name} already exists elsewhere at {prior.get('level_range')}; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite(name)}.png").exists():
            bad.append(f"{name}'s sprite {sprite(name)} is not on disk")
    from entities.monster import Monster
    for name, r in ROSTER.items():
        try:
            Monster(name, r[0], r[2])
        except Exception as e:                       # noqa: BLE001
            bad.append(f"{name} doesn't spawn: {type(e).__name__}: {e}"[:200])
    names = [i["name"] for v in loot.values() for i in v]
    dup = [n for n, c in Counter(names).items() if c > 1]
    if dup:
        bad.append(f"duplicate item names: {dup}")
    import glob
    import re
    others = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if p.endswith("thunder_axe_fortress_boss_loot.json"):
            continue
        try:
            others.update(re.findall(r'"name": "([^"]+)"', Path(p).read_text(encoding="utf-8")))
        except Exception:                            # noqa: BLE001
            continue
    clash = sorted(set(names) & others)
    if clash:
        bad.append(f"item names already used elsewhere: {clash}")
    from tools.build_tempest_quests import voice_problems
    for k, t in LORE_TEXT.items():
        bad += [f"lore {k}: {p}" for p in voice_problems(t)]
    import creature_sprites as CS
    for name, r in ROSTER.items():
        if CS.sprite_for(name, r[0]) != sprite(name):
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {sprite(name)}")
    return bad


def main():
    write_sprite_rules()
    import importlib
    import creature_sprites
    importlib.reload(creature_sprites)
    loot, rows = build_loot(POOLS, ROSTER, 3, "taf_")
    bad = check(loot) + loot_audit(rows)
    if "--dry" in sys.argv or bad:
        print("\n".join(bad) if bad else f"dry run clean: {len(ROSTER)} creatures")
        return 1 if bad else 0
    creatures = {}
    for name, (template, lo, hi, mult, *_rest) in ROSTER.items():
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        if name in HEROIC_ONLY:
            e["heroic_only"] = True                 # world/atlas.heroic_only: a normal clear doesn't count it
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): kit(n) for n in ROSTER}, "ability_kits.json")
    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    caves = enc["zones"].setdefault(PARENT, {"name": PARENT}).setdefault("caves", {})
    # the trash at 4; the bosses and the scripts' adds at 0 (never rolled as trash), in the map's order, so the last
    # boss comes after the others and before the heroic-only one
    order = [n for (_x, _y, n) in TA.SPEC["bosses"] + TA.SPEC["heroic_bosses"]] + list(ADDS)
    caves[NAME] = {"name": NAME, "creatures": {**{n: 4 for n in sorted(TRASH)}, **{n: 0 for n in order}}}
    GCC._write(ENCOUNTERS, enc, raw)
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update(ZONE_LEVELS)
    GCC._write(LEVELS, lv, raw)
    from tools.atlas_lore import write_lore      # into "dungeons"/"bosses", where the Atlas reads it
    write_lore(LORE_TEXT)
    out = {"_notes": ("Boss loot for Thunder Axe Fortress (34-38), Desolace North's dungeon, and its heroic-only boss. "
                      "ONE item per kill from the boss's four; item_level = boss level + 3. Warlord Kazhrok also "
                      "rolls the shared dungeon epic (tools/epic_table.py). Hand-authored in "
                      "tools/build_thunder_axe_fortress_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
