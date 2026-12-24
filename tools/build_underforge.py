#!/usr/bin/env python3
"""THE UNDERFORGE OF THE FIRST HOUSE, the Celestial raid (claude/raid_tier1_design.md,
claude/raid_underforge_creatures_prompts.md). Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_underforge.py

Kyle, 13 Dec 2026: concept C, an Aetherian forge under a Kharad seal. The First House, an Aetherian house struck from
every record, built a weapon out of living storm under the Sunward Crown; the Kharad sealed the forge with its smiths
still inside, and the Aetherians forgot it was ever theirs. "Do 3 wings. Give the things real names too. Raid bosses
should mostly be named. Not 100% though". Its one T1 token, off the last boss, is the chest.

    THE BREACH         under the crack in the seal: the way into all three wings (a little trash)
    THE THANES' WATCH  the Kharad longhall over the seal: Skarnvald, the Gate-Thane; Skald-Chief Vey'thrar and the
                       Bound Choir
    THE FOUNDRY        the First House's forge floor: the Foundry Sentinel; Calyx, the Living Crucible; Corvane,
                       Isselt and Brannoc, the Grafted; and Lancer Prime Kaedris, if you want him
    THE STORM HEART    open once both wings are done: Forgemaster Ilvane Ostra; Thrundvar, the Engine That Hungers

This writes the raid's creatures (level 60, raid strength), their kits, their sprites and their encounter tables. Every
trash kind has three or four abilities and most have a trick (combat/encounters/underforge.py). Health and damage are
each creature's own "tune", fitted with the sims (tools/sim_underforge.py). It refuses to overwrite a creature or a kit
that isn't its own. Area kits are kept small on trash that comes in pairs: two casters opening with the same area hit
on one turn is what kills a party, not either one alone (the Sunless Call's lesson).
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

from tools.build_gallery_zero import dmg, dot, debuff, buff, heal, STUN  # noqa: E402

CREATURES = ROOT / "data/creatures/creatures.json"
KITS = ROOT / "data/creatures/ability_kits.json"
SPRITES = ROOT / "data/raids/raid_sprites.json"
ENCOUNTERS = ROOT / "data/creatures/encounters.json"
TUNE_PATH = ROOT / "data/raids/underforge_tune.json"
TAG = "underforge"
#: the maps' parent, for their encounter tables: the way in is the crack in the Sunward Crown's seal
PARENT = "The Sunward Crown"

SKARNVALD, VEYTHRAR, SENTINEL = "Skarnvald, the Gate-Thane", "Skald-Chief Vey'thrar", "The Foundry Sentinel"
CALYX, CORVANE, ILVANE = "Calyx, the Living Crucible", "Corvane the Grafted", "Forgemaster Ilvane Ostra"
THRUNDVAR = "Thrundvar, the Engine That Hungers"
BOSSES = [SKARNVALD, VEYTHRAR, SENTINEL, CALYX, CORVANE, ILVANE, THRUNDVAR]
ISSELT, BRANNOC, KAEDRIS = "Isselt the Grafted", "Brannoc the Grafted", "Lancer Prime Kaedris"
#: what only a fight calls in (the Grafted come in with Corvane; the conduits with the Engine)
ADDS = (ISSELT, BRANNOC, "Storm-Fed Conduit", "The Steel Seal", "The Spell Seal", "The Great Drum")
#: the optional boss: a real boss (he drops his own pool, entities/boss_loot), off the way to the Storm Heart
OPTIONAL = (KAEDRIS,)

#: name -> (template, kit, elite, the map it walks)
ROWS = {
    # ------------------------------------------------------------------ the Thanes' Watch
    SKARNVALD: ("humanoid_warrior", [
        dmg("Gate-Hammer", 430),
        dmg("Thunder in the Stone", 260, 4, "nature", is_aoe=True),
        dmg("Rune-Shield Bash", 240, 6, rider=STUN),
        buff("The Gate Holds", 7, {"armor": 700}, 2),
    ], False, "watch"),
    VEYTHRAR: ("humanoid_caster", [
        dmg("Storm-Verse", 360, 0, "nature"),
        dmg("Crescendo", 250, 4, "nature", is_aoe=True),
        dot("Storm-Song", 70, 3, "nature", 4, "magic"),
        debuff("Shackled Note", 5, {"spell_power": -70, "attack_power": -70}, 3, "nature", dispel="magic"),
    ], False, "watch"),
    "Kharad Seal-Warden": ("humanoid_warrior", [
        dmg("Stone Spear", 320),
        dmg("Shield-Wall Charge", 230, 5, rider=STUN),
        buff("Rune-Shield", 6, absorb=1100, turns=3, school="nature"),
    ], True, "watch"),
    "Rune-Hewn Sentry": ("elemental_bruiser", [
        dmg("Granite Fist", 290),
        dmg("Rune Flare", 200, 4, "nature"),
        buff("Set in Stone", 6, {"armor": 600}, 2),
    ], False, "watch"),
    "Thunderhall Hound": ("beast_fast", [
        dmg("Storm Bite", 260),
        dot("Crackling Wound", 55, 3, "nature", 3),
        dmg("Thunder Howl", 140, 5, "nature", is_aoe=True),
    ], False, "watch"),
    "Bound Choir Singer": ("humanoid_caster", [
        dmg("Sung Lightning", 240, 0, "nature"),
        dot("Storm-Song", 55, 3, "nature", 4, "magic"),
        heal("Harmony", 700, 5, "nature"),
    ], False, "watch"),
    "Gale Wisp": ("elemental_caster", [
        dmg("Gust", 220, 0, "nature"),
        debuff("Buffeted", 4, {"haste": -10}, 2, "nature", dispel="magic"),
        dmg("Static Snap", 160, 3, "nature"),
    ], False, ("breach", "watch")),
    # ------------------------------------------------------------------ the Foundry
    SENTINEL: ("elemental_bruiser", [
        dmg("Forge Hammer", 440),
        dmg("Hammerfall", 270, 4, is_aoe=True),
        dot("Molten Spatter", 70, 4, "fire", 3),
        buff("Vent Steam", 7, {"armor": 600}, 2),
    ], False, "foundry"),
    CALYX: ("elemental_caster", [
        dmg("Crystal Claw", 400, 0, "fire"),
        dmg("Pour", 180, 4, "fire", is_aoe=True),
        debuff("Hardening", 4, {"haste": -10}, 3, "fire", dispel="magic"),
        dot("White Heat", 70, 4, "fire", 3),
    ], False, "foundry"),
    CORVANE: ("humanoid_warrior", [
        dmg("Crystal Hammer", 410),
        dmg("Shards Off the Arm", 230, 4, is_aoe=True),
        dmg("Hammer and Anvil", 260, 6, rider=STUN),
    ], False, "foundry"),
    ISSELT: ("humanoid_caster", [
        dmg("Splinter", 230, 0, "arcane"),
        dot("Crystal Splinters", 60, 4, "arcane", 3),
        buff("Still Light", 6, {"magic_damage_taken_pct": -20}, 2, "arcane"),
    ], False, "foundry"),
    BRANNOC: ("humanoid_warrior", [
        dmg("Tongs", 300),
        debuff("Shell Ward", 5, {"damage_dealt_pct": -15}, 2, "arcane", dispel="magic"),
        dmg("Shell Bash", 200, 5, rider=STUN),
    ], False, "foundry"),
    KAEDRIS: ("humanoid_warrior", [
        dmg("Storm Lance", 420, 0, "nature"),
        dmg("Lancer's Charge", 280, 5, "nature", rider=STUN),
        dmg("Sweep of the Lance", 220, 4, is_aoe=True),
        buff("Prime Guard", 6, absorb=1400, turns=3, school="nature"),
    ], True, "foundry"),
    "First House Bombardier": ("elemental_caster", [
        dmg("Storm Bomb", 230, 0, "nature"),
        dmg("Carpet of Bombs", 150, 5, "nature", is_aoe=True),
        debuff("Concussed", 5, {"haste": -10}, 2, "nature", dispel="magic"),
    ], False, "foundry"),
    "Forge-Bound Golem": ("elemental_bruiser", [
        dmg("Anvil Arm", 330),
        dmg("Tongs Grip", 240, 5, rider=STUN),
        dot("Molten Seam", 60, 4, "fire", 3),
    ], True, ("foundry", "heart")),
    "Forge Slag Crawler": ("beast_large", [
        dmg("Slag Bite", 260, 0, "fire"),
        dot("Clinging Slag", 60, 4, "fire", 3),
        buff("Crusted", 6, {"armor": 500}, 2),
    ], False, "foundry"),
    "Crystal-Grafted Apprentice": ("humanoid_warrior", [
        dmg("Small Hammer", 250),
        debuff("Crystal Splinter", 4, {"physical_damage_taken_pct": 10}, 3, dispel="magic"),
        buff("It Hurts to Move", 6, {"damage_dealt_pct": 25}, 2),
    ], False, ("breach", "foundry")),
    "Molten Shard": ("elemental_caster", [
        dmg("Drip", 220, 0, "fire"),
        dot("Molten Crystal", 55, 3, "fire", 3),
        dmg("Burst", 150, 5, "fire", is_aoe=True),
    ], False, "foundry"),
    # ------------------------------------------------------------------ the Storm Heart
    ILVANE: ("undead_caster", [
        dmg("Ghost Hammer", 400, 0, "arcane"),
        dmg("Forge-Fire", 250, 4, "fire", is_aoe=True),
        dot("Branded", 75, 4, "fire", 4, "magic"),
        debuff("Plans Drawn", 5, {"physical_damage_taken_pct": 15}, 3, "arcane", dispel="magic"),
    ], False, "heart"),
    THRUNDVAR: ("elemental_bruiser", [
        dmg("Storm Arm", 450, 0, "nature"),
        dmg("Discharge", 270, 4, "nature", is_aoe=True),
        dot("Static", 70, 4, "nature", 3),
        dmg("Struck", 260, 6, "nature", rider=STUN),
    ], False, "heart"),
    "Ghost of the First House": ("undead_warrior", [
        dmg("Ghost Hammer", 270, 0, "arcane"),
        dot("Burned Hands", 55, 3, "fire", 3),
        debuff("Sealed In", 5, {"healing_taken_pct": -20}, 3, "arcane", dispel="magic"),
    ], False, "heart"),
    "First House Lancer": ("undead_warrior", [
        dmg("Ghost Lance", 300, 0, "nature"),
        dmg("Charge of the First House", 230, 5, "nature", rider=STUN),
        buff("Formation", 6, {"armor": 500}, 2),
    ], True, "heart"),
    "The Steel Seal": ("elemental_bruiser", [buff("Holds the Gate", 99, {"armor": 0}, 1)], False, "add"),
    "The Spell Seal": ("elemental_bruiser", [buff("Holds the Gate", 99, {"armor": 0}, 1)], False, "add"),
    "The Great Drum": ("elemental_bruiser", [buff("Still Ringing", 99, {"armor": 0}, 1)], False, "add"),
    "Storm-Fed Conduit": ("elemental_bruiser", [
        dmg("Arc", 200, 0, "nature"),
        dmg("Overspill", 120, 4, "nature", is_aoe=True),
    ], False, "heart"),
    "Living Lightning": ("elemental_caster", [
        dmg("Fork", 240, 0, "nature"),
        dot("Charged", 55, 3, "nature", 3, "magic"),
        dmg("Chain of Light", 150, 4, "nature", is_aoe=True),
    ], False, "heart"),
    "Hunger-Wrought": ("elemental_bruiser", [
        dmg("Starving Grasp", 300),
        dot("Fed On", 60, 4, "nature", 3),
        heal("Feed", 900, 5, "nature"),
    ], True, "heart"),
}

ELITE_SET = {n for n, r in ROWS.items() if r[2]}

#: creature -> its sprite (assets/creatures/<id>.png, Kyle's sheets UF1 and UF2)
SPRITE = {SKARNVALD: "uf_skarnvald", VEYTHRAR: "uf_veythrar", SENTINEL: "uf_foundry_sentinel", CALYX: "uf_calyx",
          KAEDRIS: "uf_kaedris", CORVANE: "uf_corvane", ISSELT: "uf_isselt", BRANNOC: "uf_brannoc",
          ILVANE: "uf_ilvane", THRUNDVAR: "uf_thrundvar",
          "Kharad Seal-Warden": "uf_seal_warden", "Rune-Hewn Sentry": "uf_rune_sentry",
          "Thunderhall Hound": "uf_thunderhall_hound", "Bound Choir Singer": "uf_choir_singer",
          "Gale Wisp": "uf_gale_wisp", "First House Bombardier": "uf_bombardier", "Forge-Bound Golem": "uf_forge_golem",
          "Forge Slag Crawler": "uf_slag_crawler", "Crystal-Grafted Apprentice": "uf_grafted_apprentice",
          "Molten Shard": "uf_molten_shard", "Ghost of the First House": "uf_first_house_ghost",
          "First House Lancer": "uf_first_house_lancer", "Storm-Fed Conduit": "uf_conduit",
          "Living Lightning": "uf_living_lightning", "Hunger-Wrought": "uf_hunger_wrought",
          "The Steel Seal": "uf_steel_seal", "The Spell Seal": "uf_spell_seal", "The Great Drum": "uf_great_drum"}

#: the raid's maps (tools/handbuilt_underforge.py), and which creatures walk each
MAPS = {"breach": "The Underforge of the First House", "watch": "The Underforge: The Thanes' Watch",
        "foundry": "The Underforge: The Foundry", "heart": "The Underforge: The Storm Heart"}


def kit_id(name):
    return "uf_" + "".join(ch if ch.isalnum() else "_" for ch in name.lower()).strip("_").replace("__", "_")


def build():
    cdata = json.loads(CREATURES.read_text(encoding="utf-8"))
    kdata = json.loads(KITS.read_text(encoding="utf-8"))
    creatures, kits = cdata["creatures"], kdata["kits"]
    tune = json.loads(TUNE_PATH.read_text(encoding="utf-8")) if TUNE_PATH.exists() else {}
    for name, (template, kit, elite, where) in ROWS.items():
        kid = kit_id(name)
        old = creatures.get(name)
        if old is not None and old.get("raid") != TAG:
            raise SystemExit(f"{name} is already a creature that isn't the Underforge's; rename it")
        if kid in kits and (old is None or old.get("ability_kit") != kid):
            raise SystemExit(f"kit {kid} already exists for something else")
        row = {"template": template, "level_range": [60, 60], "is_boss": name in BOSSES or name in OPTIONAL,
               "ability_kit": kid,
               "raid": TAG, "quest_only": True, "where": where}
        if name in BOSSES or name in OPTIONAL:
            row["raid_boss"] = True
            row["boss_multiplier"] = 5.0
        if elite:
            row["raid_elite"] = True
        row["tune"] = dict(tune.get(name) or {"health": 1.0, "damage": 1.0})
        creatures[name] = row
        kits[kid] = kit
    CREATURES.write_text(json.dumps(cdata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    KITS.write_text(json.dumps(kdata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    sprites = json.loads(SPRITES.read_text(encoding="utf-8")) if SPRITES.exists() else {}
    sprites.update(SPRITE)
    SPRITES.write_text(json.dumps(sprites, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    enc = json.loads(ENCOUNTERS.read_text(encoding="utf-8"))
    caves = enc["zones"].setdefault(PARENT, {}).setdefault("caves", {})
    for where, mapname in MAPS.items():
        caves[mapname] = {"name": mapname, "creatures": {n: (0 if n in BOSSES or n in OPTIONAL else 4) for n, r in ROWS.items()
                                                         if where in (r[3] if isinstance(r[3], tuple) else (r[3],))
                                                         and n not in ADDS}}
    ENCOUNTERS.write_text(json.dumps(enc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    missing = [s for s in set(SPRITE.values()) if not (ROOT / f"assets/creatures/{s}.png").exists()]
    print(f"The Underforge: {len(ROWS)} creatures and kits written" + (f"; art to come {len(missing)}" if missing
                                                                         else ""))


if __name__ == "__main__":
    build()
