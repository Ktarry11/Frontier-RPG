#!/usr/bin/env python3
"""Vorgrun Hall, both wings: creatures, fighting kits, encounter tables, zone levels, boss loot, each final boss's epic
roll and the Atlas lore (35-39). Idempotent.

    PYTHONPATH=. python3 tools/build_vorgrun_hall_content.py [--dry]

The maps are tools/handbuilt_vorgrun_upper.py and tools/handbuilt_vorgrun_deep.py (their docstrings have the rooms).
Kyle, 15 Dec 2026: Vorgrun Hall in "Two wings", like Stratholme's living and dead, and the titan a "Chained giant of
ice"; the art is his SF1 sheet (claude/stonefallen_art_prompts.md).

  THE UPPER HALL (35-37)
      Hallwarden Bjarnok 35        the hall's warden, frozen at his post. Freezes a player solid, stamps the floor, and
                                   at the end swings his maul through everyone in the gatehall.
      The Tomb-Choir 36            three singers bound into one, singing the chain-song wrong. A song that stacks cold
                                   on the whole party, a curse on the healer's hands, and the last verse all at once.
      Keeper Saldrun 36            the last chain-smith. Chains a player to his anvil, calls the hall's sentinels to
                                   his forge, and at the end hammers the frozen chain down on the room.
      Queen Asvra the Frostcrowned 37   the last queen of Vorgrun. Calls her honour guard, a crown of ice shards round the
                                   room, mends from the throne's cold, and at the end commands the hall to kneel.
  THE FROZEN DEEP (37-39)
      Skaldi the Unthawed 37       the chain-priest frozen into the chains he tried to sing. His hymn freezes, a long
                                   frost on one player that has to be cleansed, and at the end the chains sing back.
      Fenrok 38                    the titan's hound. Two heads, two bites a turn, a howl that freezes, and at the end
                                   both heads breathe the blizzard at once.
      The Shiver-Wyrm 38           an ice drake round its chain-post. Coils a player and crushes, breathes frost on the
                                   room, sheds its scales to mend, and at the end strikes everything in reach.
      Ulvgrim the First Thrall 39  the titan's first servant. Swings the club, breaks the floor under a player, calls
                                   shard-knights, and at the end tears his own manacles off and swings them.
      Hrimthal, the Bound Winter 39   the titan. Freezes a player inside a block of ice, breathes the Bound Winter on
                                   the room, draws on the chains to mend, calls his colossus, and at the end breaks
                                   one more chain and the Binding fills with the blizzard.

THE NUMBERS are the route's: bosses at x2.5, the wings' finals at x2.8 (Asvra) and x3.0 (Hrimthal). Every boss throws
something dangerous (tools/qa_dungeon_boss_turns.py). Packs of 4 and 5.

LOOT. ONE item per kill from the boss's four, item level = the boss's level + 3, every armour type and the six
templates. Both finals are 30-39 final bosses: each rolls the shared dungeon epic at 2% (data/loot/epic_drops.json).
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_gilded_canopy_content as GCC  # noqa: E402
from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, loot_audit, dmg, dot)
from tools.build_plaguelands_dungeons_content import stun_hit, heal, hit_with  # noqa: E402
from tools.build_white_expanse_content import build_loot  # noqa: E402
from tools import handbuilt_vorgrun_upper as VU  # noqa: E402
from tools import handbuilt_vorgrun_deep as VD  # noqa: E402

LEVELS = ROOT / "data/zones/zone_levels.json"
EPICS = ROOT / "data/loot/epic_drops.json"
LORE = ROOT / "data/atlas/lore.json"
PARENT = VU.REGION

#: name -> (template, lo, hi, boss multiplier or None, art, stand-in, kit shape, school, [ability names])
UPPER = {
    "Vorgrun Honour Guard":    ("undead_warrior", 35, 37, None, "vh_honour_guard", "vh_honour_guard", "warrior",
                                "physical", ["Ancestor-Faced Shield", "Spear Through the Line", "Frozen Fast"]),
    "Tomb-Chanter":            ("undead_caster", 35, 37, None, "vh_tomb_chanter", "vh_tomb_chanter", "caster",
                                "frost", ["Funeral Note", "Chant of the Cold", "Mourning Frost"]),
    "Hall Sentinel":           ("elemental_bruiser", 35, 37, None, "vh_hall_sentinel", "vh_hall_sentinel", "bruiser",
                                "arcane", ["Bronze-Plated Fist", "Rune-Burst", "Warded Off"]),
    "Hall Shardling":          ("elemental_bruiser", 35, 37, None, "sf_rimeborn_shardling", "sf_rimeborn_shardling",
                                "bruiser", "frost", ["Shard Claws", "Burst of Splinters", "Frostbitten"]),
    "Hallwarden Bjarnok":      ("undead_warrior", 35, 35, 2.5, "vh_boss_bjarnok", "vh_boss_bjarnok", "boss",
                                "physical", ["Two-Handed Maul", "Stamp the Floor", "Frozen Solid", "The Gate Holds"]),
    "The Tomb-Choir":          ("undead_caster", 36, 36, 2.5, "vh_boss_tomb_choir", "vh_boss_tomb_choir", "boss",
                                "frost", ["Three Voices", "The Wrong Song", "Silenced", "The Last Verse"]),
    "Keeper Saldrun":          ("undead_warrior", 36, 36, 2.5, "vh_boss_saldrun", "vh_boss_saldrun", "boss",
                                "physical", ["Smith's Hammer", "Chained to the Anvil", "Bound", "The Chain Comes Down"]),
    "Queen Asvra the Frostcrowned": ("undead_caster", 37, 37, 2.8, "vh_boss_asvra", "vh_boss_asvra", "boss", "frost",
                                     ["Glacier Sceptre", "Crown of Shards", "Frozen Court", "Kneel"]),
}
DEEP = {
    "Shard-Knight":            ("elemental_bruiser", 37, 39, None, "vh_shard_knight", "vh_shard_knight", "warrior",
                                "frost", ["Ice Sword", "Shard Guard", "Frostbitten"]),
    "Rime Oracle":             ("elemental_caster", 37, 39, None, "vh_rime_oracle", "vh_rime_oracle", "caster",
                                "frost", ["Orbiting Shards", "Cold Foresight", "Frozen Blood"]),
    "Rime Colossus":           ("elemental_bruiser", 38, 39, None, "vh_rime_colossus", "vh_rime_colossus", "bruiser",
                                "frost", ["Glacier Stride", "Shoulder of Ruins", "Buried in Ice"]),
    "Deep Stalker":            ("beast_fast", 37, 39, None, "sf_hoarfrost_stalker", "sf_hoarfrost_stalker", "beast",
                                "frost", ["Icicle Fangs", "Round the Bend", "Frostbitten"]),
    "Skaldi the Unthawed":     ("undead_caster", 37, 37, 2.5, "vh_boss_skaldi", "vh_boss_skaldi", "boss", "frost",
                                ["Frozen Hymn", "Sing the Chains", "Bound in Song", "The Chains Sing Back"]),
    "Fenrok":                  ("beast_large", 38, 38, 2.5, "vh_boss_fenrok", "vh_boss_fenrok", "boss", "frost",
                                ["Twin Bite", "Howl", "Frozen with Fear", "Both Heads Breathe"]),
    "The Shiver-Wyrm":         ("beast_large", 38, 38, 2.5, "vh_boss_shiver_wyrm", "vh_boss_shiver_wyrm", "boss",
                                "frost", ["Icicle Fangs", "Frost Breath", "Coiled", "Strike Everything"]),
    "Ulvgrim the First Thrall": ("elemental_bruiser", 39, 39, 2.5, "vh_boss_ulvgrim", "vh_boss_ulvgrim", "boss",
                                 "physical", ["Frozen Stone Club", "Break the Floor", "Fallen Through",
                                              "Tear Off the Manacles"]),
    "Hrimthal, the Bound Winter": ("elemental_bruiser", 39, 39, 3.0, "vh_boss_hrimthal", "vh_boss_hrimthal", "boss",
                                   "frost", ["Glacier Fist", "The Bound Winter", "Frozen in the Ice",
                                             "One More Chain"]),
}
ROSTER = {**UPPER, **DEEP}
WINGS = {
    VU.NAME: dict(mod=VU, roster=UPPER, final="Queen Asvra the Frostcrowned", levels=[35, 37], prefix="vhu_",
                  loot=ROOT / "data/loot/vorgrun_upper_boss_loot.json"),
    VD.NAME: dict(mod=VD, roster=DEEP, final="Hrimthal, the Bound Winter", levels=[37, 39], prefix="vhd_",
                  loot=ROOT / "data/loot/vorgrun_deep_boss_loot.json"),
}
BOSSES = [n for n, r in ROSTER.items() if r[3]]


def sprite(name):
    meant, standin = ROSTER[name][4], ROSTER[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # VORGRUN HALL (generated by tools/build_vorgrun_hall_content.py; do not edit by hand)\n"
RULES_END = "    # END VORGRUN HALL\n"


def write_sprite_rules():
    import re
    from tools import build_stonefallen_content as SFC
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = SFC.RULES_START
        assert anchor in s
        s = s.replace(anchor, block + anchor, 1)
    # the hall's art comes off the spare list now that creatures name it
    for n in ROSTER:
        art = sprite(n)
        s = s.replace(f'    "{art}": "Vorgrun Hall (SF1), waiting for the dungeon",\n', "")
    path.write_text(s, encoding="utf-8")


def summon(name, creature, cooldown, max_alive, max_casts):
    return dict(name=name, kind="summon", amount=0, cooldown=cooldown, mana_cost=0,
                summon={"name": creature, "template": ROSTER[creature][0], "kit": kit_slug(creature),
                        "count": 1, "level_offset": -1, "max_alive": max_alive, "max_casts": max_casts})


def last_turn(name, b, mult, school):
    return dict(dmg(name, int(b * mult), cooldown=99, school=school, is_aoe=True), hp_below=0.25)


def kit(name):
    saved = GCC.ALL
    GCC.ALL = {n: r[:9] for n, r in ROSTER.items()}
    try:
        k = GCC.kit(name)
    finally:
        GCC.ALL = saved
    if not ROSTER[name][3]:
        return k
    b = GCC.B(ROSTER[name][2])
    extra = {
        "Hallwarden Bjarnok": [
            stun_hit("Frozen Solid", int(b * 0.6), cooldown=7, school="frost"),
            dmg("Stamp the Floor", int(b * 1.0), cooldown=5, school="physical", is_aoe=True),
            last_turn("The Gate Holds", b, 1.6, "physical")],
        "The Tomb-Choir": [
            dot("The Wrong Song", int(b * 0.35), 5, 4, school="frost", dispel_type="magic"),
            hit_with("Silenced", int(b * 0.7), {"healing_power": -12, "haste": -10}, 3, school="frost", cooldown=5),
            last_turn("The Last Verse", b, 1.7, "frost")],
        "Keeper Saldrun": [
            stun_hit("Chained to the Anvil", int(b * 0.6), cooldown=7, school="physical"),
            summon("To the Forge", "Hall Sentinel", 6, 2, 3),
            last_turn("The Chain Comes Down", b, 1.7, "physical")],
        "Queen Asvra the Frostcrowned": [
            summon("Honour Guard, to Me", "Vorgrun Honour Guard", 6, 2, 3),
            dmg("Crown of Shards", int(b * 1.1), cooldown=5, school="frost", is_aoe=True),
            heal("The Throne's Cold", int(b * 1.0), cooldown=8, school="frost"),
            last_turn("Kneel", b, 1.8, "frost")],
        "Skaldi the Unthawed": [
            dot("Bound in Song", int(b * 0.5), 5, 4, school="frost", dispel_type="magic"),
            dmg("Frozen Hymn", int(b * 1.0), cooldown=5, school="frost", is_aoe=True),
            last_turn("The Chains Sing Back", b, 1.7, "frost")],
        "Fenrok": [
            dmg("Second Head", int(b * 0.8), cooldown=2, school="physical"),
            stun_hit("Frozen with Fear", int(b * 0.5), cooldown=7, school="frost"),
            last_turn("Both Heads Breathe", b, 1.8, "frost")],
        "The Shiver-Wyrm": [
            stun_hit("Coiled", int(b * 0.7), cooldown=7, school="physical"),
            heal("Shed the Scales", int(b * 0.9), cooldown=8, school="frost"),
            dmg("Frost Breath", int(b * 1.1), cooldown=5, school="frost", is_aoe=True),
            last_turn("Strike Everything", b, 1.7, "frost")],
        "Ulvgrim the First Thrall": [
            stun_hit("Fallen Through", int(b * 0.7), cooldown=7, school="physical"),
            summon("Knights of the Winter", "Shard-Knight", 6, 2, 3),
            last_turn("Tear Off the Manacles", b, 1.8, "physical")],
        "Hrimthal, the Bound Winter": [
            stun_hit("Frozen in the Ice", int(b * 0.9), cooldown=7, school="frost"),
            dmg("The Bound Winter", int(b * 1.2), cooldown=5, school="frost", is_aoe=True),
            heal("Draw on the Chains", int(b * 1.0), cooldown=8, school="frost"),
            summon("Colossus, Rise", "Rime Colossus", 8, 1, 2),
            last_turn("One More Chain", b, 1.9, "frost")],
    }[name]
    return k + extra


#: boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Hallwarden Bjarnok": [
        ("Hallwarden's Maul", "two_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Icicle-Beard Clasp", "neck", "of the Prophet", None, "spi_healer"),
        ("Gatehall Vambraces", "wrist", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Frozen-Post Sash", "waist", "of the Sorcerer", ("a", "cloth"), "int_caster")],
    "The Tomb-Choir": [
        ("Choirsong Vestments", "chest", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Three-Voiced Wand", "ranged", "of the Invoker", ("w", "wand"), "int_caster"),
        ("Mourner's Hood", "head", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Wrong-Note Girdle", "waist", "of the Defender", ("a", "plate"), "str_physical")],
    "Keeper Saldrun": [
        ("Saldrun's Chain Hammer", "main_hand", "of the Eagle", ("w", "mace_1h"), "str_int_hybrid"),
        ("Forge-Apron Leggings", "legs", "of the Hunt", ("a", "leather"), "agi_physical"),
        ("Cold Anvil Pauldrons", "shoulder", "of the Defender", ("a", "plate"), "str_physical"),
        ("Chain-Smith's Gloves", "hands", "of the Prophet", ("a", "cloth"), "spi_healer")],
    "Queen Asvra the Frostcrowned": [
        ("Frostcrown Sceptre", "main_hand", "of the Sorcerer", ("w", "mace_1h"), "int_caster"),
        ("Queen's Glacier Train", "back", "of the Restorer", None, "spi_healer"),
        ("Throne-Guard Breastplate", "chest", "of the Champion", ("a", "plate"), "str_physical"),
        ("Asvra's Hunting Bow", "ranged", "of the Hunt", ("w", "bow"), "agi_physical")],
    "Skaldi the Unthawed": [
        ("Unthawed Hymnal", "off_hand", "of the Physician", ("w", "tome"), "spi_healer"),
        ("Chain-Wound Bracers", "wrist", "of the Defender", ("a", "plate"), "str_physical"),
        ("Frozen Song Robe", "chest", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Skaldi's Link Belt", "waist", "of the Owl", ("a", "leather"), "agi_int_hybrid")],
    "Fenrok": [
        ("Fenrok's Twin Fang", "main_hand", "of the Assassin", ("w", "dagger"), "agi_physical"),
        ("Blizzard-Pelt Mantle", "shoulder", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Hound-Collar Choker", "neck", "of the Defender", None, "str_physical"),
        ("Howl-Frozen Slippers", "feet", "of the Restorer", ("a", "cloth"), "spi_healer")],
    "The Shiver-Wyrm": [
        ("Shiver-Scale Hauberk", "chest", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Wyrm-Frill Circlet", "head", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Icicle-Fang Glaive", "two_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Coil-Scale Boots", "feet", "of the Owl", ("a", "leather"), "agi_int_hybrid")],
    "Ulvgrim the First Thrall": [
        ("First Thrall's Club", "two_hand", "of the Tiger", ("w", "mace_2h"), "agi_physical"),
        ("Cracked Manacle Gauntlets", "hands", "of the Defender", ("a", "plate"), "str_physical"),
        ("Spike-Crown Helm", "head", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Thrall-Bound Ring", "ring", "of the Restorer", None, "spi_healer")],
    "Hrimthal, the Bound Winter": [
        ("Bound Winter's Staff", "two_hand", "of the Invoker", ("w", "staff"), "int_caster"),
        ("Snapped-Chain Girdle", "waist", "of the Champion", ("a", "plate"), "str_physical"),
        ("Hrimthal's Heartlight", "neck", "of the Restorer", None, "spi_healer"),
        ("Blizzard-Shoulder Spaulders", "shoulder", "of the Monkey", ("a", "leather"), "agi_physical")],
}

LORE_TEXT = {
    VU.NAME: "Vorgrun was the Kharad's great hall on these islands, built at a giant's scale, where their kings sat and "
             "their chain-singers were honoured. Every winter the singers went down under the hall and sang over the "
             "chains that held the thing below, and every winter the chains held. The singing stopped a long time ago. "
             "When the titan's breath came up through the floor, it stood the hall's dead back up in their own halls: "
             "the warden at the gate, the singers in their tombs, the last chain-smith at his cold forge, and the last "
             "queen on her throne. They don't know what they're guarding any more. They only know nobody gets past.",
    "Hallwarden Bjarnok": "Bjarnok kept Vorgrun's gate for longer than anyone in Kindlewatch has been alive, and the "
                          "cold found him at his post. He freezes whoever reaches him solid, stamps the gatehall floor "
                          "until it shakes, and when he's losing he swings his maul through everyone in front of the "
                          "long hall at once.",
    "The Tomb-Choir": "Three of the chain-singers were buried together, and the breath woke them together, bound into "
                      "one shape of spirit and snow. They're still singing the chain-song, and they're singing it "
                      "wrong. The song stacks cold on everyone who hears it, silences the hands of whoever's keeping "
                      "the party alive, and at the end they sing the last verse all at once.",
    "Keeper Saldrun": "Saldrun made and mended the chains under Vorgrun, and he died at his anvil with a length of them "
                      "in his hand. He chains whoever reaches him to the anvil, calls the hall's sentinels to his "
                      "forge, and when he's losing he brings the frozen chain down on everyone in the room.",
    "Queen Asvra the Frostcrowned": "Asvra was the last queen of Vorgrun, and she sat on her throne while the hall "
                                    "emptied round her. The cold crowned her in ice. She calls her honour guard, "
                                    "throws a crown of shards round the throne hall, mends herself from the throne's "
                                    "cold, and at the end she commands the whole hall to kneel, and it hurts.",
    VD.NAME: "Under Vorgrun the Kharad built a prison for the thing they couldn't kill. They chained an elemental lord "
             "of winter at the centre with four great chains, anchored each chain in its own hall, and set a warder "
             "on every chain. The singers kept the chains for longer than the Aetherians have kept books. Then the "
             "singing stopped, the chains started to fail, and the titan learned its own name again. Its breath has "
             "worn a raw tunnel of ice round the whole prison, and its warders have long since forgotten which side "
             "they were on. At the centre, in the Binding, Hrimthal is waking up.",
    "Skaldi the Unthawed": "Skaldi was the last chain-priest to go down and try to sing the chains shut. He didn't "
                           "finish the song, and the chains froze him into them half way through a verse. His hymn "
                           "freezes the air, his song binds whoever hears it in frost that has to be cleansed, and at "
                           "the end the chains he's frozen into sing back.",
    "Fenrok": "Fenrok is the titan's hound, a wolf of glacier ice and blizzard with two heads and no master but the "
              "cold. It bites twice for every turn, howls until the party freezes with fear, and when it's dying both "
              "heads breathe the blizzard at once.",
    "The Shiver-Wyrm": "The Shiver-Wyrm coiled itself round its chain-post a long time ago and never let go. It coils "
                       "round whoever reaches it and squeezes, breathes frost across the hall, sheds its scales to "
                       "close its wounds, and at the end it strikes at everything in reach.",
    "Ulvgrim the First Thrall": "Ulvgrim was the first of the titan's servants the Kharad chained, and his chain-hall "
                                "is the only one that runs on into the Binding. He breaks the floor under whoever he "
                                "hits, calls the titan's shard-knights to him, and at the end he tears his own "
                                "manacles off and swings them.",
    "Hrimthal, the Bound Winter": "Hrimthal is the winter the Kharad chained, a colossal giant of glacier ice and "
                                  "frozen storm with their snapped chains still hanging off him. He freezes whoever "
                                  "faces him inside a block of ice, breathes the Bound Winter across the Binding, "
                                  "draws on the chains themselves to mend, and calls his colossus out of the walls. "
                                  "When he knows he's losing, he breaks one more chain, and the Binding fills with the "
                                  "blizzard.",
}


def check(loots):
    bad = []
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    for wing, w in WINGS.items():
        m = w["mod"]
        m.build()
        if m.SKIPPED:
            bad.append(f"{wing}: props with no floor: {m.SKIPPED}")
        mine = {n for n, r in w["roster"].items() if r[3]}
        if set(m.BOSSES) != mine:
            bad.append(f"{wing}: bosses on the map {sorted(m.BOSSES)} differ from the roster {sorted(mine)}")
        on_map = m.trash_names()
        theirs = {n for n, r in w["roster"].items() if not r[3]}
        if on_map ^ theirs:
            bad.append(f"{wing}: trash on the map and the roster differ: {sorted(on_map ^ theirs)}")
        for p in m.trash():
            if not 4 <= len(p) <= 5:
                bad.append(f"{wing}: a pack of {len(p)}")
            for (_x, _y, c, lvl) in p:
                if not ROSTER[c][1] <= lvl <= ROSTER[c][2]:
                    bad.append(f"{c} placed at {lvl}, outside {ROSTER[c][1]}-{ROSTER[c][2]}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, r in ROSTER.items():
        prior = existing.get(name)
        if prior and list(prior.get("level_range") or [])[:2] != [r[1], r[2]]:
            bad.append(f"{name} already exists elsewhere at {prior.get('level_range')}; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite(name)}.png").exists():
            bad.append(f"{name}'s sprite {sprite(name)} is not on disk")
    names = [i["name"] for loot in loots for v in loot.values() for i in v]
    dup = [n for n, c in Counter(names).items() if c > 1]
    if dup:
        bad.append(f"duplicate item names: {dup}")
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
    loots, rows = {}, []
    for wing, w in WINGS.items():
        pools = {n: POOLS[n] for n, r in w["roster"].items() if r[3]}
        loot, r = build_loot(pools, w["roster"], 3, w["prefix"])
        loots[wing] = loot
        rows += r
    bad = check(list(loots.values())) + loot_audit(rows)
    if "--dry" in sys.argv or bad:
        print("\n".join(bad) if bad else f"dry run clean: {len(ROSTER)} creatures")
        return 1 if bad else 0
    creatures = {}
    for name, (template, lo, hi, mult, *_rest) in ROSTER.items():
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): kit(n) for n in ROSTER}, "ability_kits.json")

    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    caves = enc["zones"].setdefault(PARENT, {"name": PARENT}).setdefault("caves", {})
    for wing, w in WINGS.items():
        caves[wing] = {"name": wing, "creatures": {n: (0 if r[3] else 4) for n, r in w["roster"].items()}}
    GCC._write(ENCOUNTERS, enc, raw)
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update({wing: w["levels"] for wing, w in WINGS.items()})
    GCC._write(LEVELS, lv, raw)
    raw = EPICS.read_text(encoding="utf-8")
    ep = json.loads(raw)
    for wing, w in WINGS.items():
        ep["final_bosses"][w["final"]] = {"dungeon": wing, "chance": 0.02}
    GCC._write(EPICS, ep, raw)
    from tools.atlas_lore import write_lore      # into "dungeons"/"bosses", where the Atlas reads it
    write_lore(LORE_TEXT)
    for wing, w in WINGS.items():
        lo_, hi_ = w["levels"]
        out = {"_notes": (f"Boss loot for {wing} ({lo_}-{hi_}), the Stonefallen's dungeon. ONE item per kill from the "
                          "boss's four; item_level = boss level + 3. Hand-authored in "
                          "tools/build_vorgrun_hall_content.py.")}
        out.update(loots[wing])
        w["loot"].write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    # the bosses keep lean kits (Kyle, 17 Dec 2026, on one-note dungeons): tools/lean_boss_kits.py
    subprocess.run([sys.executable, str(ROOT / "tools/lean_boss_kits.py")], check=True, stdout=subprocess.DEVNULL)
    # and the route's heroic-only bosses go back into the encounter rows this builder just rewrote
    subprocess.run([sys.executable, str(ROOT / "tools/build_route_heroic_bosses.py")], check=True,
                   stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses) over two wings; "
          f"{sum(len(v) for loot in loots.values() for v in loot.values())} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
