#!/usr/bin/env python3
"""GALLERY ZERO, the Underdark raid (claude/raid_tier1_design.md, claude/raid_gallery_zero_creatures_prompt.md). Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_gallery_zero.py

Kyle, 13 Dec 2026: the Underdark raid is Gallery Zero, three bosses, and "more than 4 trash variety bro....raids should
feel a lot more epic than a dungeon", and "even trash mobs have abilities. Just like any good rpg". Under Kael's Bastion
the Crimson Codex kept digging past its four numbered galleries, broke into an ancient antechamber, and the dig crew
stopped reporting. Three stretches: the Dig, the Antechamber Halls and the Threshold.

This writes the raid's creatures (level 60, raid strength) and their kits. Every trash kind has three or four abilities
of its own, and the ones with a trick have a short script too (combat/encounters/gallery_zero.py). The bosses' scripts
are there as well. Health and damage are each creature's own "tune", fitted with the sims like the leviathans'.

It refuses to overwrite a creature or a kit that isn't its own.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

CREATURES = ROOT / "data/creatures/creatures.json"
KITS = ROOT / "data/creatures/ability_kits.json"
SPRITES = ROOT / "data/raids/raid_sprites.json"
TAG = "gallery_zero"

SANNORETH, COUNTERPART, HINGE, COLOSSUS = "Overseer Sannoreth", "The Counterpart", "The Hinge", "Doorwatch Colossus"
BOSSES = [SANNORETH, COUNTERPART, HINGE]


def dmg(name, amount, cd=0, school="physical", **kw):
    a = {"name": name, "kind": "damage", "amount": amount, "cooldown": cd, "mana_cost": 0, "school": school}
    a.update(kw)
    return a


def dot(name, amount, cd, school, turns=3, dispel=None):
    a = {"name": name, "kind": "dot", "amount": amount, "cooldown": cd, "mana_cost": 0, "school": school,
         "duration": turns}
    if dispel:
        a["dispel_type"] = dispel
    return a


def debuff(name, cd, mods, turns=3, school="physical", aoe=False, dispel=None):
    a = {"name": name, "kind": "debuff", "amount": 0, "cooldown": cd, "mana_cost": 0, "school": school,
         "duration": turns, "stat_mods": mods}
    if aoe:
        a["is_aoe"] = True
    if dispel:
        a["dispel_type"] = dispel
    return a


def buff(name, cd, mods=None, turns=3, school="physical", absorb=None, hp_below=None):
    a = {"name": name, "kind": "buff", "amount": 0, "cooldown": cd, "mana_cost": 0, "school": school,
         "duration": turns, "self_only": True, "stat_mods": mods or {}}
    if absorb:
        a["absorb"] = absorb
        a["authored_mechanic"] = "shield"
    if hp_below:
        a["hp_below"] = hp_below
    return a


def heal(name, amount, cd, school="arcane"):
    return {"name": name, "kind": "heal", "amount": amount, "cooldown": cd, "mana_cost": 0, "school": school}


STUN = {"effect": "debuff", "duration": 1, "is_stun": True, "stat_mods": {}}

#: name -> (template, kit, tune, elite, the stretch it's met in)
ROWS = {
    # ------------------------------------------------------------------ the bosses
    SANNORETH: ("humanoid_warrior", [
        dmg("Pick to the Chest", 380),
        dmg("Wall Collapse", 300, 4, is_aoe=True),
        dot("Crystal Creep", 95, 4, "arcane", 4, "magic"),
        buff("The Wall Takes Her", 99, {"armor": 400, "attack_power": 60}, 30, "arcane", hp_below=0.33),
    ], {"health": 1.0, "damage": 1.0}, False, "boss"),
    COUNTERPART: ("elemental_caster", [
        dmg("Facet Edge", 360, 0, "arcane"),
        dmg("Refraction", 280, 4, "arcane", is_aoe=True),
        debuff("Mirrored Glare", 5, {"attack_power": -70, "spell_power": -70}, 3, "arcane", dispel="magic"),
        buff("Symmetry", 99, {"spell_power": 80}, 30, "arcane", hp_below=0.33),
    ], {"health": 1.0, "damage": 1.0}, False, "boss"),
    HINGE: ("elemental_bruiser", [
        dmg("Bronze Knuckle", 420),
        dmg("Door-Slab Sweep", 320, 4, is_aoe=True),
        dmg("Held at the Threshold", 300, 6, rider=STUN),
        buff("Bronze Brace", 7, {"armor": 600}, 2),
    ], {"health": 1.0, "damage": 1.0}, False, "boss"),
    COLOSSUS: ("elemental_bruiser", [
        dmg("Halberd Cleave", 330),
        dmg("Halberd Sweep", 260, 4, is_aoe=True),
        buff("Door-Shield", 6, {"armor": 500}, 2),
        dmg("Sentinel's Stamp", 280, 5, rider=STUN),
    ], {"health": 1.0, "damage": 1.0}, True, "threshold"),
    # ------------------------------------------------------------------ the Dig
    "Hollowed Digger": ("humanoid_warrior", [
        dmg("Pick Swing", 240),
        dot("Crystal Cough", 60, 4, "arcane", 3, "magic"),
        buff("Dig In", 6, {"armor": 180}, 3),
    ], {"health": 1.0, "damage": 1.0}, False, "dig"),
    "Survey-Golem": ("elemental_caster", [
        dmg("Lens Beam", 230, 0, "arcane"),
        debuff("Marked for Survey", 5, {"physical_damage_taken_pct": 15, "magic_damage_taken_pct": 15}, 3, "arcane", dispel="magic"),
        dmg("Plumb Drop", 200, 6, rider=STUN),
    ], {"health": 1.0, "damage": 1.0}, False, "dig"),
    "Shaft Crawler": ("beast_fast", [
        dmg("Glass Bite", 210),
        dot("Rending Claws", 55, 3, "physical", 3, "bleed"),
        dmg("Lunge from the Dark", 250, 5, "physical",
            rider={"effect": "debuff", "duration": 2, "stat_mods": {"agility": -25}}),
    ], {"health": 1.0, "damage": 1.0}, False, "dig"),
    "Foreman Remnant": ("humanoid_warrior", [
        dmg("Sledge", 320),
        dmg("Horn Blast", 190, 4, is_aoe=True),
        dmg("Crystal Arm", 280, 6, "arcane", rider=STUN),
        buff("Shift's Not Over", 99, {"attack_power": 50}, 30, hp_below=0.4),
    ], {"health": 1.0, "damage": 1.0}, True, "dig"),
    # ------------------------------------------------------------------ the Antechamber Halls
    "Lattice Warden": ("elemental_bruiser", [
        dmg("Lattice Slam", 300),
        buff("Woven Ward", 6, absorb=900, turns=3, school="arcane"),
        dmg("Interlock", 240, 5, "arcane",
            rider={"effect": "debuff", "duration": 2, "stat_mods": {"haste": -20}}),
    ], {"health": 1.0, "damage": 1.0}, True, "halls"),
    "Echo Shard": ("elemental_caster", [
        dmg("Shard Bolt", 230, 0, "arcane"),
        dmg("Splinter Burst", 150, 4, "arcane", is_aoe=True),
        debuff("Ringing Glass", 5, {"spell_power": -40}, 3, "arcane", dispel="magic"),
    ], {"health": 1.0, "damage": 1.0}, False, "halls"),
    "Mosaic Sentinel": ("humanoid_warrior", [
        dmg("Tiled Spear", 300),
        dmg("Shield Bash", 220, 4, rider=STUN),
        buff("Tile Wall", 6, {"armor": 350}, 2),
    ], {"health": 1.0, "damage": 1.0}, True, "halls"),
    "Glass Flutter": ("vermin_swarm", [
        dmg("Cutting Flakes", 120, 0, "physical", is_aoe=True),
        debuff("Glitter in the Eyes", 4, {"attack_power": -45}, 2, "arcane"),
        dot("Ten Thousand Cuts", 45, 3, "physical", 3, "bleed"),
    ], {"health": 1.0, "damage": 1.0}, False, "halls"),
    "Antechamber Keeper": ("humanoid_caster", [
        dmg("Stone Word", 250, 0, "arcane"),
        dmg("Lantern Flare", 180, 4, "fire", is_aoe=True),
        heal("Old Mending", 900, 5),
        debuff("Hush", 6, {"silenced": 1}, 2, "arcane", dispel="magic"),
    ], {"health": 1.0, "damage": 1.0}, False, "halls"),
    # ------------------------------------------------------------------ the Threshold
    "Door-Kept": ("undead_warrior", [
        dmg("Grasping Hand", 240, 0, rider={"effect": "debuff", "duration": 1, "is_stun": True, "stat_mods": {}}),
        dot("Stone Grip", 70, 3, "physical", 3),
        debuff("Drawn Toward the Door", 5, {"armor": -200}, 3, "shadow", dispel="magic"),
    ], {"health": 1.0, "damage": 1.0}, False, "threshold"),
    "Unfinished Thing": ("elemental_bruiser", [
        dmg("Half-Made Claw", 240),
        dmg("Loose Pieces", 160, 4, "arcane", is_aoe=True),
        heal("Fills Itself In", 700, 6),
    ], {"health": 1.0, "damage": 1.0}, False, "threshold"),
    "Breach Hound": ("demon_hound", [
        dmg("Breach Bite", 230),
        dot("Violet Fang", 60, 3, "arcane", 3, "magic"),
        dmg("Howl Through the Crack", 150, 5, "shadow", is_aoe=True),
    ], {"health": 1.0, "damage": 1.0}, False, "threshold"),
    # ------------------------------------------------------------------ adds the bosses bring
    "Grown Copy": ("elemental_caster", [
        dmg("Your Own Move", 260, 0, "arcane"),
        dmg("Hardened Edge", 200, 3, "arcane"),
    ], {"health": 1.0, "damage": 1.0}, False, "add"),
    "Crystal Seal": ("elemental_bruiser", [
        buff("Holds Still", 99, {"armor": 0}, 1),
    ], {"health": 1.0, "damage": 1.0}, False, "add"),
    "The Open Door": ("elemental_bruiser", [
        buff("Stands Open", 99, {"armor": 0}, 1),
    ], {"health": 1.0, "damage": 1.0}, False, "add"),
}

#: creature -> its sprite (assets/creatures/<id>.png, Kyle's sheet GZ1)
SPRITE = {SANNORETH: "gz_sannoreth", COUNTERPART: "gz_counterpart", HINGE: "gz_hinge", COLOSSUS: "gz_doorwatch_colossus",
          "Hollowed Digger": "gz_hollowed_digger", "Survey-Golem": "gz_survey_golem", "Shaft Crawler": "gz_shaft_crawler",
          "Foreman Remnant": "gz_foreman_remnant", "Lattice Warden": "gz_lattice_warden", "Echo Shard": "gz_echo_shard",
          "Mosaic Sentinel": "gz_mosaic_sentinel", "Glass Flutter": "gz_glass_flutter",
          "Antechamber Keeper": "gz_antechamber_keeper", "Door-Kept": "gz_door_kept",
          "Unfinished Thing": "gz_unfinished_thing", "Breach Hound": "gz_breach_hound",
          "Grown Copy": "gz_counterpart", "Crystal Seal": "gz_echo_shard", "The Open Door": "gz_open_door"}

#: each creature's fitted health and damage (tools/sim_gallery_zero.py); filled in by the tuning pass
TUNE_PATH = ROOT / "data/raids/gallery_zero_tune.json"
ENCOUNTERS = ROOT / "data/creatures/encounters.json"
#: the map's parent, for its encounter table (like the Hollow Geode and the Deep Bloom)
PARENT = "The Crystalline Underdark"
#: what only a fight calls in
ADDS = ("Grown Copy", "Crystal Seal", "The Open Door")


def kit_id(name):
    return "gz_" + "".join(ch if ch.isalnum() else "_" for ch in name.lower()).strip("_")


def build():
    cdata = json.loads(CREATURES.read_text(encoding="utf-8"))
    kdata = json.loads(KITS.read_text(encoding="utf-8"))
    creatures, kits = cdata["creatures"], kdata["kits"]
    tune = {}
    if TUNE_PATH.exists():
        tune = json.loads(TUNE_PATH.read_text(encoding="utf-8"))
    for name, (template, kit, base_tune, elite, where) in ROWS.items():
        kid = kit_id(name)
        old = creatures.get(name)
        if old is not None and old.get("raid") != TAG:
            raise SystemExit(f"{name} is already a creature that isn't Gallery Zero's; rename it")
        if kid in kits and (old is None or old.get("ability_kit") != kid):
            raise SystemExit(f"kit {kid} already exists for something else")
        row = {"template": template, "level_range": [60, 60], "is_boss": name in BOSSES, "ability_kit": kid,
               "raid": TAG, "quest_only": True, "where": where}
        if name in BOSSES:
            row["raid_boss"] = True
            row["boss_multiplier"] = 5.0
        if elite:
            row["raid_elite"] = True
        row["tune"] = dict(tune.get(name) or base_tune)
        creatures[name] = row
        kits[kid] = kit
    CREATURES.write_text(json.dumps(cdata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    KITS.write_text(json.dumps(kdata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    SPRITES.parent.mkdir(parents=True, exist_ok=True)
    sprites = {}
    if SPRITES.exists():
        sprites = json.loads(SPRITES.read_text(encoding="utf-8"))
    sprites.update(SPRITE)
    SPRITES.write_text(json.dumps(sprites, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    # the encounter table: its three bosses pinned to their rooms, its trash laid out by the map's authored packs
    # (tools/handbuilt_gallery_zero.PACKS); the adds only ever come out of a fight
    enc = json.loads(ENCOUNTERS.read_text(encoding="utf-8"))
    caves = enc["zones"].setdefault(PARENT, {}).setdefault("caves", {})
    caves["Gallery Zero"] = {"name": "Gallery Zero",
                             "creatures": {n: (0 if n in BOSSES else 4) for n in ROWS if n not in ADDS}}
    ENCOUNTERS.write_text(json.dumps(enc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    missing = [s for s in set(SPRITE.values()) if not (ROOT / f"assets/creatures/{s}.png").exists()]
    print(f"Gallery Zero: {len(ROWS)} creatures and kits written" + (f"; missing art {missing}" if missing else ""))


if __name__ == "__main__":
    build()
