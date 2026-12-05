#!/usr/bin/env python3
"""The Quillboar Ground's 24 creatures: definitions, ability kits, encounter table and tuning, in one place.

    PYTHONPATH=. python3 tools/build_mulgore_creatures.py

Writes into data/creatures/creatures.json, ability_kits.json and encounters.json (idempotent: it replaces its own
entries every run). Kyle, 30 Nov 2026: "We won't use a flat multiplier...for both the raid open world zone and the
raid, each mob will be hand crafted"; 1 Dec 2026: "Warped and mutilated, likely about 24 unique creatures". The art is
docs/mulgore_art_prompts.md MG9 and MG10.

HAND CRAFTED means each creature has its own kit (what it does to you) and its own TUNE (its own health and damage
factor, read by world/difficulty.factor), fitted one creature at a time with tools/sim_mulgore.py against the target
in docs/mulgore_brief.md: built for item level 66, where a heroic-geared party wins its pulls with a death now and
then, and a party in normal-dungeon blues struggles. There is no zone row: nothing here moves with anything else.

25 creatures on 24 sprites until Old Palemane's own (MG11); the carrion hog stayed when MG9 came back with it. Chieftain Hesk
Thornmaw is not in the random tables. He is the ravine's quest fight (the Act 1 to 2 build, #149).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZONE = "The Quillboar Ground"


def A(name, kind, amount, cd=0, school="physical", **kw):
    a = {"name": name, "kind": kind, "amount": amount, "cooldown": cd, "mana_cost": 0, "school": school}
    a.update(kw)
    return a


def enrage(name, ap, below=0.35):
    return A(name, "buff", 0, 99, duration=30, self_only=True, hp_below=below, stat_mods={"attack_power": ap})


def summon(name, who, template, kit, count, cd=6, max_alive=3, max_casts=2, offset=-1):
    return A(name, "summon", 0, cd, duration=0, authored_mechanic="summon",
             summon={"name": who, "template": template, "kit": kit, "count": count, "level_offset": offset,
                     "max_alive": max_alive, "max_casts": max_casts})


#: name -> (template, levels, kit id, kit, extra)   extra: is_boss / boss_multiplier / tune {"health", "damage"}
CREATURES = {
    # ---- the Gorefields' quillboar
    "Gorehide Brute": ("humanoid_warrior", [60, 61], "qg_gorehide_brute", [
        A("Bramble Club", "damage", 240),
        A("Gore Swing", "damage", 175, 3, is_aoe=True),
        A("Hardened Growth", "buff", 0, 6, duration=3, self_only=True, absorb=260, stat_mods={},
          authored_mechanic="shield"),
    ], {}),
    "Thornspitter": ("humanoid_ranged", [60, 61], "qg_thornspitter", [
        A("Bone Quill", "damage", 235),
        A("Quill Volley", "damage", 160, 4, is_aoe=True),
        A("Barbed Quill", "dot", 60, 3, duration=3),
    ], {}),
    "Fleshweaver Mystic": ("humanoid_caster", [60, 61], "qg_fleshweaver_mystic", [
        A("Crimson Bolt", "damage", 240, school="shadow"),
        A("Spore Rot", "dot", 64, 3, school="nature", duration=3, dispel_type="disease"),
        A("Mend the Growth", "heal", 330, 5, school="nature"),
    ], {}),
    "Bristleback Gorger": ("beast_large", [60, 61], "qg_bristleback_gorger", [
        A("Gorge", "damage", 255),
        A("Trample", "damage", 180, 4, is_aoe=True),
        A("Devour", "damage", 300, 5, lifesteal=0.3),
        enrage("Bloated Fury", 20),
    ], {}),
    "Bramblesow": ("humanoid_caster", [60, 61], "qg_bramblesow", [
        A("Tusk Rake", "damage", 220),
        summon("Burst the Brood", "Gorefield Broodling", "vermin_swarm", "qg_gorefield_broodling", 2),
        A("Sow's Fury", "buff", 0, 5, duration=3, self_only=True, stat_mods={"attack_power": 14}),
    ], {}),
    "Gorefield Broodling": ("vermin_swarm", [59, 60], "qg_gorefield_broodling", [
        A("Nip", "damage", 150),
        A("Spore Burst", "dot", 40, 3, school="nature", duration=3, dispel_type="disease"),
    ], {}),
    "Gorefather Trask": ("humanoid_warrior", [61, 61], "qg_gorefather_trask", [
        A("Bone Axe", "damage", 300),
        A("Cleave the Line", "damage", 220, 3, is_aoe=True),
        A("Skull-Crown Roar", "buff", 0, 6, duration=3, self_only=True, stat_mods={"attack_power": 18}),
        enrage("Gorefather's Rage", 24),
    ], {"is_boss": True, "boss_multiplier": 2.2}),
    # ---- the plains
    "Splithorn Kodo": ("beast_large", [60, 61], "qg_splithorn_kodo", [
        A("Horn Crown", "damage", 250),
        A("Stampede", "damage", 190, 4, is_aoe=True),
        A("Thick Hide", "buff", 0, 6, duration=3, self_only=True, stat_mods={"armor": 260}),
    ], {}),
    "Hollowed Plainstrider": ("beast_fast", [60, 61], "qg_hollowed_plainstrider", [
        A("Hooked Peck", "damage", 230),
        A("Hollow Shriek", "debuff", 0, 4, duration=3, is_aoe=True, stat_mods={"armor": -180}),
    ], {}),
    "Thornback Prairie Wolf": ("beast_fast", [60, 61], "qg_thornback_wolf", [
        A("Bite", "damage", 225),
        A("Thorn Rake", "dot", 58, 3, duration=3),
        A("Pack Howl", "buff", 0, 5, duration=3, self_only=True, stat_mods={"attack_power": 12}),
    ], {}),
    "Bramble War-Boar": ("beast_basic", [60, 61], "qg_bramble_war_boar", [
        A("Tusk", "damage", 225),
        A("Barded Charge", "damage", 270, 3),
        A("Bramble Barding", "buff", 0, 6, duration=3, self_only=True, absorb=200, stat_mods={},
          authored_mechanic="shield"),
    ], {}),
    "Gorefield Carrion Hog": ("beast_basic", [60, 61], "qg_carrion_hog", [
        A("Root and Snap", "damage", 220),
        A("Rotting Bite", "dot", 56, 3, school="nature", duration=3, dispel_type="disease"),
    ], {}),
    # ---- Brambleblade Ravine
    "Brambleblade Ravager": ("humanoid_warrior", [60, 61], "qg_brambleblade_ravager", [
        A("Twin Cleavers", "damage", 245),
        A("Hack", "damage", 200, 3, rider={"effect": "buff", "duration": 3, "stat_mods": {"attack_power": 12}}),
        A("Thorned Edge", "dot", 62, 3, duration=3),
    ], {}),
    "Ravine Thornguard": ("humanoid_warrior", [60, 61], "qg_ravine_thornguard", [
        A("Bone Spear", "damage", 230),
        A("Shield of Thorns", "buff", 0, 5, duration=3, self_only=True, absorb=240, stat_mods={"armor": 200},
          authored_mechanic="shield"),
        A("Spear Thrust", "damage", 210, 3),
    ], {}),
    "Bramble Horror": ("elemental_bruiser", [60, 61], "qg_bramble_horror", [
        A("Thorned Lash", "damage", 245),
        # an area hit, not a debuff: as a debuff it was all the Horror ever cast (tools/sim_mulgore.py, 1 Dec 2026)
        A("Grasping Brambles", "damage", 185, 3, is_aoe=True),
        A("Regrow", "heal", 300, 99, school="nature", self_only=True, hp_below=0.5),
    ], {}),
    "Broodmother Vashka": ("humanoid_caster", [61, 61], "qg_broodmother_vashka", [
        A("Crimson Lance", "damage", 300, school="shadow"),
        A("Brood Hex", "dot", 80, 3, school="shadow", duration=4, dispel_type="curse"),
        summon("Wake the Brood", "Gorefield Broodling", "vermin_swarm", "qg_gorefield_broodling", 2, cd=5),
        A("Mother's Mending", "heal", 420, 6, school="nature"),
    ], {"is_boss": True, "boss_multiplier": 2.2}),
    "Chieftain Hesk Thornmaw": ("humanoid_warrior", [62, 62], "qg_hesk_thornmaw", [
        A("Sabre Tusks", "damage", 330),
        A("Thorn Eruption", "damage", 250, 3, is_aoe=True),
        A("Throne Roots", "debuff", 0, 4, duration=3, is_aoe=True, stat_mods={"agility": -35, "dodge": -5}),
        summon("Call the Thornguard", "Ravine Thornguard", "humanoid_warrior", "qg_ravine_thornguard", 2, cd=7),
        enrage("The Bramble Takes Him", 28),
    ], {"is_boss": True, "boss_multiplier": 3.0}),
    # ---- Red Rocks
    "Unrested Brave": ("undead_warrior", [60, 61], "qg_unrested_brave", [
        A("Grave Axe", "damage", 240),
        A("War Stomp", "damage", 170, 4, is_aoe=True),
        A("Won't Lie Down", "heal", 280, 99, self_only=True, hp_below=0.3),
    ], {}),
    "Wrapped Seer": ("undead_caster", [60, 61], "qg_wrapped_seer", [
        A("Spirit Bolt", "damage", 235, school="shadow"),
        A("Ancestors' Curse", "dot", 62, 3, school="shadow", duration=3, dispel_type="curse"),
        A("Mend the Dead", "heal", 320, 5, school="shadow"),
    ], {}),
    "Boneknit Kodo": ("undead_beast", [60, 61], "qg_boneknit_kodo", [
        A("Bone Horns", "damage", 255),
        A("Grave Stomp", "damage", 185, 4, is_aoe=True),
        A("Knit Back", "heal", 360, 99, school="shadow", self_only=True, hp_below=0.5),
    ], {}),
    "The Torn Elder": ("undead_caster", [61, 61], "qg_torn_elder", [
        A("Elder's Wrath", "damage", 300, school="shadow"),
        A("Ancestors' Grief", "dot", 70, 3, school="shadow", duration=3, is_aoe=True, dispel_type="curse"),
        summon("Call the Unrested", "Unrested Brave", "undead_warrior", "qg_unrested_brave", 2, cd=6),
    ], {"is_boss": True, "boss_multiplier": 2.2}),
    # ---- Palemane Rock
    "Palemane Husk": ("undead_basic", [60, 61], "qg_palemane_husk", [
        A("Rusted Blade", "damage", 230),
        A("Thorn Burst", "dot", 58, 3, duration=3),
    ], {}),
    "Palemane Howler": ("beast_fast", [60, 61], "qg_palemane_howler", [
        A("Maul", "damage", 230),
        A("Thorn Howl", "debuff", 0, 4, duration=3, is_aoe=True, stat_mods={"attack_power": -14}),
        A("Bramble Claws", "dot", 56, 3, duration=3),
    ], {}),
    "Old Palemane": ("humanoid_warrior", [61, 61], "qg_old_palemane", [
        A("Chief's Cleaver", "damage", 300),
        A("Cleaver Sweep", "damage", 230, 3, is_aoe=True),
        A("Bramble Crown", "buff", 0, 6, duration=3, self_only=True, absorb=320, stat_mods={},
          authored_mechanic="shield"),
        A("Rally the Husks", "debuff", 0, 5, duration=3, is_aoe=True, stat_mods={"attack_power": -16}),
        enrage("The Rock Remembers", 22),
    ], {"is_boss": True, "boss_multiplier": 2.2}),
    # ---- the Torn Edge
    "Riftlit Scavenger": ("humanoid_caster", [60, 61], "qg_riftlit_scavenger", [
        A("Rift Shard", "damage", 240, school="arcane"),
        A("Violet Flare", "damage", 170, 4, school="arcane", is_aoe=True),
        A("Crystal Skin", "buff", 0, 6, duration=3, self_only=True, absorb=220, stat_mods={},
          authored_mechanic="shield"),
    ], {}),
}

#: each creature's own fit (tools/tune_mulgore.py, 1 Dec 2026, 8 to 16 fights a point). Regulars: health x1.6, damage
#: so an item level 66 party averages 0.3 deaths a pair. Rares (health from the rare row): damage so it wins ~85%.
#: Chieftain Hesk is fitted with his quest fight.
#: REFITTED 5 Dec 2026 on the steeper item curve (entities/item_budget, 6% a level past 60): the item level 66 party is
#: a third stronger than a fresh 60 now, so the same targets put fresh 60s in normal-dungeon blues on about a death a
#: pull and under a quarter of the rares. Gorefather Trask and Old Palemane don't answer damage alone (the party kills
#: them first), so theirs carry health x4, fitted by hand with tools/sim_mulgore.py --tunes: h66 wins about 4 in 5.
TUNE = {
    "Gorehide Brute": {"health": 1.6, "damage": 23.0},
    "Thornspitter": {"health": 1.6, "damage": 17.73},
    "Fleshweaver Mystic": {"health": 1.6, "damage": 9.88},
    "Bristleback Gorger": {"health": 1.6, "damage": 13.67},
    "Bramblesow": {"health": 1.6, "damage": 17.17},
    "Gorefield Broodling": {"health": 1.6, "damage": 17.73},
    "Gorefather Trask": {"health": 4.0, "damage": 47.0},
    "Splithorn Kodo": {"health": 1.6, "damage": 16.09},
    "Hollowed Plainstrider": {"health": 1.6, "damage": 12.4},
    "Thornback Prairie Wolf": {"health": 1.6, "damage": 16.62},
    "Bramble War-Boar": {"health": 1.6, "damage": 13.24},
    "Gorefield Carrion Hog": {"health": 1.6, "damage": 21.55},
    "Brambleblade Ravager": {"health": 1.6, "damage": 10.54},
    "Ravine Thornguard": {"health": 1.6, "damage": 33.96},
    "Bramble Horror": {"health": 1.6, "damage": 13.24},
    "Broodmother Vashka": {"health": 1.0, "damage": 25.35},
    # fitted with his quest fight (tools/mulgore_act2_quests.py mq2_hesk_thornmaw, 5 Dec 2026, on the steeper curve):
    # with his Bramble Horror, an item level 66 party wins 83% at under two deaths, fresh 60s 17%
    "Chieftain Hesk Thornmaw": {"health": 1.2, "damage": 2.0},
    "Unrested Brave": {"health": 1.6, "damage": 13.24},
    "Wrapped Seer": {"health": 1.6, "damage": 7.14},
    "Boneknit Kodo": {"health": 1.6, "damage": 11.25},
    "The Torn Elder": {"health": 1.0, "damage": 16.09},
    "Palemane Husk": {"health": 1.6, "damage": 28.87},
    "Palemane Howler": {"health": 1.6, "damage": 15.57},
    "Old Palemane": {"health": 4.0, "damage": 80.0},
    "Riftlit Scavenger": {"health": 1.6, "damage": 5.88},
}


#: subzone -> creature weights (0 = the subzone's rare, rolled at the rare chance)
ENCOUNTERS = {
    "open_zone": {"Gorehide Brute": 3, "Thornspitter": 2, "Bristleback Gorger": 1, "Splithorn Kodo": 2,
                  "Hollowed Plainstrider": 2, "Thornback Prairie Wolf": 2, "Gorefield Carrion Hog": 2},
    "The Gorefields": {"Gorehide Brute": 4, "Thornspitter": 3, "Fleshweaver Mystic": 3, "Bristleback Gorger": 2,
                       "Bramblesow": 2, "Bramble War-Boar": 2, "Gorefather Trask": 0},
    "The Line": {"Gorehide Brute": 3, "Thornspitter": 3, "Bramble War-Boar": 2, "Thornback Prairie Wolf": 2,
                 "Hollowed Plainstrider": 1},
    "The Torn Edge": {"Riftlit Scavenger": 5, "Hollowed Plainstrider": 2, "Splithorn Kodo": 2},
    "Red Rocks": {"Unrested Brave": 5, "Wrapped Seer": 3, "Boneknit Kodo": 2, "The Torn Elder": 0},
    "Palemane Rock": {"Palemane Husk": 5, "Palemane Howler": 4, "Thornback Prairie Wolf": 1, "Old Palemane": 0},
    "Brambleblade Ravine": {"Brambleblade Ravager": 4, "Ravine Thornguard": 3, "Bramble Horror": 3,
                            "Bramblesow": 2, "Broodmother Vashka": 0},
    "The Narache Road": {"Gorehide Brute": 2, "Thornback Prairie Wolf": 3, "Splithorn Kodo": 2},
}


def build():
    cpath = ROOT / "data/creatures/creatures.json"
    kpath = ROOT / "data/creatures/ability_kits.json"
    epath = ROOT / "data/creatures/encounters.json"
    C = json.loads(cpath.read_text(encoding="utf-8"))
    K = json.loads(kpath.read_text(encoding="utf-8"))
    E = json.loads(epath.read_text(encoding="utf-8"))
    for name, (template, levels, kit_id, kit, extra) in CREATURES.items():
        d = {"template": template, "level_range": levels, "is_boss": bool(extra.get("is_boss")),
             "ability_kit": kit_id, "zone_tag": "mulgore"}
        if extra.get("boss_multiplier"):
            d["boss_multiplier"] = extra["boss_multiplier"]
        if name in TUNE:
            d["tune"] = TUNE[name]
        C["creatures"][name] = d
        K["kits"][kit_id] = kit
    t = {"name": ZONE, "open_zone": {"name": ZONE, "creatures": ENCOUNTERS["open_zone"]}, "subzones": {}}
    for sub, weights in ENCOUNTERS.items():
        if sub != "open_zone":
            t["subzones"][sub] = {"name": sub, "creatures": weights}
    E["zones"][ZONE] = t
    for p, d in ((cpath, C), (kpath, K), (epath, E)):
        p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(CREATURES)} creatures, {len(ENCOUNTERS) - 1} subzones -> {ZONE}")


if __name__ == "__main__":
    sys.exit(build())
